"""dewlab's tutorial-facing runtime.

This is the module a student's cell code sees. It does two jobs:

  * it runs a cell and renders whatever the cell produced — printed text, the
    value of the last expression, DataFrames, matplotlib figures, tracebacks —
    into that cell's own output area, in the order the code produced it, and
    gives `input()` the lines the reader types (`_Stdin`);

  * it provides the small bridge a cell uses to put something on the page and
    read something back: `text_input`, `dropdown`, `slider`, `button`,
    `show` and `show_table`, plus `load_csv`, `load_text` and `run_query` for pulling
    in data, the last usable wherever sqlite3 is loaded.

Nothing about this is assessment-shaped: no scoring, no submission, no record
kept anywhere, and no verdict. `compare()` (the comparison view, #312) shows
what a reader's code gives beside what a solution gives, when they ask; it
never says which is right. `check()`, which did, was retired in #314.

The module imports and works under plain CPython, with the DOM replaced by a
recording stub. That is what lets the rendering rules be unit-tested without a
browser; it is not a supported way to run tutorials.
"""

from __future__ import annotations

import asyncio
import base64
import difflib
import html
import json
import io
import linecache
import os
import re
import sys
import traceback
import types
import warnings

os.environ.setdefault("MPLBACKEND", "AGG")

warnings.filterwarnings(
    "ignore", message="FigureCanvasAgg is non-interactive", category=UserWarning
)

__all__ = [
    "text_input",
    "dropdown",
    "slider",
    "button",
    "image_input",
    "show",
    "show_table",
    "play",
    "load_csv",
    "load_text",
    "run_query",
]


try:  # pragma: no cover - exercised in the browser, stubbed in unit tests
    import js as _js
    from pyodide.ffi import create_proxy as _create_proxy

    IN_BROWSER = True
except ImportError:
    _js = None
    _create_proxy = None
    IN_BROWSER = False


"""These three sink classes are a small example of "duck typing": they
share no common base class, but each one defines the same four methods
(`stream`, `close_stream`, `append_html`, `clear`) with the same meaning.
Anything that calls `cell.sink.stream(...)` doesn't need to check which
kind of sink it has — as long as it quacks like a sink (has those
methods), it works. That's what lets the exact same rendering code
further down this file (`_render_value`, `show`, `show_table`, and so on) work
identically whether the cell is running in a browser tab, inside a Web
Worker, or in a plain Python test with no browser at all."""


class _RecordingSink:
    """Collects emitted markup instead of touching a DOM. Used by the tests."""

    def __init__(self):
        self.emitted: list[str] = []
        self.count = 0
        self._stream_class: str | None = None
        self._stream_text: str = ""


    def stream(self, css_class: str, text: str) -> None:
        if self._stream_class != css_class:
            self.close_stream()
            self._stream_class = css_class
            self.count += 1
        self._stream_text += text

    def close_stream(self) -> None:
        if self._stream_class is not None:
            self.emitted.append(
                f'<pre class="{self._stream_class}">{html.escape(self._stream_text)}</pre>'
            )
            self._stream_class = None
            self._stream_text = ""


    def append_html(self, markup: str):
        self.close_stream()
        self.emitted.append(markup)
        self.count += 1
        return None

    def clear(self) -> None:
        self.emitted.clear()
        self._stream_class = None
        self._stream_text = ""

    @property
    def html(self) -> str:
        """Everything emitted so far, including any still-open stream block."""
        pending = (
            [f'<pre class="{self._stream_class}">{html.escape(self._stream_text)}</pre>']
            if self._stream_class is not None
            else []
        )
        return "".join(self.emitted + pending)


class _DomSink:
    """Appends output into one cell's `.dl-output` element."""

    def __init__(self, element):
        self._el = element
        self.count = 0
        self._stream_el = None
        self._stream_class = None

    def stream(self, css_class: str, text: str) -> None:
        if self._stream_class != css_class or self._stream_el is None:
            self.close_stream()
            el = _js.document.createElement("pre")
            el.className = css_class
            self._el.appendChild(el)
            self._stream_el = el
            self._stream_class = css_class
            self.count += 1
        # textContent, never innerHTML: printed output is data, not markup.
        self._stream_el.textContent = self._stream_el.textContent + text

    def close_stream(self) -> None:
        self._stream_el = None
        self._stream_class = None

    def append_html(self, markup: str):
        self.close_stream()
        template = _js.document.createElement("template")
        template.innerHTML = markup
        # Capture the root before appendChild empties the fragment; widgets
        # need it to find their own input element again.
        root = template.content.firstElementChild
        self._el.appendChild(template.content)
        self.count += 1
        return root

    def clear(self) -> None:
        self.close_stream()
        self._el.replaceChildren()


class _MessageSink:
    """The Worker-side counterpart to `_DomSink`: nothing here has a `document`
    to touch — a Worker has none — so instead of appending real elements, each
    call posts one event to the main thread, which does the actual DOM write
    (`assets/pyodide-worker.js`'s `run-cell` handler, `applyOutputEvent()` in
    assets/pyodide-engine.js). `emit` is a plain JS function called with four
    positional, always-primitive arguments — `(kind, css_class, text,
    markup)`, unused ones `None` — rather than a dict, so nothing here ever
    crosses the postMessage boundary as a PyProxy needing `.toJs()`.

    `append_html()` always returns `None`: there is no live element for a
    widget to find itself again through. That is a real, deliberate gap, not
    an oversight — see `text_input`/`dropdown`/`button`'s own guard below."""

    def __init__(self, emit):
        self._emit = emit
        self.count = 0
        self._stream_class: str | None = None

    def stream(self, css_class: str, text: str) -> None:
        if self._stream_class != css_class:
            self.count += 1
        self._stream_class = css_class
        self._emit("stream", css_class, text, None)

    def close_stream(self) -> None:
        self._stream_class = None

    def append_html(self, markup: str):
        self.close_stream()
        self.count += 1
        self._emit("append", None, None, markup)
        return None

    def clear(self) -> None:
        self.close_stream()
        self._emit("clear", None, None, None)


class _CellContext:
    def __init__(self, cell_id: str, sink, label: str | None = None):
        self.cell_id = cell_id
        self.sink = sink
        self.widget_seq = 0
        self.figures_rendered: set[int] = set()
        self.filename = cell_filename(cell_id, label)
        self.last_error: tuple[str, str] | None = None
        # Whether this run's SQL query came back with zero rows — a `sql
        # exec` cell's own "did it raise", set by `_run_sql_cell()`. None
        # when the cell isn't SQL, or its last statement wasn't a query
        # with a result to be empty.
        self.last_result_empty: bool | None = None
        # What has been printed since the last newline: the prompt, when
        # `input()` asks, since `input()` prints it before it reads.
        self.line = ""


_current: _CellContext | None = None

_page_globals: dict = {}

_widget_values: dict[tuple[str, str], object] = {}

# Where this page's shared CSV data lives, relative to the page. Set by the
# runtime from the build-time manifest.
_data_base = "../data/"

# What build.py knows about each file in `data/`: its snapshot date, and
# the live source it can be fetched from, if it has one. Keyed by file name
# ("life-expectancy.csv"). None until it is needed: a hosted page fetches
# `data/index.json` the first time a cell loads a dataset, and a downloaded
# page is handed its own datasets' entries by configure(), since it cannot
# fetch anything from disk.
_data_index: dict | None = None

# A downloaded page's snapshots, carried inside the page itself: file name
# to base64 of the gzipped file. Empty on a hosted page, which fetches them.
_data_files: dict[str, str] = {}

# How long a live source gets to answer before the snapshot is used
# instead. A reader waiting on a slow website learns nothing from the wait.
LIVE_SECONDS = 10


def configure(data_base: str, data_index: str | None = None,
              data_files: str | None = None) -> None:
    """Point `load_csv` at this page's `/data/` folder.

    `data_index` and `data_files` are JSON strings, and only a downloaded
    page passes them: the entries of `data/index.json` for the datasets
    it declares, and those datasets' snapshots.
    """
    global _data_base, _data_index, _data_files
    _data_base = data_base or "../data/"
    _data_index = json.loads(data_index) if data_index else None
    _data_files = json.loads(data_files) if data_files else {}


def _require_cell() -> _CellContext:
    if _current is None:
        raise RuntimeError(
            "tutorial_tools output functions can only be called from inside a "
            "running cell."
        )
    return _current


class _StreamWriter(io.TextIOBase):
    """Routes `print` into the running cell's output area as it happens.

    `print(...)` doesn't know anything about cells or web pages — it just
    writes text to whatever object is currently `sys.stdout` (Python's
    built-in idea of "the output stream"). Normally that's the terminal;
    here, `_begin()` further down swaps `sys.stdout` out for one of these
    objects instead, for the duration of one cell's run. `io.TextIOBase`
    is Python's own base class for "a thing text can be written to" — by
    subclassing it and overriding `write()`, this becomes a valid
    stand-in for stdout as far as `print` is concerned, even though
    what it actually does with the text (append it into a cell's output
    area) has nothing to do with files or terminals.
    """

    def __init__(self, css_class: str):
        self._css_class = css_class

    def write(self, text: str) -> int:  # type: ignore[override]
        if text and _current is not None:
            _current.sink.stream(self._css_class, text)
            if self._css_class == "dl-stdout":
                _current.line = (_current.line + text).rsplit("\n", 1)[-1][-_PROMPT_LIMIT:]
        return len(text)

    def writable(self) -> bool:  # type: ignore[override]
        return True


# The longest prompt a reader is shown when `input()` waits.
_PROMPT_LIMIT = 200

# How `input()` waits for a person, set by whatever runs Python on the page
# (`_set_live_reader()`): a function taking the prompt and the cell's id and
# returning the line typed, without its newline, or None for the end of the
# input. None while nothing on the page can wait, as in the build.
_live_reader = None

_NO_WAITING = (
    "input() waits for someone to type, and this browser has not let the "
    "page wait. Reloading the page may fix it."
)
_NO_TYPING = "The comparison cannot wait for typing, so input() has nothing to read."


def _set_live_reader(reader) -> None:
    global _live_reader
    _live_reader = reader


class _Stdin(io.TextIOBase):
    """What `input()` reads from: the same swap as `_StreamWriter`, for
    `sys.stdin`. `input()` itself stays Python's own. With stdout replaced it
    prints its prompt there and calls `sys.stdin.readline()`, so a program
    written here runs unchanged in a terminal.

    `typed`, when given, is a list of lines prepared in advance: a cell's
    ```typed block, which the comparison and the build use, since neither
    can wait for a person. Otherwise a cell run asks `_live_reader`, and
    `live=False` (the comparison) never waits at all. Each line read is
    printed after its prompt, as a terminal shows what was typed, so the
    output reads like the session it was."""

    def __init__(self, typed: list[str] | None = None, live: bool = True):
        self._typed = list(typed) if typed is not None else None
        self._live = live

    def readable(self) -> bool:  # type: ignore[override]
        return True

    def readline(self, size: int = -1) -> str:  # type: ignore[override]
        if self._typed is not None:
            if not self._typed:
                return ""
            line = self._typed.pop(0)
        elif not self._live:
            raise EOFError(_NO_TYPING)
        elif _live_reader is None:
            raise EOFError(_NO_WAITING)
        else:
            prompt = _current.line if _current is not None else ""
            cell_id = _current.cell_id if _current is not None else ""
            line = _live_reader(prompt, cell_id)
            if not isinstance(line, str):
                return ""
        sys.stdout.write(line + "\n")
        return line + "\n"


def _pandas():
    """pandas, but only if the cell already imported it. Never forces it.

    `sys.modules` is Python's own cache of every module that has been
    imported anywhere so far in this program. Checking it with `.get(...)`
    (which returns `None` instead of raising if the key isn't there) is
    how this asks "has pandas been imported yet?" without importing it
    itself — importing pandas here "just to check" would make it load on
    every single cell run, whether or not the student's own code ever
    uses it, which would slow things down for no reason.
    """
    return sys.modules.get("pandas")


def _numpy():
    """Same idea as `_pandas` above, for numpy."""
    return sys.modules.get("numpy")


def _is_dataframe(value) -> bool:
    pd = _pandas()
    return pd is not None and isinstance(value, (pd.DataFrame, pd.Series))


def _is_artist(value) -> bool:
    """A matplotlib drawing object — a Line2D, a Text, a container of them.

    `plt.plot(...)` returns a list of Line2D and `plt.title(...)` returns a
    Text. A notebook prints those reprs above the figure; for someone meeting
    matplotlib for the first time it is pure noise, and dewlab drops it. The
    figure itself still renders.
    """
    artist = sys.modules.get("matplotlib.artist")
    if artist is None:
        return False
    if isinstance(value, artist.Artist):
        return True
    return (
        isinstance(value, (list, tuple))
        and len(value) > 0
        and all(isinstance(item, artist.Artist) for item in value)
    )


def _is_figure(value) -> bool:
    mpl = sys.modules.get("matplotlib.figure")
    return mpl is not None and isinstance(value, mpl.Figure)


def _is_animation(value) -> bool:
    module = sys.modules.get("matplotlib.animation")
    return module is not None and isinstance(value, module.Animation)


_FIGURE_INK = "#7a7a7a"


def _recolour_for_theme(figure, ink: str) -> None:
    """Repaint a figure's chrome — titles, labels, ticks, spines — in `ink`.

    Only the chrome. The plotted data keeps whatever colours the student's code
    chose, which is the part they are learning to control.
    """
    for axes in figure.get_axes():
        axes.title.set_color(ink)
        axes.xaxis.label.set_color(ink)
        axes.yaxis.label.set_color(ink)
        axes.tick_params(colors=ink, which="both")
        for spine in axes.spines.values():
            spine.set_color(ink)
        legend = axes.get_legend()
        if legend is not None:
            for text in legend.get_texts():
                text.set_color(ink)
    for text in figure.texts:
        text.set_color(ink)


def _figure_html(figure) -> str:
    # Transparent, so the page background shows through and a figure never sits
    # in a white box on a dark page.
    _recolour_for_theme(figure, _FIGURE_INK)

    buffer = io.BytesIO()
    figure.savefig(
        buffer, format="png", dpi=110, bbox_inches="tight", transparent=True
    )
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return (
        '<div class="dl-figure">'
        f'<img alt="Figure produced by this cell" src="data:image/png;base64,{encoded}">'
        "</div>"
    )


def _animation_html(animation) -> str:
    """A matplotlib Animation as a moving picture: an animated PNG with one
    frame per step of the animation, looping for as long as the page is
    open.

    An animated PNG rather than a GIF because a GIF has one-bit
    transparency and 256 colours, which turns matplotlib's smooth edges
    jagged and its transparent background (`_figure_html()`) into a halo;
    every browser dewlab runs in plays APNG. Written through matplotlib's
    own PillowWriter so the frames are exactly what `Animation.save()`
    would produce, with one change: each frame is cleared to transparent
    before the next is drawn (`disposal=1`), which the stock writer never
    asks for because its frames are opaque. Without it a moving ball
    leaves a trail of itself around the loop.

    Frame rate comes from the animation's own `interval`, clamped to a
    range a browser will honour. Pillow is on every page (it is what
    `image_input()` decodes into), so nothing extra has to load.
    """
    import tempfile
    from matplotlib.animation import PillowWriter

    class _TransparentFrames(PillowWriter):
        def finish(self):
            self._frames[0].save(
                self.outfile, save_all=True, append_images=self._frames[1:],
                duration=int(1000 / self.fps), loop=0, disposal=1,
            )

    figure = animation._fig
    _recolour_for_theme(figure, _FIGURE_INK)
    interval = getattr(animation, "_interval", None) or 200
    fps = max(1, min(30, round(1000 / interval)))
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "animation.png")
        animation.save(
            path, writer=_TransparentFrames(fps=fps), dpi=110,
            savefig_kwargs={"transparent": True},
        )
        with open(path, "rb") as handle:
            encoded = base64.b64encode(handle.read()).decode("ascii")
    return (
        '<div class="dl-figure">'
        f'<img alt="Animation produced by this cell" src="data:image/png;base64,{encoded}">'
        "</div>"
    )


def _table_html(
    frame, max_rows: int = 20, caption: str | None = None, index: bool = True
) -> str:
    """A DataFrame or Series as a scrollable HTML table.

    Long frames are truncated rather than dumping thousands of rows into the
    page; the note under the table says so, so a reader is never misled about
    how much data they are looking at.

    `index=False` leaves out pandas' own row labels. A Python cell keeps
    them, since the pandas pages teach the index; a SQL cell's result has
    no index of its own, only the 0, 1, 2 pandas numbered it with, which
    sits beside a table's real key and reads as a column of the result.
    """
    pd = _pandas()
    if pd is None:  # pragma: no cover - unreachable once pandas is loaded
        return f'<pre class="dl-repr">{html.escape(repr(frame))}</pre>'

    total = len(frame)
    truncated = max_rows is not None and total > max_rows
    shown = frame.head(max_rows) if truncated else frame

    if isinstance(shown, pd.Series):
        shown = shown.to_frame()

    # pandas escapes cell contents by default; keep it that way.
    table = shown.to_html(border=0, classes=None, escape=True, na_rep="", index=index)

    parts = ['<div class="dl-table-wrap">']
    if caption:
        parts.append(f'<div class="dl-table-caption">{html.escape(str(caption))}</div>')
    parts.append(table)
    if truncated:
        parts.append(
            f'<div class="dl-table-note">Showing the first {max_rows} of {total} rows.</div>'
        )
    parts.append("</div>")
    return "".join(parts)


def _render_value(value) -> None:
    """Render one value into the current cell's output area.

    The rules, in order: `None` renders nothing (so a cell ending in an
    assignment or a `print` stays quiet); DataFrames and Series render as
    tables; matplotlib figures render as PNGs and matplotlib animations as
    animated PNGs; everything else falls back to `repr`, which is what a
    reader coming from a notebook expects.
    """
    if value is None:
        return

    cell = _require_cell()

    if _is_dataframe(value):
        cell.sink.append_html(_table_html(value))
        return

    if _is_figure(value):
        cell.figures_rendered.add(id(value))
        cell.sink.append_html(_figure_html(value))
        return

    # The animation's own figure is what the frames were drawn on, so it must
    # not come round again as a still at the end of the cell.
    if _is_animation(value):
        cell.figures_rendered.add(id(value._fig))
        cell.sink.append_html(_animation_html(value))
        return

    if _is_artist(value):
        return

    cell.sink.append_html(f'<pre class="dl-repr">{html.escape(repr(value))}</pre>')


def _patch_pyplot_show() -> None:
    """Make `plt.show()` mean what someone learning matplotlib expects.

    Every tutorial and every textbook ends a plot with `plt.show()`, so students
    write it whether or not dewlab needs it. Under the non-interactive backend
    matplotlib's own show() draws nothing and warns about a canvas — noise at
    best, and at worst a red block under a plot that rendered perfectly well.

    dewlab's replacement renders the open figures at the point of the call, so a
    cell that draws, prints something, then draws again reads in the order it
    was written. Installed lazily because pyplot may not be imported yet, and
    idempotent because it is called on every cell.
    """
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is None or getattr(plt.show, "_dewlab", False):
        return

    def show(*args, **kwargs):
        """Render the figures drawn so far. Accepts and ignores matplotlib's
        own arguments (`block=`) so existing code keeps working."""
        _flush_figures()

    show._dewlab = True
    plt.show = show


def _flush_figures() -> None:
    """Render any figure the cell created but never returned.

    `plt.plot(...)` followed by nothing is the common case in a tutorial, and a
    reader reasonably expects the plot to appear. Figures are closed afterwards
    so the next cell starts clean.
    """
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is None:
        return
    _patch_pyplot_show()

    cell = _require_cell()
    for number in plt.get_fignums():
        figure = plt.figure(number)
        if id(figure) not in cell.figures_rendered:
            cell.sink.append_html(_figure_html(figure))
    plt.close("all")


_CELL_FILENAME_PREFIX = "<cell "


def cell_filename(cell_id: str, label: str | None = None) -> str:
    """The pseudo-filename a cell's code is compiled under.

    Per cell rather than one shared name, for two reasons: a traceback then
    says which cell it came from, and each cell's source can be registered in
    `linecache` under its own key without a stale entry from another cell
    surfacing the wrong line. `label`, when given, replaces `cell_id`
    entirely, in `linecache`'s own key as well as what a reader sees —
    unlike an id, a label is not guaranteed unique (a reader can name two
    dewmini cells the same thing), so two same-named cells do share one
    `linecache` entry. That's harmless for either cell's own run: this
    module always re-registers a cell's source immediately before running
    it and formats its traceback immediately after, before any other cell
    gets a turn, so the entry a run's own traceback reads back is always
    its own. It would only surface a wrong line for a traceback formatted
    well after the fact, from a stored exception object — nothing in this
    module does that today.
    """
    return f"{_CELL_FILENAME_PREFIX}{label or cell_id}>"


def _is_user_frame(filename: str) -> bool:
    return filename.startswith(_CELL_FILENAME_PREFIX)


def _register_source(filename: str, code: str) -> None:
    """Let `traceback` show the student the line that actually failed.

    A cell's code never touches disk, so `linecache` has nothing to read and a
    traceback would name a line number without ever showing the line. Seeding
    the cache is the standard fix, and to a learner the line matters a great
    deal more than the number does.
    """
    linecache.cache[filename] = (len(code), None, code.splitlines(keepends=True), filename)


def _format_exception(exc: BaseException) -> str:
    """A traceback trimmed to the student's own code.

    The frames from `eval_code_async` and from this module are noise to someone
    learning Python; a NameError should point at the line they wrote, not at
    dewlab's plumbing.

    A syntax error has no frames of the student's at all, because it is raised
    while the code is being compiled rather than while it runs — so trimming
    leaves nothing. This used to fall back to the full traceback, which opened
    every syntax error with two frames of `tutorial_tools.py` before the line
    the student had actually mistyped. That is the wrong thing to show anybody,
    and it is very much the wrong thing to show a reader of *When It Goes
    Wrong*, whose subject is reading these messages.

    But a syntax error carries its own location — filename, line, and the caret
    — and Python prints those from the exception rather than from the stack. So
    where the exception knows where it happened, the stack goes entirely and
    what is left is exactly the part that helps.
    """
    summary = traceback.TracebackException.from_exception(exc)

    for item in [summary] + list(_chained(summary)):
        user_frames = [f for f in item.stack if _is_user_frame(f.filename)]
        if user_frames:
            item.stack = traceback.StackSummary.from_list(user_frames)
        elif getattr(item, "lineno", None) is not None:
            # A syntax error: it says where it is, so the frames that led here
            # are all ours and none of them help.
            item.stack = traceback.StackSummary.from_list([])

    return "".join(summary.format())


def _chained(summary):
    """Walks the chain of "this error happened while handling that other
    error" back to its start.

    In Python, raising an exception while already handling one (a `raise`
    inside an `except` block, or even just a second error happening inside
    that block) doesn't lose the original — Python remembers it on the new
    exception's `__context__` attribute (or `__cause__`, if it was an
    explicit `raise new_error from original_error`). `_format_exception`
    above uses this to trim *every* traceback in the chain down to the
    student's own code, not just the outermost one. `seen` guards against
    looping forever in the (rare, but possible) case where two exceptions
    somehow end up referencing each other.
    """
    seen = []
    current = summary
    while True:
        nxt = current.__cause__ or current.__context__
        if nxt is None or nxt in seen:
            return seen
        seen.append(nxt)
        current = nxt


_ERROR_HINTS = (
    (
        ("unknown url type", "urlopen error", "URLError", "RemoteDisconnected"),
        "Reading a web address directly needs one line of setup here. Python "
        "is running inside a browser tab, so it has no network connection of "
        "its own — it has to borrow the browser's, and pandas doesn't know to "
        "do that until it is told:\n\n"
        "    import pyodide_http\n"
        "    pyodide_http.patch_all()\n\n"
        "Run that once, and pandas reads a URL normally from then on.\n\n"
        "The shorter route, needing no setup at all:\n\n"
        "    df = await load_csv(\"https://example.org/data.csv\")\n\n"
        "Either way, the site you are reading from has to allow other pages "
        "to read it. Many do; some don't, and the error will say so.",
    ),
)


# For "No module named ..." when the module is a library Pyodide ships. A
# cell's imports load before it runs (loadImportedPackages() in
# assets/pyodide-setup.js), so this error means that download failed.
_NOT_DOWNLOADED_HINT = (
    "That library comes with Python here and loads the first time a cell "
    "imports it, so this message means it could not be downloaded. If your "
    "connection dropped, run the cell again once you are back online. If you "
    "are online, this copy of Python was set up without that library.\n\n"
    "For a CSV from the web, `await load_csv(url)` needs no library at all."
)


def _pyodide_ships(module: str) -> bool:
    """Whether `module` is a library on Pyodide's own list. Read from
    Pyodide's import hook, which keeps the list for its own note on this
    error; that note is added only when an error reaches JavaScript, and a
    cell's never does. The name is private, so a release that moves it
    loses the hint and nothing else. Outside Pyodide (the CPython that
    checks solutions) there is no list, and the answer is no."""
    try:
        from _pyodide._importhook import REPODATA_PACKAGES_IMPORT_TO_PACKAGE_NAME as shipped
    except ImportError:
        return False
    return module.split(".")[0] in shipped


def _hint_for(message: str) -> str | None:
    """A plain-English note to sit under a traceback, or None for the many
    errors that are genuinely about the student's own code and where a hint
    would just be noise."""
    for needles, hint in _ERROR_HINTS:
        if any(needle in message for needle in needles):
            return hint
    missing = re.search(r"ModuleNotFoundError: No module named '([\w.]+)'", message)
    if missing and _pyodide_ships(missing.group(1)):
        return _NOT_DOWNLOADED_HINT
    return None


def render_error(message: str) -> None:
    """Show an error block in the current cell. Also called from the runtime.

    A recognised failure gets a second block underneath explaining it — see
    `_hint_for()`. Under the traceback rather than instead of it: the real
    error is still what happened, and a student who goes looking for the
    exact message (in these notes, in a search) should find it.
    """
    cell = _require_cell()
    cell.sink.append_html(f'<pre class="dl-error">{html.escape(message)}</pre>')
    hint = _hint_for(message)
    if hint:
        cell.sink.append_html(f'<pre class="dl-error-hint">{html.escape(hint)}</pre>')


def _begin(cell_id: str, sink, code: str = "", label: str | None = None,
           typed: list[str] | None = None) -> None:
    """Everything that has to happen right before a cell's code runs:
    clear its old output, make it the "current" cell (so the module-level
    functions below like `show()` know which cell they belong to), teach
    `linecache` about its source for tracebacks, and — this is the
    important part — replace `sys.stdout`/`sys.stderr` with the
    `_StreamWriter`s from above, so any `print()` the student's code does
    lands in this cell's output area instead of vanishing into nowhere
    (there's no terminal for it to go to in a browser). `sys.stdin` is
    replaced too (`_Stdin`), so `input()` reads `typed` when the build
    passes a cell's prepared lines, and waits for the reader otherwise.
    """
    global _current
    sink.clear()
    _current = _CellContext(cell_id, sink, label)
    _register_source(_current.filename, code)
    _patch_pyplot_show()
    sys.stdout = _StreamWriter("dl-stdout")
    sys.stderr = _StreamWriter("dl-error")
    sys.stdin = _Stdin(typed)


def _end(value) -> None:
    """The matching cleanup for `_begin()`, always run once a cell finishes
    (successfully or not — see `run_cell`'s `finally` below). Renders
    whatever value the cell's last line produced, flushes any matplotlib
    figures that were drawn but never shown, and — critically — puts
    `sys.stdout`/`sys.stderr`/`sys.stdin` back the way they were
    (`sys.__stdout__` is Python's own untouched original, saved before
    anything could replace it) so a later cell, or anything else in the
    interpreter, doesn't keep writing into a cell that has already
    finished running.
    """
    global _current
    try:
        _render_value(value)
        _flush_figures()
        _current.sink.close_stream()
    finally:
        sys.stdout = sys.__stdout__
        sys.stderr = sys.__stderr__
        sys.stdin = sys.__stdin__
        _current = None


async def run_cell(
    cell_id: str, output_target, code: str, expect: str | None = None, label: str | None = None,
) -> bool:
    """Run one cell's code and render everything it produced.

    Returns True if the code completed without raising. `expect`, when
    given, is evaluated after the run for the report `run_cell_report()`
    returns — it never affects the run itself. `label`, when given, is
    what a traceback's file line calls this cell instead of its own id —
    a tutorial's author-given `name:`, or dewmini's "Cell 3" for a cell
    nobody has named, rather than either's own internal id showing up in
    front of a reader. The whole lifecycle
    lives here, in Python, rather than being split across the JS runtime, so
    output ordering and traceback formatting have exactly one implementation.

    `output_target` is either a real `.dl-output` element (the main-thread
    path: a downloaded page, a page that cannot make a Worker, and the
    Notebook's HTML download) or the `emit` callable
    `assets/pyodide-worker.js` passes for a page running Pyodide in a Worker.
    A callable can never be mistaken for an element, so which sink to build
    is exactly that check.
    """
    from pyodide.code import eval_code_async  # pragma: no cover - browser only

    global _last_report
    sink = _MessageSink(output_target) if callable(output_target) else _DomSink(output_target)
    _begin(cell_id, sink, code, label)
    ok = True
    value = None
    try:
        value = await eval_code_async(
            code, globals=_page_globals, filename=_current.filename
        )
    except KeyboardInterrupt:
        ok = False
        _current.last_error = ("KeyboardInterrupt", "Stopped.")
        _current.sink.close_stream()
        render_error("Stopped.")
    except BaseException as exc:  # noqa: BLE001 - a student's error is normal traffic
        ok = False
        _current.last_error = _describe_error(exc)
        _current.sink.close_stream()
        render_error(_format_exception(exc))
    finally:
        _last_report = _report(ok, _current, expect)
        _end(value if ok else None)
    return ok


# The report of the most recent run_cell(), kept for run_cell_report() —
# see there for why the two are separate functions.
_last_report: dict = {}


def _describe_error(exc: BaseException) -> tuple[str, str]:
    """An exception as (type name, first line of its message): what a staged
    hint's "identical errors" count compares from one run to the next. The
    first line only, because a SyntaxError's message runs on for several
    lines that repeat the offending code, and two runs of the same mistake
    should read as the same mistake."""
    message = str(exc).strip().split("\n", 1)[0]
    return type(exc).__name__, message


def holds(expression: str) -> bool:
    """Whether an author's `expect:` line is true of the page namespace right
    now. Anything that goes wrong evaluating it —
    a name not yet defined, a comparison that raises — is "not yet", not an
    error to show: the expression is the author's and the reader has never
    seen it."""
    try:
        return bool(eval(expression, _page_globals))  # noqa: S307 - the author's own expression
    except BaseException:  # noqa: BLE001
        return False


def _report(ok: bool, cell: "_CellContext", expect: str | None) -> dict:
    """What one run amounted to, for the page's attempt counters: whether it
    raised and which error, whether a SQL query came back empty, and whether
    `expect:` holds. All plain values, so it can cross the Worker's
    postMessage boundary as JSON."""
    error = None
    if cell.last_error:
        error = {"type": cell.last_error[0], "message": cell.last_error[1]}
    return {
        "ok": ok,
        "error": error,
        "empty": cell.last_result_empty,
        "reached": holds(expect) if expect else None,
    }


async def run_cell_report(
    cell_id: str, output_target, code: str, expect: str | None = None, label: str | None = None,
) -> str:
    """run_cell(), plus a JSON report of what the run amounted to — see
    `_report()`. Every page calls this one, through
    assets/pyodide-engine.js; `run_cell()` itself keeps returning a plain
    boolean for the Notebook's HTML download (compose/dewmini.js), which
    starts its own Pyodide and reads it that way. A string rather than a
    dict so the same value crosses both the main-thread call and the
    Worker's postMessage unchanged."""
    global _last_report
    _last_report = {}
    await run_cell(cell_id, output_target, code, expect, label)
    return json.dumps(_last_report)


def reset_page_state() -> None:
    """Clear the shared namespace and every remembered widget value."""
    _page_globals.clear()
    _widget_values.clear()


# ---------------------------------------------------------------- comparing
#
# The comparison view (#312): what the reader's code gives for each of an
# author's inputs, beside what one solution gives. It never says which is
# right. It shows two values, and marks the rows where they differ.

# Long enough for a short list or a small table's first lines; a value
# longer than this is cut, and says so.
_SHOWN_LIMIT = 400


def _copy_namespace(namespace: dict) -> dict:
    """A copy of the page namespace that running code in cannot change the
    original through: every value deep-copied, with one memo shared across
    them, so two names for one list are still two names for one list in the
    copy. A value that cannot be copied (a module, an open database
    connection) is shared as it is, and so is every dunder name, which is
    Python's own bookkeeping rather than the reader's."""
    import copy  # noqa: PLC0415 - only a comparison needs it

    memo: dict = {}
    out: dict = {}
    for name, value in namespace.items():
        if name.startswith("__"):
            out[name] = value
            continue
        try:
            out[name] = copy.deepcopy(value, memo)
        except Exception:  # noqa: BLE001 - uncopyable values are shared instead
            out[name] = value
    return out


async def _run_code(code: str, namespace: dict, filename: str) -> None:
    """Run `code` in `namespace`, top-level `await` included: a solution may
    `await load_csv(...)` the way a cell does."""
    import ast  # noqa: PLC0415

    compiled = compile(code, filename, "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
    result = eval(compiled, namespace)  # noqa: S307 - the author's own solution
    if asyncio.iscoroutine(result):
        await result


async def _evaluate(expression: str, namespace: dict) -> dict:
    """One input's outcome: what it gave, or the error it raised."""
    import ast  # noqa: PLC0415

    try:
        compiled = compile(expression, "<input>", "eval",
                           flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
        value = eval(compiled, namespace)  # noqa: S307 - the author's own input
        if asyncio.iscoroutine(value):
            value = await value
    except BaseException as exc:  # noqa: BLE001 - an error is an outcome to show
        kind, message = _describe_error(exc)
        return {"error": kind, "message": message}
    return {"value": value}


def _shown(outcome: dict) -> dict:
    """An outcome as the page shows it: plain strings, safe to send across
    the Worker's postMessage boundary."""
    if "error" in outcome:
        text = outcome["error"] + (f": {outcome['message']}" if outcome["message"] else "")
        return {"error": text}
    if outcome.get("statement"):
        return {"shown": "no error"}
    try:
        text = repr(outcome["value"])
    except Exception:  # noqa: BLE001
        text = f"<a {type(outcome['value']).__name__} that cannot be shown>"
    if len(text) > _SHOWN_LIMIT:
        text = text[:_SHOWN_LIMIT] + " … (cut short)"
    return {"shown": text}


def _same(a, b) -> bool:
    """Whether two values should read as the same in the table.

    Close floats are the same: 0.1 + 0.2 and 0.3 differ only in a digit
    nobody asked about, and marking that row would be noise. True and 1 are
    not: they print differently, and a reader who wrote one meant it.
    Instances of two separately defined classes compare by their names and
    their attributes, since the reader's class and the solution's are
    never the same class object."""
    import numbers  # noqa: PLC0415

    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, numbers.Number) and isinstance(b, numbers.Number):
        try:
            import cmath  # noqa: PLC0415

            return cmath.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)
        except TypeError:
            return a == b
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return (type(a) is type(b) and len(a) == len(b)
                and all(_same(x, y) for x, y in zip(a, b)))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_same(a[k], b[k]) for k in a)
    numpy = sys.modules.get("numpy")
    if numpy is not None and (isinstance(a, numpy.ndarray) or isinstance(b, numpy.ndarray)):
        try:
            return bool(numpy.shape(a) == numpy.shape(b)
                        and numpy.allclose(a, b, equal_nan=True))
        except Exception:  # noqa: BLE001 - not numbers; fall through
            pass
    pandas = sys.modules.get("pandas")
    if pandas is not None and isinstance(a, (pandas.DataFrame, pandas.Series)):
        try:
            return type(a) is type(b) and bool(a.equals(b))
        except Exception:  # noqa: BLE001
            return False
    if (type(a).__name__ == type(b).__name__ and type(a).__eq__ is object.__eq__
            and hasattr(a, "__dict__") and hasattr(b, "__dict__")):
        return _same(vars(a), vars(b))
    try:
        return bool(a == b)
    except Exception:  # noqa: BLE001 - an == that raises; compare what is shown
        return repr(a) == repr(b)


def _outcomes_same(yours: dict, theirs: dict) -> bool:
    if "error" in yours or "error" in theirs:
        return yours.get("error") == theirs.get("error")
    return _same(yours["value"], theirs["value"])


def _statements(code: str) -> list[str]:
    """A reader's test cell, one top-level statement at a time, as source."""
    import ast  # noqa: PLC0415

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return [code] if code.strip() else []
    return [ast.get_source_segment(code, node) or "" for node in tree.body]


async def _run_statement(statement: str, namespace: dict) -> dict:
    """One test statement's outcome. An expression gives its value; any
    other statement (an `assert`, an assignment) gives None when it runs
    without raising."""
    import ast  # noqa: PLC0415

    try:
        ast.parse(statement, mode="eval")
    except SyntaxError:
        try:
            await _run_code(statement, namespace, "<your test>")
        except BaseException as exc:  # noqa: BLE001
            kind, message = _describe_error(exc)
            return {"error": kind, "message": message}
        return {"value": None, "statement": True}
    return await _evaluate(statement, namespace)


async def compare(solution: str | None, inputs_json: str = "[]",
                  tests: str | None = None, typed_json: str | None = None) -> str:
    """What the reader's code gives for each input, beside what a solution
    gives, as JSON for the page to draw.

    Nothing here changes the reader's namespace. Their side runs in one copy
    of it, taken now, after their own cell; the solution runs in a second
    copy, so it sees the same data their code saw, and whatever it defines
    replaces theirs only in that copy. With no solution, only their side is
    filled in. `tests` is a cell of the reader's own tests: each statement
    runs against their code and against the solution before the author's
    inputs do. Printed output from either side is swallowed, and a figure
    either side draws is closed, so none of it lands in the next cell run.

    Nobody can type during a comparison. `typed_json` is the cell's
    ```typed block, a JSON list of lines: the solution, and each case on
    each side, read them from the first line again, as a program run with
    its input from a file would. Without one, `input()` raises.
    """
    import contextlib  # noqa: PLC0415

    inputs = json.loads(inputs_json or "[]")
    typed = json.loads(typed_json) if typed_json else None

    @contextlib.contextmanager
    def typing():
        saved = sys.stdin
        sys.stdin = _Stdin(typed, live=False)
        try:
            yield
        finally:
            sys.stdin = saved

    pyplot = sys.modules.get("matplotlib.pyplot")
    figures_before = set(pyplot.get_fignums()) if pyplot else set()
    swallowed = io.StringIO()
    result: dict = {"rows": [], "tests": [], "solutionError": None}
    with contextlib.redirect_stdout(swallowed), contextlib.redirect_stderr(swallowed):
        yours = _copy_namespace(_page_globals)
        theirs = None
        if solution is not None:
            theirs = _copy_namespace(_page_globals)
            try:
                with typing():
                    await _run_code(solution, theirs, "<a solution>")
            except BaseException as exc:  # noqa: BLE001
                kind, message = _describe_error(exc)
                result["solutionError"] = f"{kind}: {message}" if message else kind
                theirs = None

        async def row(source: str, run, label: str | None = None) -> dict:
            with typing():
                mine = await run(source, yours)
            entry = {"input": source, "label": label, "yours": _shown(mine)}
            if theirs is not None:
                with typing():
                    other = await run(source, theirs)
                entry["solution"] = _shown(other)
                entry["differ"] = not _outcomes_same(mine, other)
            return entry

        for statement in _statements(tests or ""):
            result["tests"].append(await row(statement, _run_statement))
        for case in inputs:
            result["rows"].append(await row(case["expr"], _evaluate, case.get("label")))
    if pyplot:
        for number in set(pyplot.get_fignums()) - figures_before:
            pyplot.close(number)
    return json.dumps(result)


def _run_toolkit_code(filename: str, code: str, namespace: dict) -> tuple[str, str] | None:
    """Run one piece of toolkit code into `namespace`, with everything it
    prints or shows collected and thrown away. None when it ran, or the
    error as `_describe_error()` gives it."""
    _begin(filename, _RecordingSink(), code)
    try:
        exec(compile(code, _current.filename, "exec"), namespace)  # noqa: S102 - the page's own toolkit
        return None
    except BaseException as exc:  # noqa: BLE001 - a reader's broken version is expected
        return _describe_error(exc)
    finally:
        _end(None)


def _is_placeholder(statement) -> bool:
    """A statement that stands in for a body nobody has written yet: a
    docstring, `...`, `pass`, or `raise NotImplementedError`."""
    import ast  # noqa: PLC0415 - only the toolkit needs it

    if isinstance(statement, ast.Pass):
        return True
    if isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Constant):
        return isinstance(statement.value.value, str) or statement.value.value is Ellipsis
    if isinstance(statement, ast.Raise) and statement.exc is not None:
        raised = statement.exc.func if isinstance(statement.exc, ast.Call) else statement.exc
        return isinstance(raised, ast.Name) and raised.id == "NotImplementedError"
    return False


def _functions_in(code: str) -> dict[str, bool]:
    """The functions `code` defines at its top level, each with whether its
    body is written (anything beyond `_is_placeholder()` statements). Empty
    for code that does not parse: running it will say why."""
    import ast  # noqa: PLC0415

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {}
    return {
        node.name: not all(_is_placeholder(statement) for statement in node.body)
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }


def _imported_names(code: str) -> set[str]:
    """The names `code`'s top-level `import` and `from ... import` lines
    bind. Empty for code that does not parse."""
    import ast  # noqa: PLC0415

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return set()
    names = set()
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                names.add(alias.asname or alias.name.split(".")[0])
    return names


def _load_toolkit(entries_json: str) -> str:
    """Load the toolkit earlier pages built into this page's namespace.

    `entries_json` is a JSON list, in course order, of `{tutorial, cell,
    reference, mine}`: `mine` is the reader's own saved code for that
    cell, or null to use the reference (with `unsaved` true when that is
    because the reader has nothing saved). Output is discarded.

    Each entry runs in a namespace of its own, like a module: a copy of
    the page's namespace as it stands, so it sees the seeded tools and
    every earlier entry. Only what it defines comes back to the page:
    every public name it bound, except the names its own `import` lines
    bound (`_imported_names()`) and modules. So an entry's
    `from itertools import product` stays inside it, and a later entry
    or a page cell that makes its own `product` cannot break the
    functions that relied on the first one: their globals are their own
    entry's namespace.

    The fallback is per function. The reader's code runs; then every
    function the reference defines is taken from the reference where the
    reader's code does not define it, or defines it with an unwritten body
    (a stub: `_is_placeholder()`), read from the reader's source before it
    runs. Those reference functions come from running the reference in a
    namespace of their own, so they call the reference's own helpers. If
    the reader's code raises, everything it did is undone and the whole
    reference runs in its place.

    Returns JSON `{names, entries}`: `names` is every new function or
    class the toolkit defined, in order. Each entry says which code ran
    (`used`: "mine" or "reference"), whether the reader's raised
    (`fell_back`), which functions came from the reference and why
    (`from_reference`: `[{name, why}]`, why being "unwritten" or
    "raised"), what the reference raised if it did (`error`), and the
    names the entry defined. A name counts when it is callable and was
    made here, not imported: its `__module__` is this namespace's own
    `__name__`.
    """
    entries = json.loads(entries_json)
    home = _page_globals.get("__name__")
    all_names: list[str] = []
    report = []
    for entry in entries:
        before = dict(_page_globals)
        space = dict(before)
        label = f"toolkit {entry.get('tutorial', '')} {entry.get('cell', '')}".strip()
        reference = entry.get("reference") or ""
        reference_functions = list(_functions_in(reference))
        mine = entry.get("mine")
        used, fell_back, error = "reference", False, None
        from_reference: list[dict] = []
        imported: set[str] = set()

        if mine is not None:
            written = _functions_in(mine)
            if _run_toolkit_code(label, mine, space) is None:
                used = "mine"
                imported = _imported_names(mine)
                missing = [
                    name for name in reference_functions
                    if not written.get(name, name in space
                                       and space[name] is not before.get(name))
                ]
                if missing:
                    scratch = dict(before)
                    error = _run_toolkit_code(label, reference, scratch)
                    for name in missing:
                        if name in scratch:
                            space[name] = scratch[name]
                            from_reference.append({"name": name, "why": "unwritten"})
            else:
                fell_back = True
                space = dict(before)

        if used == "reference":
            error = _run_toolkit_code(label, reference, space)
            imported = _imported_names(reference)
            if fell_back or entry.get("unsaved"):
                why = "raised" if fell_back else "unwritten"
                from_reference = [{"name": name, "why": why} for name in reference_functions]

        names = []
        for name, value in space.items():
            if (name.startswith("_") or name in imported or isinstance(value, types.ModuleType)
                    or before.get(name) is value):
                continue
            _page_globals[name] = value
            if callable(value) and getattr(value, "__module__", None) == home:
                names.append(name)
        for name in names:
            if name not in all_names:
                all_names.append(name)
        report.append({
            "tutorial": entry.get("tutorial"),
            "cell": entry.get("cell"),
            "used": used,
            "fell_back": fell_back,
            "from_reference": from_reference,
            "error": list(error) if error else None,
            "names": names,
        })
    return json.dumps({"names": all_names, "entries": report})


def show(*values, label: str | None = None) -> None:
    """Render values into this cell's output area.

    The explicit form of what a cell's last expression does automatically —
    useful mid-cell, or for showing several things from one cell.
    """
    cell = _require_cell()
    if label:
        cell.sink.append_html(
            f'<div class="dl-table-caption">{html.escape(str(label))}</div>'
        )
    for value in values:
        _render_value(value)


def show_table(frame, max_rows: int = 20, caption: str | None = None) -> None:
    """Render a DataFrame or Series as a table, truncated to `max_rows`."""
    cell = _require_cell()
    cell.sink.append_html(_table_html(frame, max_rows=max_rows, caption=caption))


# The longest sound play() will make. A second at 44,100 samples a second
# is about 118 KB once encoded, and a cell's output is saved with the page
# (tutorial-runtime.js drops any output over 100 KB only when storage is
# already full), so a minute is a sensible ceiling for a lesson.
PLAY_LONGEST_SECONDS = 60


def _wav_bytes(samples: list[float], rate: int) -> tuple[bytes, int]:
    """16-bit mono WAV bytes for samples between -1 and 1, and how many
    samples had to be cut to fit that range."""
    import array
    import wave

    clipped = 0
    levels = array.array("h")
    for sample in samples:
        if sample > 1 or sample < -1:
            clipped += 1
            sample = 1.0 if sample > 1 else -1.0
        levels.append(int(round(sample * 32767)))
    if sys.byteorder == "big":  # WAV is little-endian, whatever the machine
        levels.byteswap()
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(rate)
        out.writeframes(levels.tobytes())
    return buffer.getvalue(), clipped


def play(samples, rate: int = 8000, label: str | None = None) -> None:
    """Show a player for a sound, under the cell (#415).

    `samples` is a list of numbers from -1 to 1, one for each moment of the
    sound, and `rate` is how many of them make one second. Python in the
    browser cannot reach the speakers itself, so the sound goes into the
    output as a WAV file inside an ordinary audio player, and the reader
    presses play: a browser never starts a sound on its own, and a class
    full of pages that did would be loud. A sample beyond -1 or 1 is cut
    to fit, and the output says how many were, because that is what makes
    a sound crackle."""
    cell = _require_cell()
    if hasattr(samples, "tolist"):  # a numpy array
        samples = samples.tolist()
    try:
        samples = [float(sample) for sample in samples]
    except (TypeError, ValueError):
        raise TypeError("play() needs a list of numbers, one for each sample") from None
    if not isinstance(rate, int) or isinstance(rate, bool) or not 1000 <= rate <= 192000:
        raise ValueError("play()'s rate is samples a second: a whole number from 1000 to 192000")
    if not samples:
        raise ValueError("play() needs at least one sample")
    seconds = len(samples) / rate
    if seconds > PLAY_LONGEST_SECONDS:
        raise ValueError(
            f"That sound is {seconds:.0f} seconds long. play() plays up to "
            f"{PLAY_LONGEST_SECONDS} seconds: try a shorter list of samples."
        )
    data, clipped = _wav_bytes(samples, rate)
    source = "data:audio/wav;base64," + base64.b64encode(data).decode("ascii")
    parts = [f"{seconds:.2f} seconds at {rate:,} samples a second"]
    if label:
        parts.insert(0, str(label))
    note = ""
    if clipped:
        note = (
            f'<p class="dl-sound-note">{clipped:,} of the {len(samples):,} samples were '
            "beyond -1 or 1, so they were cut to fit. That is what makes a sound crackle.</p>"
        )
    cell.sink.append_html(
        '<figure class="dl-sound">'
        f'<audio controls preload="metadata" src="{source}"></audio>'
        f'<figcaption>{html.escape(" · ".join(parts))}</figcaption>'
        f"{note}</figure>"
    )


def _widget_id(explicit: str | None, label: str) -> str:
    """A stable id for a widget within its cell.

    Explicit beats derived; derived beats positional. The point is that the
    same widget keeps the same id across re-runs, so the value a student typed
    survives clicking Run again.
    """
    cell = _require_cell()
    cell.widget_seq += 1
    if explicit:
        return str(explicit)
    slug = "".join(c.lower() if c.isalnum() else "-" for c in str(label)).strip("-")
    slug = "-".join(part for part in slug.split("-") if part)
    return f"{slug or 'widget'}-{cell.widget_seq}"


class _Widget:
    """A handle onto a control rendered in the cell's output area.

    `.value` reads the live DOM every time rather than caching, so a cell that
    reads it after the reader has typed sees what is actually on screen.
    """

    def __init__(self, cell_id: str, widget_id: str, element, kind: str):
        self._cell_id = cell_id
        self._widget_id = widget_id
        self._element = element
        self._kind = kind

    @property
    def id(self) -> str:
        return self._widget_id

    @property
    def value(self):
        if self._kind == "image_input" or self._element is None:
            return _widget_values.get((self._cell_id, self._widget_id))
        control = self._element.querySelector("input, select")
        if control is None:
            return None
        return control.value

    def __repr__(self) -> str:
        return f"<{self._kind} {self._widget_id!r} value={self.value!r}>"


def _remember(cell_id: str, widget_id: str, value) -> None:
    _widget_values[(cell_id, widget_id)] = value


def _require_dom_sink(kind: str) -> _CellContext:
    """For the two widgets that still need a live element on this side.

    `button` has to call Python the moment it is clicked, with no cell
    running, and `image_input` has to read a picked file's bytes — both need
    a DOM reference a `_MessageSink` (a Worker-run page) has no way to hand
    back across the postMessage boundary. `text_input` and `dropdown` do
    not: what they need is the value the reader left behind, which reaches
    the Worker as its own message (`_set_widget_value()` below).
    """
    cell = _require_cell()
    if isinstance(cell.sink, _MessageSink):
        raise RuntimeError(
            f"{kind}() needs a page running Pyodide on the main thread — this "
            "tutorial page runs it in a background Worker, and Worker code has "
            "no direct access to the page to attach the widget to."
        )
    return cell


def _set_widget_value(cell_id: str, widget_id: str, value) -> None:
    """Record what a reader typed or chose, from the page's own side.

    On a Worker page nothing here can watch a control, so the main thread
    watches it instead and posts one message per change
    (`assets/pyodide-worker.js`'s `widget-changed` handler). The value lands
    in the same dict `_remember()` writes and `.value` reads, so a cell that
    runs afterwards sees it with no further machinery. That the value
    arrives between runs rather than during one is the whole reason this
    needs no synchronous call back into the page: a reader types, presses
    Run, and the cell reads what they left.
    """
    _remember(cell_id, widget_id, value)


def _mount_widget(markup: str, cell_id: str, widget_id: str, kind: str, current=None) -> _Widget:
    """Puts a widget's HTML on the page and wires it up to remember what
    the student types into it.

    The `on_change(_event, _cell=cell_id, _wid=widget_id, _control=control)`
    line looks unusual, and it's worth understanding why it's written that
    way rather than just using `cell_id`, `widget_id`, and `control`
    directly inside the function. If several widgets get created (say, in
    a loop, or just several `text_input()` calls in the same cell),
    ordinary variables like `cell_id` would be *shared* by every one of
    those inner functions — by the time a student actually clicks or
    types, `cell_id` might have already changed to a later widget's value.
    Giving each argument a default value captures the *current* value of
    `cell_id`/`widget_id`/`control` at the moment `on_change` is defined,
    once per widget, so each widget's own change handler always uses its
    own values no matter what happens afterward. This is a common Python
    idiom for exactly this problem, sometimes called "binding early."

    `_create_proxy` matters too: this is Python code, but
    `addEventListener` is a JavaScript API — Pyodide's `create_proxy`
    wraps a Python function so JavaScript can call it back like a normal
    JS callback. Skipped (via the `is not None` check) when this file is
    running outside a browser at all, e.g. under the plain-Python tests.
    """
    cell = _require_cell()
    root = cell.sink.append_html(markup)
    widget = _Widget(cell_id, widget_id, root, kind)
    # Seed what the markup was rendered with. Without this a Worker page's
    # `.value` reads None until the reader touches the control, even though
    # the box on screen plainly shows a value — the DOM path never noticed,
    # because there it reads the control itself.
    _widget_values.setdefault((cell_id, widget_id), current)

    if root is not None and _create_proxy is not None:
        control = root.querySelector("input, select")
        if control is not None:
            def on_change(_event, _cell=cell_id, _wid=widget_id, _control=control):
                _remember(_cell, _wid, _control.value)

            control.addEventListener("input", _create_proxy(on_change))
    return widget


def text_input(label: str = "", value: str = "", id: str | None = None) -> _Widget:  # noqa: A002
    """A single-line text box. Read what the reader typed with `.value`."""
    cell = _require_cell()
    widget_id = _widget_id(id, label or "text")
    current = _widget_values.get((cell.cell_id, widget_id), value)
    dom_id = f"dl-w-{html.escape(cell.cell_id)}-{html.escape(widget_id)}"
    markup = (
        '<div class="dl-widget">'
        + (f'<label for="{dom_id}">{html.escape(str(label))}</label>' if label else "")
        + f'<input type="text" id="{dom_id}" value="{html.escape(str(current), quote=True)}">'
        + "</div>"
    )
    return _mount_widget(markup, cell.cell_id, widget_id, "text_input", current)


def dropdown(label: str = "", options=(), value=None, id: str | None = None) -> _Widget:  # noqa: A002
    """A select box over `options`. Read the chosen option with `.value`."""
    cell = _require_cell()
    widget_id = _widget_id(id, label or "choice")
    options = list(options)
    current = _widget_values.get((cell.cell_id, widget_id), value)
    if current is None and options:
        current = options[0]

    dom_id = f"dl-w-{html.escape(cell.cell_id)}-{html.escape(widget_id)}"
    choices = "".join(
        f'<option value="{html.escape(str(option), quote=True)}"'
        + (" selected" if str(option) == str(current) else "")
        + f">{html.escape(str(option))}</option>"
        for option in options
    )
    markup = (
        '<div class="dl-widget">'
        + (f'<label for="{dom_id}">{html.escape(str(label))}</label>' if label else "")
        + f'<select id="{dom_id}">{choices}</select>'
        + "</div>"
    )
    return _mount_widget(markup, cell.cell_id, widget_id, "dropdown", current)


class _Slider(_Widget):
    """A slider's handle. `.value` is a number, not the text a box holds.

    It always reads the remembered value rather than the control: on the
    page, the live slider sits in its cell's strip (`reconcileSliders()` in
    assets/cell-widgets.js), not where this cell's run put the markup, so the
    element this handle was given may no longer be on the page at all. The
    page sends every slider's value in before each run (`seedSliders()`).
    """

    def __init__(self, cell_id, widget_id, element, whole: bool):
        super().__init__(cell_id, widget_id, element, "slider")
        self._whole = whole

    @property
    def value(self):
        raw = _widget_values.get((self._cell_id, self._widget_id))
        if raw is None:
            return None
        number = float(raw)
        return int(round(number)) if self._whole else number


def slider(
    label: str = "",
    low=0,
    high=10,
    step=None,
    value=None,
    id: str | None = None,  # noqa: A002
) -> _Slider:
    """A slider from `low` to `high`. Read where it is with `.value`.

    Moving it runs the cell again, so a plot drawn from `.value` follows
    the thumb. `step` defaults to 1 when `low` and `high` are whole
    numbers, and to a hundredth of the range otherwise; `value` defaults
    to `low`. With whole-number ends and step, `.value` is an `int`.
    """
    cell = _require_cell()
    if not high > low:
        raise ValueError(f"slider() needs high above low; it got low={low!r}, high={high!r}.")
    if step is None:
        step = 1 if isinstance(low, int) and isinstance(high, int) else (high - low) / 100
    if not step > 0:
        raise ValueError(f"slider() needs a step above 0; it got step={step!r}.")
    whole = all(isinstance(n, int) and not isinstance(n, bool) for n in (low, high, step))
    widget_id = _widget_id(id, label or "slider")
    start = low if value is None else min(max(value, low), high)
    current = _widget_values.get((cell.cell_id, widget_id), start)
    dom_id = f"dl-w-{html.escape(cell.cell_id)}-{html.escape(widget_id)}"
    shown = html.escape(str(current))
    markup = (
        '<div class="dl-widget dl-slider">'
        + (f'<label for="{dom_id}">{html.escape(str(label))}</label>' if label else "")
        + f'<input type="range" id="{dom_id}" min="{low}" max="{high}" step="{step}"'
        + f' value="{html.escape(str(current), quote=True)}">'
        + f'<output for="{dom_id}">{shown}</output>'
        + "</div>"
    )
    plain = _mount_widget(markup, cell.cell_id, widget_id, "slider", current)
    return _Slider(cell.cell_id, widget_id, plain._element, whole)


def button(label: str = "Go", on_click=None, id: str | None = None) -> _Widget:  # noqa: A002
    """A button that calls `on_click` when pressed.

    The callback runs with this cell's output area still current, so anything
    it prints or `show`s appends beneath the button rather than vanishing.
    """
    cell = _require_dom_sink("button")
    widget_id = _widget_id(id, label or "button")
    dom_id = f"dl-w-{html.escape(cell.cell_id)}-{html.escape(widget_id)}"
    markup = (
        '<div class="dl-widget">'
        f'<button type="button" class="dl-btn" id="{dom_id}">{html.escape(str(label))}</button>'
        "</div>"
    )

    sink = cell.sink
    root = sink.append_html(markup)
    widget = _Widget(cell.cell_id, widget_id, root, "button")

    if root is not None and on_click is not None and _create_proxy is not None:
        cell_id = cell.cell_id

        def handle(_event):
            """Runs `on_click()` when the button is clicked — which can
            happen long after the cell itself finished running, so this
            can't just reuse `_begin()`/`_end()` (those assume a cell is
            actively running via `run_cell`). Instead it does a smaller,
            self-contained version of the same setup/teardown: remember
            whatever cell was "current" before this click (`previous`,
            which is normally `None`, since no cell is running while the
            student is just clicking a button), temporarily make *this*
            button's cell current and route stdout/stderr into it so
            `print()` inside `on_click` works, run the callback, then put
            everything back exactly as it was — including restoring
            `previous` rather than always resetting to `None`, in case
            this button's own callback somehow triggers another cell
            while it runs.
            """
            global _current
            previous = _current
            _current = _CellContext(cell_id, sink)
            saved_stdout, saved_stderr = sys.stdout, sys.stderr
            sys.stdout = _StreamWriter("dl-stdout")
            sys.stderr = _StreamWriter("dl-error")
            try:
                _render_value(on_click())
                _flush_figures()
            except BaseException as exc:  # noqa: BLE001
                sink.close_stream()
                render_error(_format_exception(exc))
            finally:
                sink.close_stream()
                sys.stdout, sys.stderr = saved_stdout, saved_stderr
                _current = previous

        root.querySelector("button").addEventListener("click", _create_proxy(handle))

    return widget


def image_input(label: str = "Choose an image", id: str | None = None) -> _Widget:  # noqa: A002
    """A file picker limited to image files.

    `.value` is `None` until a reader picks one, then a Pillow `Image` once
    Pillow is loaded on this page, or the file's raw bytes if it is not —
    decoding is a convenience this offers when it can, not a requirement, so
    a page that never asked for Pillow still gets the file rather than an
    import error.
    """
    cell = _require_dom_sink("image_input")
    widget_id = _widget_id(id, label or "image")
    dom_id = f"dl-w-{html.escape(cell.cell_id)}-{html.escape(widget_id)}"
    markup = (
        '<div class="dl-widget">'
        + (f'<label for="{dom_id}">{html.escape(str(label))}</label>' if label else "")
        + f'<input type="file" accept="image/*" id="{dom_id}">'
        + "</div>"
    )
    sink = cell.sink
    root = sink.append_html(markup)
    widget = _Widget(cell.cell_id, widget_id, root, "image_input")

    if root is not None and _create_proxy is not None:
        control = root.querySelector("input")
        cell_id = cell.cell_id

        def on_change(_event, _cell=cell_id, _wid=widget_id, _control=control):
            """See `_mount_widget`'s comment above for why `_cell`/`_wid`/
            `_control` are captured as default-argument values rather than
            used directly.

            Reading the picked file's bytes (`arrayBuffer()`) is itself
            asynchronous — it has to wait for the browser to actually read
            the file off disk — but a DOM `change` event handler can't be
            declared `async` and awaited the normal way; JavaScript just
            fires the event and moves on. So the actual reading happens in
            a separate `async def read()` function, and
            `asyncio.ensure_future(read())` schedules it to run in the
            background without this outer function waiting for it. That's
            why `image_input()`'s `.value` starts out as `None` and only
            becomes the picked image sometime after the student picks a
            file — there's no way to make picking a file instant.
            """
            files = _control.files
            if files is None or files.length == 0:
                return
            picked = files.item(0)

            async def read():
                buf = await picked.arrayBuffer()
                data = buf.to_bytes()
                try:
                    from PIL import Image  # noqa: PLC0415 - deliberately lazy, optional

                    image = Image.open(io.BytesIO(data))
                    image.load()
                except ImportError:
                    image = data
                _remember(_cell, _wid, image)

            asyncio.ensure_future(read())

        control.addEventListener("change", _create_proxy(on_change))

    return widget


async def load_csv(name: str, **read_csv_kwargs):
    """Fetch a CSV and return a DataFrame.

    `name` is either a file in the shared `/data/` folder, or a full URL to
    a CSV somewhere else on the web:

        df = await load_csv("life-expectancy.csv")
        df = await load_csv("https://example.org/some-data.csv")

    A dataset in the shared folder comes from its live source when it has
    one, and from its snapshot, the copy saved in `data/`, when it has not
    or when the source does not answer. A quiet line under the cell says
    which, and how old the copy is, so a number that differs from the
    page's has its reason beside it. See `_load_bundled()`.

    A URL is not in the shared folder, and its failure needs explaining
    rather than reporting. A browser will only let a page read a file from
    another website if that website says it may (the CORS rule); when it
    refuses, the fetch fails with nothing useful attached, and a student
    reasonably concludes their own code is wrong. So a remote failure
    raises a message that says what happened and what to do instead:
    downloading the file and adding it through dewmini's Files section
    always works, because a file already on the machine has no other
    website's permission to ask for.
    """
    import pandas as pd  # noqa: PLC0415 - deliberately lazy

    data = await _load(name)
    return pd.read_csv(io.BytesIO(data), **read_csv_kwargs)


async def load_text(name: str) -> str:
    """Fetch a plain-text file and return its contents as a string.

    `name` is either a file in the shared `/data/` folder, or a full URL to
    a text file somewhere else on the web:

        book = await load_text("pride-and-prejudice.txt")
        page = await load_text("https://example.org/some-page.txt")

    Same shared-folder-or-remote-URL split as `load_csv`, the same quiet
    line about which copy was used, and the same reason a remote failure
    gets a plain message instead of a bare traceback. See `load_csv`, just
    above.
    """
    data = await _load(name)
    return data.decode("utf-8")


def _is_url(name: str) -> bool:
    return name.startswith("http://") or name.startswith("https://")


async def _load(name: str) -> bytes:
    """A file in the shared folder, a web address a dataset in it was saved
    from, or any other web address, in that order of care.

    A page that teaches loading from a web address (Database Methods does)
    names the address, and `data/` keeps a copy of that exact file, marked
    `address: true`. So the address is fetched as the reader asked, and
    when it cannot be reached, the copy stands in, with the same note as
    any other dataset. Any other address gets no copy to fall back to.
    """
    if not _is_url(name):
        return await _load_bundled(name)
    for file_name, entry in (await _dataset_index()).items():
        if entry.get("address") and (entry.get("live") or {}).get("url") == name:
            return await _load_bundled(file_name, shown=name.rsplit("/", 1)[-1])
    return await _fetch_remote(name)


async def _fetch_remote(name: str) -> bytes:
    """A file from another website, with a message that explains a
    failure rather than a traceback that blames the reader's code."""
    from pyodide.http import pyfetch  # pragma: no cover - browser only

    try:
        response = await pyfetch(name)
    except Exception as exc:  # pragma: no cover - browser-only failure path
        raise ConnectionError(
            f"Couldn't fetch {name}.\n\n"
            "That file is on another website, and a browser only allows this "
            "page to read it if that site permits it — many do not. Nothing "
            "is wrong with your code.\n\n"
            "What does always work: download the file yourself, then add it "
            "through Files in the Workbench panel, and load it by name "
            "instead."
        ) from exc
    if response.status != 200:
        raise ConnectionError(
            f"{name} returned HTTP {response.status}.\n\n"
            "The address may have changed, or that site may not be "
            "handing this file out any more. Downloading it yourself and "
            "adding it through Files in the Workbench panel always works."
        )
    return await response.bytes()


async def _load_bundled(name: str, shown: str | None = None) -> bytes:
    """A dataset from the shared folder: live when it can be, the snapshot
    when it cannot.

    The order is the one #324 decided: a dataset with a live source is
    fetched from it, shaped by its recipe into the snapshot's own columns
    (`shape_live()`), and the snapshot is the backup. Any failure on the
    live side uses the snapshot: a website that is down, one that took
    longer than LIVE_SECONDS, a page opened offline, or a change in the
    source's own columns that the recipe no longer fits. None of those is
    the reader's to fix, so none of them stops the cell.

    `shown` is the name the note uses, when the reader asked for the file
    by its web address rather than by its name here.
    """
    entry = (await _dataset_index()).get(name) or {}
    live = entry.get("live")
    if live:
        try:
            raw = await asyncio.wait_for(_fetch_bytes(live["url"]), LIVE_SECONDS)
            data = shape_live(raw, live)
        except Exception:  # noqa: BLE001 - every live failure means the same thing
            data = None
        if data is not None:
            _data_note(data_note(shown or name, entry, used_live=True))
            return data
    data = await _snapshot_bytes(name)
    _data_note(data_note(shown or name, entry, used_live=False))
    return data


async def _dataset_index() -> dict:
    """`data/index.json`, fetched once. A page that cannot reach it still
    loads its data, from the snapshot, without a date to name."""
    global _data_index
    if _data_index is None:
        try:
            _data_index = json.loads(await _fetch_bytes(_data_base + "index.json"))
        except Exception:  # noqa: BLE001 - no index is not an error for the reader
            _data_index = {}
    return _data_index


async def _fetch_bytes(url: str) -> bytes:
    from pyodide.http import pyfetch  # pragma: no cover - browser only

    response = await pyfetch(url)
    if response.status != 200:
        raise ConnectionError(f"{url} returned HTTP {response.status}")
    return await response.bytes()


async def _snapshot_bytes(name: str) -> bytes:
    if name in _data_files:
        import gzip  # noqa: PLC0415 - only a downloaded page needs it

        return gzip.decompress(base64.b64decode(_data_files[name]))
    from pyodide.http import pyfetch  # pragma: no cover - browser only

    response = await pyfetch(_data_base + name)
    if response.status != 200:
        raise FileNotFoundError(
            f"{name} is not in the shared data folder (HTTP {response.status})"
        )
    return await response.bytes()


def shape_live(raw: bytes, live: dict) -> bytes:
    """Turn a live source's CSV into the snapshot's own shape.

    `live` is the `recipe:` block of `data/<name>.yaml`, which
    `data/index.json` carries for a dataset marked `live: true`. Its steps
    run in this order, and each is optional except `columns`:

      skip_through  drop every line up to and including the first one
                    that starts with this text (a header block before
                    the CSV itself)
      rename        {source column: snapshot column}
      missing       values that mean "no value", such as -999
      drop_empty    columns whose empty rows are dropped
      at_least      {column: lowest value kept}
      at_most       {column: highest value kept}
      columns       the snapshot's columns, in its order
      round         {column: decimal places}

    The same function makes the snapshot (`dev/datasets.py --refresh`),
    so on the day a snapshot is saved, the live data and the snapshot are
    the same table. They differ only when the source changes, which is
    what the note under the cell is for.
    """
    import pandas as pd  # noqa: PLC0415 - deliberately lazy

    text = raw.decode("utf-8-sig")
    marker = live.get("skip_through")
    if marker:
        lines = text.splitlines(keepends=True)
        for number, line in enumerate(lines):
            if line.startswith(marker):
                text = "".join(lines[number + 1:])
                break
        else:
            raise ValueError(f"no line starts with {marker!r}")
    # Only an empty cell is missing: pandas would also read "NA", which is
    # Namibia's country code, and a handful of other words as no value.
    frame = pd.read_csv(io.StringIO(text), skipinitialspace=True,
                        keep_default_na=False, na_values=[""])
    frame.columns = [str(column).strip() for column in frame.columns]
    frame = frame.rename(columns=live.get("rename") or {})
    missing = live.get("missing")
    if missing:
        frame = frame.replace(missing, float("nan"))
    for column in live.get("drop_empty") or []:
        frame = frame[frame[column].notna()]
    for column, lowest in (live.get("at_least") or {}).items():
        frame = frame[frame[column] >= lowest]
    for column, highest in (live.get("at_most") or {}).items():
        frame = frame[frame[column] <= highest]
    frame = frame[list(live["columns"])]
    for column, places in (live.get("round") or {}).items():
        frame[column] = frame[column].round(places)
    return frame.to_csv(index=False, lineterminator="\n").encode("utf-8")


def _long_date(iso: str) -> str:
    """"2026-09-26" as "26 September 2026", the way the page says dates."""
    import datetime  # noqa: PLC0415

    day = datetime.date.fromisoformat(iso)
    return f"{day.day} {day.strftime('%B')} {day.year}"


def data_note(name: str, entry: dict, used_live: bool, today=None) -> str:
    """The one line under a cell that says which copy of a dataset it got.

    Three cases. Live: the source's name, and the date of the copy the
    page's own numbers come from, since those can now differ. A snapshot
    that stood in for a live source: its date and age, and that the live
    copy could not be used, which covers a source that did not answer, a
    page offline, and a copy the recipe no longer fits. A dataset with no
    live source: its date only. A page whose index could not be read says
    only the file name.
    """
    import datetime  # noqa: PLC0415

    snapshot = entry.get("snapshot")
    live = entry.get("live") or {}
    if not snapshot:
        return f"Loaded {name}."
    saved = _long_date(snapshot)
    if used_live:
        return (
            f"Loaded {name} from {live.get('source', 'its source')} just now. "
            f"The numbers on this page come from the copy saved on {saved}, "
            "so yours may be a little different."
        )
    if not live:
        return f"Loaded the copy of {name} saved on {saved}."
    today = today or datetime.date.today()
    days = (today - datetime.date.fromisoformat(snapshot)).days
    age = "today" if days <= 0 else "1 day ago" if days == 1 else f"{days} days ago"
    return (
        f"Loaded the copy of {name} saved on {saved} ({age}). "
        f"The live copy from {live.get('source', 'its source')} could not be "
        "used just now, so this is the copy the page was written with."
    )


def _data_note(text: str) -> None:
    """Puts the note under the running cell. Outside a cell, which is where
    a comparison's solution runs, there is nowhere to put it, and nothing
    is lost: the reader's own run already said it."""
    if _current is None:
        return
    _current.sink.append_html(f'<p class="dl-data-note">{html.escape(text)}</p>')


def run_query(conn_or_path, sql: str, params=None, max_rows: int = 20, caption: str | None = None):
    """Run a SQL query and render the results as a table.

    `conn_or_path` is either an already-open `sqlite3.Connection`, or a path
    (or `":memory:"`) passed straight to `sqlite3.connect()` — a short-lived
    connection is opened and closed around this one query in that case, so a
    one-off query doesn't need its own connect/close boilerplate:

        run_query("students.db", "select * from grades where score > ?", (80,))

    Every query commits, including a `CREATE TABLE`/`INSERT`/`UPDATE` — the
    friendlier default for a student who doesn't yet know sqlite3 needs an
    explicit commit(); reach for sqlite3 directly for real transaction
    control. A statement with nothing to fetch (anything but a `SELECT`)
    still runs and commits, it just renders nothing. Either way, the result
    comes back as a DataFrame — table rendering here is the display, not the
    only way to use what came back.
    """
    import sqlite3  # noqa: PLC0415 - deliberately lazy, mirrors load_csv's pandas import
    import pandas as pd  # noqa: PLC0415

    cell = _require_cell()

    owns_connection = isinstance(conn_or_path, str)
    conn = sqlite3.connect(conn_or_path) if owns_connection else conn_or_path
    try:
        cursor = conn.execute(sql, params or ())
        columns = [description[0] for description in cursor.description or []]
        rows = cursor.fetchall()
        conn.commit()
    finally:
        if owns_connection:
            conn.close()

    frame = pd.DataFrame(rows, columns=columns)
    if columns:
        cell.sink.append_html(_table_html(frame, max_rows=max_rows, caption=caption))
    return frame


def _sqlite_table_names(conn) -> list[str]:
    return [row[0] for row in conn.execute(
        "select name from sqlite_master where type = 'table'"
    ).fetchall()]


def _sqlite_typo_suggestion(conn, message: str) -> str | None:
    """A close-spelling guess for a 'no such table'/'no such column'
    message — the same "did you mean" help CPython's own `NameError` and
    `AttributeError` already give, which sqlite3's message never does.
    Only offered above difflib's own similarity cutoff (0.6 by default):
    a wrong guess would be worse than none."""
    table_match = re.match(r"no such table: (.+)", message)
    if table_match:
        close = difflib.get_close_matches(table_match.group(1), _sqlite_table_names(conn), n=1)
        return f"did you mean {close[0]!r}?" if close else None

    column_match = re.match(r"no such column: (.+)", message)
    if column_match:
        # A message can qualify the name ("t.pricee"); only the column's
        # own spelling is being matched, so a table prefix is dropped.
        wrong = column_match.group(1).rsplit(".", 1)[-1]
        real: list[str] = []
        for table in _sqlite_table_names(conn):
            import sqlite3  # noqa: PLC0415 - deliberately lazy, mirrors load_csv's pandas import
            try:
                real.extend(row[1] for row in conn.execute(f"PRAGMA table_info({table})").fetchall())
            except sqlite3.Error:
                continue
        close = difflib.get_close_matches(wrong, real, n=1)
        return f"did you mean {close[0]!r}?" if close else None

    return None


# The order SQL's own clauses have to appear in. Checked only once a
# statement has already failed to run — a reader who put GROUP BY before
# WHERE gets a syntax error with no clue why; sqlite3's own message never
# names the clause it choked on, only the token.
_CLAUSE_ORDER = ("select", "from", "where", "group by", "having", "order by", "limit")


def _clause_order_note(statement: str) -> str | None:
    lowered = statement.lower()
    found = sorted((lowered.index(clause), clause) for clause in _CLAUSE_ORDER if clause in lowered)
    seen = [clause for _, clause in found]
    expected = [clause for clause in _CLAUSE_ORDER if clause in seen]
    if seen != expected:
        return ("SQL clauses have to come in this order: SELECT, FROM, WHERE, "
                "GROUP BY, HAVING, ORDER BY — two of those look swapped here")
    return None


def _sqlite_error_note(conn, message: str, statement: str) -> str | None:
    """A plain-English addition to a raw sqlite3 message, tried in order
    from most to least specific. Returns None for the many failures that
    are genuinely just a mistake in the SQL and where a guess would be
    noise — the same restraint `_hint_for()` above uses for a Python
    traceback."""
    suggestion = _sqlite_typo_suggestion(conn, message)
    if suggestion:
        return suggestion
    if "misuse of aggregate function" in message:
        return ("an aggregate like COUNT()/SUM()/AVG() can't go in WHERE — put "
                "that condition in HAVING instead, after GROUP BY")
    return _clause_order_note(statement)


def _execute_sql(conn, statement: str):
    """`conn.execute()`, with a plain-English addition folded into a
    recognised failure's own message — the same "did you mean" shape
    CPython already gives some of its own exceptions natively. Folded into
    the message itself, not a separate block underneath: `_describe_error()`
    only ever reads a message's first line, so this still groups repeated
    identical mistakes as the same error, and there is nowhere else in the
    call chain between here and the traceback that could add a second
    block after it."""
    import sqlite3  # noqa: PLC0415 - deliberately lazy, mirrors load_csv's pandas import

    try:
        return conn.execute(statement)
    except sqlite3.OperationalError as exc:
        note = _sqlite_error_note(conn, str(exc), statement)
        if note:
            raise sqlite3.OperationalError(f"{exc} — {note}") from exc
        raise


_SQL_FROM_TABLE_RE = re.compile(r"\bfrom\s+([A-Za-z_][A-Za-z0-9_]*)", re.IGNORECASE)
_SQL_WHERE_STRING_EQ_RE = re.compile(
    r"\bwhere\b.*?\b([A-Za-z_][A-Za-z0-9_]*)\s*=\s*('[^']*')", re.IGNORECASE | re.DOTALL,
)


def _empty_result_notes(conn, statement: str) -> list[str]:
    """Plain facts about a query that came back with no rows, checked only
    once it already has — never a guess shown as if it were the answer,
    only what the database itself can confirm: how many rows the table
    named after FROM actually holds, and, for a `column = 'literal'`
    comparison, how many rows the same query would match ignoring case.
    Regex over the statement text, not a real SQL parser — the same
    approximation `_run_sql_cell()`'s own `;`-split already makes, good
    enough for a first table name and a first string comparison."""
    import sqlite3  # noqa: PLC0415 - deliberately lazy, mirrors load_csv's pandas import

    notes = []
    table_match = _SQL_FROM_TABLE_RE.search(statement)
    if table_match:
        table = table_match.group(1)
        try:
            count = conn.execute(f"select count(*) from {table}").fetchone()[0]
        except sqlite3.Error:
            count = None
        if count == 0:
            notes.append(f"{table} has no rows in it yet — that on its own would explain this.")
        elif count is not None:
            notes.append(f"{table} has {count} row(s) in it, so the condition above is what left this empty.")

    where_match = _SQL_WHERE_STRING_EQ_RE.search(statement)
    if where_match:
        column, literal = where_match.group(1), where_match.group(2)
        relaxed = (
            statement[:where_match.start(1)]
            + f"LOWER({column}) = LOWER({literal})"
            + statement[where_match.end(2):]
        )
        try:
            count = conn.execute(f"select count(*) from ({relaxed})").fetchone()[0]
        except sqlite3.Error:
            count = 0
        if count:
            noun = "row" if count == 1 else "rows"
            notes.append(
                f"Ignoring uppercase and lowercase, {count} {noun} would have "
                f"matched — check how {column} is actually stored."
            )
    return notes


def _run_sql_cell(conn, script: str, max_rows: int = 20):
    """dewmini's own SQL cell type — internal plumbing a generated cell
    call reaches, not something a reader is expected to call by name
    themselves; `run_query()` above is the public, one-statement version
    of the same idea.

    Splits `script` into statements on a bare `;` and runs each in
    turn against `conn` — a script, not a single query, is the normal
    shape of a SQL *cell* (`CREATE TABLE` here, `INSERT` there,
    `SELECT` at the end), where `run_query()` only ever runs one
    statement. Only the *last* statement's own result renders: if it
    returned rows (a `SELECT`), as a table without pandas' row numbers
    (`_table_html()`'s `index=False`), plus `_empty_result_notes()`
    if the table came back empty; otherwise, how many rows it touched,
    the way a database console reports a `CREATE`/`INSERT`/`UPDATE`/
    `DELETE`. Every statement commits at the end, same friendlier
    default `run_query()` already made. `_execute_sql()`, not
    `conn.execute()` directly, on every statement — a recognised
    failure gets `_sqlite_error_note()`'s own plain-English addition,
    the same way `run_cell()`'s traceback gets `_ERROR_HINTS`'.

    The split is a bare `;`, not a real SQL parser — a semicolon inside
    a string literal would split somewhere it shouldn't. Good enough
    for what a teaching notebook's SQL cell is for; reach for
    `run_query()` directly, one statement at a time, for anything that
    needs to be exact about it.
    """
    import pandas as pd  # noqa: PLC0415

    cell = _require_cell()
    statements = [s.strip() for s in script.split(";") if s.strip()]
    if not statements:
        return None

    for statement in statements[:-1]:
        _execute_sql(conn, statement)

    cursor = _execute_sql(conn, statements[-1])
    columns = [description[0] for description in cursor.description or []]
    frame = None
    if columns:
        frame = pd.DataFrame(cursor.fetchall(), columns=columns)
        cell.sink.append_html(_table_html(frame, max_rows=max_rows, index=False))
        cell.last_result_empty = len(frame) == 0
        if cell.last_result_empty:
            for note in _empty_result_notes(conn, statements[-1]):
                cell.sink.append_html(f'<pre class="dl-repr">{html.escape(note)}</pre>')
    elif cursor.rowcount >= 0:
        noun = "row" if cursor.rowcount == 1 else "rows"
        cell.sink.append_html(f'<pre class="dl-repr">{cursor.rowcount} {noun} affected.</pre>')
    conn.commit()
    return frame


def _query_rows(sql: str, params: list | None = None) -> list[dict]:
    """The Python half of a full-stack cell's own bridge — internal
    plumbing an app cell's generated JavaScript calls, not something a reader is
    expected to call by name themselves, the same relationship
    `_run_sql_cell()` has to a SQL cell.

    Runs one `SELECT` against the page's own shared `db` connection —
    the same one every `sql exec` cell reads and writes — and returns
    its rows as a list of dicts, column name to value: a plain,
    JSON-safe shape that crosses the worker's postMessage boundary the
    same way `describe_globals()`'s own result does, with no Pyodide
    proxy machinery on the far side. `params` fills in any `?`
    placeholders in `sql`, so a value that came from a reader — typed
    into a search box, say — is bound as one value rather than pasted
    into the query's own text, where a stray quote could change what
    the query does.

    Unlike `_run_sql_cell()`, this needs no `_require_cell()`: an app
    cell's JavaScript calls it directly, outside the normal cell-run
    lifecycle, so there is no cell sink for it to render into and
    nothing here tries to — a bad query's own `sqlite3.Error` is left
    to propagate, for the calling JavaScript to catch and show.
    """
    conn = _page_globals.get("db")
    if conn is None:
        raise RuntimeError(
            "No database connection yet — this page has nothing for a query to run against."
        )
    cursor = conn.execute(sql, params or [])
    columns = [description[0] for description in cursor.description or []]
    rows = [dict(zip(columns, row)) for row in cursor.fetchall()]
    # An app cell's form writes as well as reads — `INSERT` runs here as
    # readily as `SELECT`, and comes back as an empty list because there is
    # no result set to describe. Without this, that write sits in an open
    # transaction: visible on this same connection, so the page looks right,
    # and gone the moment anything rolls back. `_run_sql_cell()` and
    # `run_query()` both commit for the same reason.
    conn.commit()
    return rows


_SUMMARY_LIMIT = 80


def _shape_summary(value: object) -> str | None:
    """"3 rows x 2 columns" for a table, "4 values" for a column, "array(2, 2)"
    for an array — or None for anything that is not shaped like those.

    Recognised by the attributes a value actually has rather than by its
    type's module path. The first version of this keyed on
    `(__module__, __name__)` and hardcoded `pandas.core.frame`, which was
    true of the pandas of the day and false in pandas 3, where public
    classes report `__module__ == "pandas"` — so a DataFrame silently fell
    through to printing its whole self into a sidebar. Duck typing cannot
    break that way when a library rearranges its internals.

    Deliberately does not import pandas or numpy to ask: they may not be
    loaded, and describing a namespace should never be the thing that
    drags them in.
    """
    shape = getattr(value, "shape", None)
    if not isinstance(shape, tuple) or not all(isinstance(n, int) for n in shape):
        return None
    if hasattr(value, "columns") and len(shape) == 2:  # a DataFrame, or close enough
        return f"{shape[0]} rows x {shape[1]} columns"
    if hasattr(value, "index") and len(shape) == 1:  # a Series
        return f"{shape[0]} values"
    return f"array{shape}"


def _summarise(value: object) -> str:
    """One short, human-readable line describing a value — its shape for a
    table or an array, its length for a container, and otherwise a truncated
    repr. Every branch is wrapped, because this runs over whatever a student
    happened to define: a repr that raises is a bug in their object, not a
    reason for the whole panel to go blank."""
    try:
        shaped = _shape_summary(value)
    except Exception:
        shaped = None
    if shaped is not None:
        return shaped
    if isinstance(value, (str, bytes)):
        try:
            text = repr(value)
        except Exception:
            return f"{len(value)} characters"
        return text if len(text) <= _SUMMARY_LIMIT else f"{text[:_SUMMARY_LIMIT - 1]}…"
    if isinstance(value, (list, tuple, set, frozenset, dict)):
        size = len(value)
        noun = "key" if isinstance(value, dict) else "item"
        return f"{size} {noun}{'' if size == 1 else 's'}"
    try:
        text = repr(value)
    except Exception:
        return "(cannot be displayed)"
    return text if len(text) <= _SUMMARY_LIMIT else f"{text[:_SUMMARY_LIMIT - 1]}…"


def describe_globals() -> list[dict]:
    """What is currently defined in the shared namespace, as plain data.

    Powers dewmini's variable inspector: a student can see what their code
    actually made, which turns "I ran a cell and something happened" into
    something inspectable. Returns a list of `{name, type, summary, kind,
    builtin}` dictionaries — plain strings and one plain bool, nothing a
    Pyodide proxy could hide in, so the whole result crosses the worker's
    postMessage boundary without any proxy machinery to destroy() after.

    `kind` separates the three things a namespace holds, so the panel can
    show a student's own data first and keep the furniture out of the way:

      * "data" — what a student's own code made, and what they came to see;
      * "callable" — functions and classes, theirs or ours;
      * "module" — anything imported.

    Each entry also carries `builtin`: true when the name still points at
    whatever this module itself seeded it with — every name in
    `__all__`, freshly (re)bound at boot and after a restart
    (RESEED_GLOBALS_SOURCE, tutorial-runtime.js) — false the moment a
    reader's own code rebinds it to something else. `db` gets the same
    treatment by name rather than by identity: a fresh sqlite3.Connection
    every boot (SEED_SQL_DB_SOURCE) means there is no fixed object to
    compare against, but it is exactly as pre-seeded as anything in
    `__all__` on a page with a SQL cell. The Python panel's own
    Variables/Functions/Packages lists (tutorial-runtime.js) filter this
    out, so "what's defined right now" means what a reader actually put
    there, not the toolbox every page starts with; dewmini's own Variables
    panel ignores the field and keeps showing everything, since compose
    has no such pre-seeded toolbox to distinguish from.

    Names starting with "_" are left out entirely, the same convention
    autocomplete already follows: they are this module's own bookkeeping,
    not anything a reader put there.
    """
    import types  # noqa: PLC0415 - only needed here, and only in this function

    module_globals = globals()
    described = []
    for name, value in list(_page_globals.items()):
        if name.startswith("_"):
            continue
        if isinstance(value, types.ModuleType):
            kind = "module"
        elif callable(value):
            kind = "callable"
        else:
            kind = "data"
        described.append({
            "name": name,
            "type": type(value).__name__,
            "summary": _summarise(value),
            "kind": kind,
            "builtin": name == "db" or module_globals.get(name) is value,
        })
    described.sort(key=lambda entry: entry["name"].lower())
    return described
