"""The Notebook's workbench, in a real browser — everything here (a tab strip
re-pointing a live array, a rail reserving page width, an inspector reading
a Python namespace across a worker boundary) either works in a browser or
does not work at all, which is why this suite exists."""

from __future__ import annotations

import json
import mimetypes
import re
from pathlib import Path

import pytest

from builder.pyodide import pyodide_cdn
from conftest import _open_panel
from playwright.sync_api import expect

NOTEBOOK_PAGE = "compose/notebook.html"


# A resize handle is a sibling of <body>, not a child of the panel it
# resizes (the panel clips its own overflow) -- told apart by data-for,
# same as tests/e2e/test_panel_resize_drag.py's own copy of this helper.
def _handle(panel_id: str) -> str:
    return f'.dl-panel-resize-handle[data-for="{panel_id}"]'


@pytest.fixture(scope="session")
def notebook_url(site_dir, base_url) -> str:
    """Points the Notebook at the local Pyodide staged beside it rather than the
    CDN. The `../` matters: the Notebook boots through compose/notebook.js, one
    directory down from the page, and that relative depth once produced a
    real bug."""
    page = site_dir / NOTEBOOK_PAGE
    assert page.exists(), "build() no longer copies compose/ into the site"
    html = page.read_text()
    INJECTED = 'window.DEWLAB_PYODIDE_BASE ='
    if INJECTED not in html:
        html = html.replace(
            "<head>",
            f'<head>\n<script>{INJECTED} "../pyodide/";</script>',
            1,
        )
        page.write_text(html)
    assert INJECTED in page.read_text(), "the Notebook would boot from the CDN"
    return f"{base_url}/{NOTEBOOK_PAGE}"


@pytest.fixture
def notebook_page(page, notebook_url):
    """Web cells default off, and a reader can turn SQL off; both are
    seeded on here since most of this suite is testing something else and
    would otherwise have to turn each on for itself (the defaults get their
    own tests below, against a page that skips this fixture). Storage is cleared before the
    real load, not after — clearing after the Notebook has already read it would
    leave the page showing state this then thinks is gone."""
    page.goto(notebook_url)
    page.evaluate("""() => {
        localStorage.clear();
        localStorage.setItem('notebook:celltype-web', 'on');
        localStorage.setItem('notebook:celltype-sql', 'on');
    }""")
    page.goto(notebook_url)
    # The toolbar, not #cells-container: an empty notebook's cell
    # container has zero height, which Playwright counts as hidden.
    page.wait_for_selector(".dm-toolbar")
    return page


def add_python_cell(page, code: str) -> None:
    """Through the last insert seam — the toolbar's own Python/Text buttons
    were removed as duplicates of it."""
    page.locator(".dm-insert-btn", has_text="Python").last.click()
    editor = page.locator(".dm-cell-python .cm-content").last
    editor.click()
    page.keyboard.insert_text(code)


def test_a_new_notebook_opens_its_own_tab(notebook_page):
    assert notebook_page.locator("#dm-tabs").is_hidden(), "one notebook should show no tab strip"

    notebook_page.click("#new-notebook")
    assert notebook_page.locator("#dm-tabs").is_visible()
    assert notebook_page.locator(".dm-tab").count() == 2


def test_each_tab_keeps_its_own_cells(notebook_page):
    """Would catch the hazard setCells() exists for — a reassignment that
    detaches `cells` from its notebook looks fine until you switch away and
    back."""
    add_python_cell(notebook_page, "first = 1")
    assert notebook_page.locator(".dm-cell").count() == 1

    notebook_page.click("#new-notebook")
    assert notebook_page.locator(".dm-cell").count() == 0, "a new notebook starts empty"
    add_python_cell(notebook_page, "second = 2")
    add_python_cell(notebook_page, "third = 3")
    assert notebook_page.locator(".dm-cell").count() == 2

    notebook_page.locator(".dm-tab-label").first.click()
    assert notebook_page.locator(".dm-cell").count() == 1
    assert "first = 1" in notebook_page.locator(".dm-cell-python .cm-content").first.inner_text()

    notebook_page.locator(".dm-tab-label").nth(1).click()
    assert notebook_page.locator(".dm-cell").count() == 2


def test_notebooks_survive_a_reload(notebook_page, notebook_url):
    add_python_cell(notebook_page, "kept = 1")
    notebook_page.click("#new-notebook")
    add_python_cell(notebook_page, "also_kept = 2")

    notebook_page.reload()
    notebook_page.wait_for_selector(".dm-toolbar")
    assert notebook_page.locator(".dm-tab").count() == 2


def test_work_saved_before_tabs_is_migrated(page, notebook_url):
    """loadSavedState()'s one-way migration off the old single-notebook key,
    written against that real legacy shape, since the risk here is a
    mismatch with what the migration actually expects. Seeded under the
    Notebook's first name (`dewmini:cells:v1`), as a browser that has kept
    it since has it, so old-names.js renames it on the way."""
    page.goto(notebook_url)
    page.evaluate("""() => {
      localStorage.clear();
      localStorage.setItem("dewmini:cells:v1", JSON.stringify([
        {id: "cell-old", type: "python", content: "from_before = 1", output: "", error: false}
      ]));
    }""")
    page.goto(notebook_url)
    page.wait_for_selector(".dm-cell")

    assert page.locator(".dm-cell").count() == 1
    assert "from_before = 1" in page.locator(".cm-content").first.inner_text()


@pytest.mark.parametrize(
    "open_second,second_panel,first_still_visible",
    [
        (lambda p: p.click("#dm-workbench-toggle"), "#dm-workbench", True),
        (lambda p: _open_panel(p, "#dl-settings-toggle"), "#dl-settings", False),
    ],
    ids=["opposite-edge-panels-coexist", "same-edge-panels-close-each-other"],
)
def test_panel_conflict_rules(notebook_page, open_second, second_panel, first_still_visible):
    """The previous panel logic closed whatever else was open, which is
    right for two panels sharing an edge (library and settings both close
    the other, or the second would simply cover the first) and wrong for
    two on opposite sides (library right, workbench left), which can be
    open together."""
    notebook_page.click("#dm-library-toggle")
    assert notebook_page.locator("#dm-library").is_visible()

    open_second(notebook_page)
    assert notebook_page.locator(second_panel).is_visible()

    if first_still_visible:
        assert notebook_page.locator("#dm-library").is_visible()
        assert notebook_page.evaluate("document.documentElement.hasAttribute('data-dl-panel-left')")
        assert notebook_page.evaluate("document.documentElement.hasAttribute('data-dl-panel-right')")
    else:
        assert notebook_page.locator("#dm-library").is_hidden()


def test_a_rail_survives_clicking_your_own_notebook(notebook_page):
    """A docked rail is a pane, not a popover — dismiss-on-outside-click
    would close the reference every time you clicked your own code."""
    notebook_page.click("#dm-library-toggle")
    add_python_cell(notebook_page, "x = 1")
    assert notebook_page.locator("#dm-library").is_visible()


def test_both_rails_drag_wider_and_the_notebook_gives_up_the_room(browser, notebook_url):
    """The left rail relied on native `resize: horizontal` once — a
    small corner grip facing a full-height strip, whose handle loses half
    its width to the panel's own overflow clipping.

    A wide context, deliberately: the notebook's own reading column
    shares `.dl-page`'s 26rem floor, which holds
    even under a dock — "the lesser evil against text 218px wide", since
    the reader opened that panel. At the suite's default 1280px
    viewport, both rails dragged this wide leave under 26rem between
    them and the column legitimately floors under the right one — the
    documented tradeoff, not the drag mechanism this test means to
    check. A wider context leaves room for both."""
    context = browser.new_context(viewport={"width": 1800, "height": 900})
    notebook_page = context.new_page()
    notebook_page.goto(notebook_url)
    notebook_page.evaluate("""() => {
        localStorage.clear();
        localStorage.setItem('notebook:celltype-web', 'on');
        localStorage.setItem('notebook:celltype-sql', 'on');
    }""")
    notebook_page.goto(notebook_url)
    notebook_page.wait_for_selector(".dm-toolbar")

    notebook_page.click("#dm-library-toggle")
    notebook_page.click("#dm-workbench-toggle")

    def drag(handle, dx):
        box = notebook_page.locator(handle).bounding_box()
        y = box["y"] + box["height"] / 2
        notebook_page.mouse.move(box["x"] + box["width"] / 2, y)
        notebook_page.mouse.down()
        notebook_page.mouse.move(box["x"] + box["width"] / 2 + dx, y, steps=8)
        notebook_page.mouse.up()

    before = notebook_page.locator("#dm-workbench").bounding_box()["width"]
    drag(_handle("dm-workbench"), 140)
    after = notebook_page.locator("#dm-workbench").bounding_box()["width"]
    assert after > before + 100, "the left rail should grow when dragged right"

    right_before = notebook_page.locator("#dm-library").bounding_box()["width"]
    drag(_handle("dm-library"), -140)
    right_after = notebook_page.locator("#dm-library").bounding_box()["width"]
    assert right_after > right_before + 100, "the right rail grows when dragged left"

    left = notebook_page.locator("#dm-workbench").bounding_box()
    right = notebook_page.locator("#dm-library").bounding_box()
    main = notebook_page.locator("main").bounding_box()
    assert main["x"] >= left["x"] + left["width"], "the left rail must not cover the notebook"
    assert main["x"] + main["width"] <= right["x"] + 1, "the right rail must not cover it"
    context.close()


def test_a_rails_width_survives_a_reload(notebook_page, notebook_url):
    notebook_page.click("#dm-library-toggle")
    box = notebook_page.locator(_handle("dm-library")).bounding_box()
    y = box["y"] + box["height"] / 2
    notebook_page.mouse.move(box["x"] + box["width"] / 2, y)
    notebook_page.mouse.down()
    notebook_page.mouse.move(box["x"] + box["width"] / 2 + 150, y, steps=8)
    notebook_page.mouse.up()
    widened = notebook_page.locator("#dm-library").bounding_box()["width"]

    notebook_page.reload()
    notebook_page.wait_for_selector(".dm-toolbar")
    notebook_page.wait_for_selector("#dm-library", state="visible")
    assert abs(notebook_page.locator("#dm-library").bounding_box()["width"] - widened) < 2


def test_the_reference_searches_every_tutorials_terms(notebook_page):
    notebook_page.click("#dm-library-toggle")
    notebook_page.wait_for_function(
        "document.querySelectorAll('#dm-reference-groups dt').length > 0",
        timeout=15_000,
    )
    everything = notebook_page.locator("#dm-reference-groups dt").count()
    assert everything >= 5, "the index should carry the fixture's terms"

    notebook_page.fill("#dm-reference-search", "cell")
    notebook_page.wait_for_function(
        f"document.querySelectorAll('#dm-reference-groups dt').length < {everything}"
    )
    assert notebook_page.locator("#dm-reference-groups dt").count() > 0


@pytest.mark.parametrize("row_id", ["dm-reference-kinds", "dm-reference-subjects"])
def test_a_filter_chip_narrows_to_its_printed_count(notebook_page, row_id):
    """Kind and subject chips share the same rendering and counting logic
    (renderReferenceFilters()/referenceEntryMatches() in notebook.js) —
    every chip already carries its own count, so a filter that would empty
    the list says so before it is pressed, and pressing it leaves exactly
    that many terms."""
    notebook_page.click("#dm-library-toggle")
    notebook_page.wait_for_function(
        f"document.querySelectorAll('#{row_id} button').length > 0",
        timeout=15_000,
    )
    chip = notebook_page.locator(f"#{row_id} button").first
    promised = int("".join(ch for ch in chip.inner_text() if ch.isdigit()))
    chip.click()
    assert notebook_page.locator("#dm-reference-groups dt").count() == promised


def test_the_reference_offers_subject_and_level_up_front(notebook_page):
    """Subject and level are both derived at build time — the fixture
    claims one outcome from each module, so both subjects should appear."""
    notebook_page.click("#dm-library-toggle")
    notebook_page.wait_for_function(
        "document.querySelectorAll('#dm-reference-subjects button').length > 0",
        timeout=15_000,
    )
    subjects = notebook_page.locator("#dm-reference-subjects button").all_inner_texts()
    assert any("Maths" in chip for chip in subjects)
    assert any("Computing" in chip for chip in subjects)

    # Every chip carries its own count, so a filter that would empty the list
    # says so before it is pressed.
    assert all(any(ch.isdigit() for ch in chip) for chip in subjects)
    assert notebook_page.locator("#dm-reference-levels button").count() > 0


def test_the_topics_disclosure_opens_in_flow_and_reports_its_count(notebook_page):
    """Why this is a `<details>` in normal flow, not a popover: opening it
    must push the results down, never sit on top of them — measured,
    because "looks fine" is exactly how an overlay ships. And a
    folded-away filter that is silently active is a trap, so the same
    `<details>`'s summary has to report its own state."""
    notebook_page.click("#dm-library-toggle")
    notebook_page.wait_for_selector("#dm-reference-topics-wrap")

    wrap = notebook_page.locator("#dm-reference-topics-wrap")
    assert wrap.evaluate("el => !el.open"), "it should start closed"
    summary = notebook_page.locator("#dm-reference-topics-summary")
    assert summary.inner_text().strip()

    before = notebook_page.locator("#dm-reference-groups").bounding_box()["y"]
    wrap.locator("summary").click()
    notebook_page.wait_for_function(
        "document.getElementById('dm-reference-topics-wrap').open"
    )

    row = notebook_page.locator("#dm-reference-topics").bounding_box()
    after = notebook_page.locator("#dm-reference-groups").bounding_box()["y"]
    assert after > before, "opening it should push the results down"
    assert row["y"] + row["height"] <= after + 1, "the row must not overlap them"

    topics = notebook_page.locator("#dm-reference-topics button")
    if topics.count() == 0:
        pytest.skip("the fixture's tutorials belong to no curated topic group")
    topics.first.click()
    assert "1" in summary.inner_text()


def test_no_rail_text_shrinks_below_twelve_pixels(notebook_page):
    """At the Texture slider's floor, filter chips used to render at
    10.2px; every small label now carries a `max(…, 12px)` floor."""
    notebook_page.click("#dm-library-toggle")
    notebook_page.wait_for_function(
        "document.querySelectorAll('#dm-reference-subjects button').length > 0",
        timeout=15_000,
    )
    # Drive the root size to the slider's own minimum.
    notebook_page.evaluate(
        "() => document.documentElement.style.setProperty('--dl-font-size', '16px')"
    )
    smallest = notebook_page.evaluate(
        """() => {
            const rail = document.querySelector('.dm-library');
            let min = Infinity;
            for (const el of rail.querySelectorAll('*')) {
                if (!el.textContent.trim()) continue;
                const size = parseFloat(getComputedStyle(el).fontSize);
                if (size < min) min = size;
            }
            return min;
        }"""
    )
    assert smallest >= 12, f"something in the rail renders at {smallest}px"


def test_the_toolbar_offers_openings_not_a_second_way_to_add_a_cell(notebook_page):
    """The toolbar's Python and Text buttons duplicated the insert seams
    below, so they went; the space went to two openings that previously
    only existed on an empty notebook. The seam itself must still be
    suppressed nowhere — removing those toolbar buttons as duplicates would
    otherwise have left no way to start a *blank* cell, only "Start with
    imports"."""
    assert notebook_page.locator(".dm-cell").count() == 0
    assert notebook_page.locator(".dm-insert").count() == 1, "one seam, over an empty notebook"

    notebook_page.locator(".dm-insert-btn", has_text="Python").click()
    assert notebook_page.locator(".dm-cell").count() == 1
    assert notebook_page.locator(".dm-cell-python .cm-content").inner_text().strip() == ""

    toolbar = notebook_page.locator(".dm-toolbar")
    assert toolbar.locator("#dm-show-example").is_visible()
    assert toolbar.locator("#dm-add-imports").is_visible()
    assert toolbar.locator("#add-practice").is_visible()
    assert toolbar.locator("#add-python-cell").count() == 0
    assert toolbar.locator("#add-text-cell").count() == 0

    notebook_page.click("#dm-add-imports")
    assert notebook_page.locator(".dm-cell").count() == 2
    assert "import pandas" in notebook_page.locator(".dm-cell-python .cm-content").last.inner_text()


def test_the_example_runs_to_the_end_without_an_error(notebook_page):
    """See an example is often the first thing a new reader presses. Its
    last cell called check() for a while after #314 retired it, so the
    example ended on a NameError, and nothing ran it to notice."""
    notebook_page.click("#dm-show-example")
    notebook_page.wait_for_selector("#dm-status.dm-status-ok, #dm-status.dm-status-error", timeout=120_000)
    status = notebook_page.locator("#dm-status").inner_text()
    assert notebook_page.locator(".dm-cell.dm-error").count() == 0, status
    assert "dm-status-ok" in notebook_page.locator("#dm-status").get_attribute("class"), status
    assert notebook_page.locator(".dm-cell-output img").count() == 1, "the last cell draws a chart"


def test_an_empty_notebook_offers_its_own_first_cell_buttons(notebook_page):
    """A seam with nothing above or below it read as a divider, not a
    control, so a reader starting from nothing found no way to add a blank
    cell. The empty box carries two buttons; once there is a cell it hides,
    and the seams take over."""
    assert notebook_page.locator(".dm-cell").count() == 0
    assert notebook_page.locator("#dm-empty").is_visible()
    notebook_page.click("#dm-empty-add-python")
    assert notebook_page.locator(".dm-cell").count() == 1
    assert notebook_page.locator(".dm-cell-python .cm-content").inner_text().strip() == ""
    assert notebook_page.locator("#dm-empty").is_hidden()

    notebook_page.once("dialog", lambda dialog: dialog.accept())
    notebook_page.click("#clear-all")
    assert notebook_page.locator("#dm-empty").is_visible()
    notebook_page.click("#dm-empty-add-text")
    assert notebook_page.locator(".dm-cell").count() == 1
    assert notebook_page.locator(".dm-cell-python").count() == 0


def test_delete_takes_two_presses_on_the_icon_or_the_label(notebook_page):
    """The second press lands on the button's icon or label, not the
    button itself; the outside-click check once treated that as outside
    and disarmed the button just before it could delete."""
    notebook_page.click("#dm-empty-add-python")
    notebook_page.locator(".dm-insert-btn", has_text="Python").last.click()
    assert notebook_page.locator(".dm-cell").count() == 2
    first = notebook_page.locator(".dm-cell").first
    first.hover()
    first.locator(".dm-icon-delete .dl-btn-icon").click()
    assert notebook_page.locator(".dm-cell").count() == 2, "the first press only arms it"
    first.locator(".dm-icon-delete .dl-btn-label").click(force=True)
    assert notebook_page.locator(".dm-cell").count() == 1


def test_a_dataset_writes_the_code_to_load_it(notebook_page):
    notebook_page.click("#dm-library-toggle")
    notebook_page.wait_for_selector(".dm-dataset")

    notebook_page.locator(".dm-dataset button").first.click()
    assert notebook_page.locator(".dm-cell").count() == 1
    assert "load_csv" in notebook_page.locator(".cm-content").first.inner_text()


def test_editing_a_run_cell_shows_the_stale_flag_on_the_run_line(notebook_page):
    add_python_cell(notebook_page, "6 * 7")  # a bare expression, so it actually prints something
    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_selector(".dm-cell-output:not(.dm-empty)", timeout=90_000)
    assert "dm-cell-runline-stale" not in notebook_page.locator(".dm-cell-runline").first.get_attribute("class"), \
        "nothing to be stale about yet"

    editor = notebook_page.locator(".dm-cell-python .cm-content").first
    editor.click()
    notebook_page.keyboard.press("End")
    notebook_page.keyboard.insert_text(" + 1")
    assert "dm-cell-runline-stale" in notebook_page.locator(".dm-cell-runline").first.get_attribute("class")

    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_function(
        "!document.querySelector('.dm-cell-runline').classList.contains('dm-cell-runline-stale')"
    )


def test_run_above_resets_the_namespace_first(notebook_page):
    """Runs it twice, since a namespace that isn't actually reset would show
    up as an answer that keeps growing rather than staying the same."""
    add_python_cell(notebook_page, "counter = 1")
    add_python_cell(notebook_page, "counter = counter + 1\ncounter")

    def run_above_on_second_cell():
        cell = notebook_page.locator(".dm-cell").nth(1)
        cell.locator(".dm-icon-more").click()
        cell.locator('.dm-cell-run-menu-item[data-run-menu="above"]').click()
        notebook_page.wait_for_function(
            "document.querySelectorAll('.dm-cell')[1]"
            ".querySelector('.dm-cell-output').innerText.trim().length > 0",
            timeout=90_000,
        )

    run_above_on_second_cell()
    first_output = notebook_page.locator(".dm-cell-output").nth(1).inner_text().strip()
    assert first_output == "2"

    run_above_on_second_cell()
    second_output = notebook_page.locator(".dm-cell-output").nth(1).inner_text().strip()
    assert second_output == "2", "a second 'Run above' should reset, not accumulate"


def test_run_below_keeps_what_came_before_it(notebook_page):
    add_python_cell(notebook_page, "shared = 100\nshared")
    add_python_cell(notebook_page, "shared = shared + 1\nshared")

    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_selector(".dm-cell-output:not(.dm-empty)", timeout=90_000)

    second_cell = notebook_page.locator(".dm-cell").nth(1)
    second_cell.locator(".dm-icon-more").click()
    second_cell.locator('.dm-cell-run-menu-item[data-run-menu="below"]').click()
    notebook_page.wait_for_function(
        "document.querySelectorAll('.dm-cell')[1]"
        ".querySelector('.dm-cell-output').innerText.trim().length > 0",
        timeout=90_000,
    )

    assert "101" in notebook_page.locator(".dm-cell-output").nth(1).inner_text()
    assert "dm-error" not in (second_cell.get_attribute("class") or "")


def test_restart_and_run_all_reruns_from_a_clean_start(notebook_page):
    add_python_cell(notebook_page, "value = 6 * 7\nvalue")
    notebook_page.once("dialog", lambda dialog: dialog.accept())
    _open_panel(notebook_page, "#dl-settings-toggle")
    notebook_page.click("#settings-restart-run-all")
    notebook_page.wait_for_function(
        "document.querySelector('.dm-cell-output')?.innerText.includes('42')",
        timeout=90_000,
    )


@pytest.mark.parametrize(
    "prose,should_render",
    [
        ("Solve $x^2 + 1 = 0$ for x.", True),
        ("It cost $5 or $6, either way.", False),
    ],
    ids=["renders-maths", "dollar-sign-is-not-maths"],
)
def test_a_text_cell_renders_maths_only_when_it_looks_like_maths(notebook_page, prose, should_render):
    """Renders through the same lazily-loaded KaTeX bundle a tutorial page
    uses — but the same guard build.py's own INLINE_MATH_RE carries: "$5"
    in ordinary prose is money, not a broken formula."""
    notebook_page.locator(".dm-insert-btn", has_text="Text").last.click()
    textarea = notebook_page.locator(".dm-textarea").last
    textarea.click()
    notebook_page.keyboard.insert_text(prose)
    textarea.evaluate("el => el.blur()")  # triggers showRendered(), same as clicking away

    rendered = notebook_page.locator(".dm-doc-render").last
    if should_render:
        notebook_page.wait_for_selector(".dl-math .katex", timeout=15_000)
        assert rendered.locator(".dl-math .katex").count() >= 1
    else:
        assert "$5 or $6" in rendered.inner_text()
        assert rendered.locator(".dl-math").count() == 0


def _quiet_text_cell(page):
    page.locator(".dm-insert-btn", has_text="Text").last.click()
    textarea = page.locator(".dm-textarea").last
    textarea.click()
    page.keyboard.insert_text("A note for the reader.")
    textarea.evaluate("el => el.blur()")
    return page.locator(".dm-cell-text").last


def test_a_text_cell_grows_to_fit_its_text_instead_of_scrolling(notebook_page):
    notebook_page.locator(".dm-insert-btn", has_text="Text").last.click()
    textarea = notebook_page.locator(".dm-textarea").last
    textarea.click()
    short = textarea.evaluate("el => el.offsetHeight")
    notebook_page.keyboard.insert_text("\n".join(f"line {n}" for n in range(30)))

    def overflow():
        return textarea.evaluate("el => el.scrollHeight - el.clientHeight")

    assert overflow() <= 1, "typing grows the box rather than scrolling it"
    assert textarea.evaluate("el => el.offsetHeight") > short * 3

    # Back to rendered and into the editor again: the hidden box had no
    # height to measure, so it has to be sized when it is shown.
    textarea.evaluate("el => el.blur()")
    notebook_page.locator(".dm-doc-render").last.click()
    assert overflow() <= 1

    notebook_page.keyboard.press("Control+a")
    notebook_page.keyboard.press("Delete")
    assert textarea.evaluate("el => el.offsetHeight") <= short + 1, "and shrinks again"


def test_a_text_cells_header_buttons_stay_inside_the_cell(notebook_page):
    """The note's four labelled buttons plus the pill and name field are
    wider than a desktop column; the header wraps rather than running past
    the cell's right edge."""
    notebook_page.locator(".dm-insert-btn", has_text="Text").last.click()
    cell = notebook_page.locator(".dm-cell-text").last
    cell.locator(".dm-textarea").click()
    cell_right = cell.evaluate("el => el.getBoundingClientRect().right")
    buttons_right = cell.locator(".dm-cell-header-end").evaluate(
        "el => el.getBoundingClientRect().right")
    assert buttons_right <= cell_right + 1


def assert_head_opacity(page, cell, value: str) -> None:
    """Polls rather than sleeping a fixed 150ms then reading once: the
    0.1s CSS transition (compose/notebook-style.css) usually finishes well
    inside that, but a slow moment leaves it still mid-animation, and a
    single read then catches a value between 0 and 1 — this was seen to
    fail intermittently for exactly that reason. `expect()` retries until
    the value settles or its own timeout is reached."""
    expect(cell.locator(".dm-cell-head")).to_have_css("opacity", value)


def hover_cell(page, cell):
    """A point near the cell's top-left, above where a rendered HTML cell's
    sandboxed iframe sits — :hover does not reliably propagate through a
    cross-origin iframe under CDP-driven input, unlike a real mouse."""
    box = cell.bounding_box()
    page.mouse.move(box["x"] + 15, box["y"] + 15, steps=5)


def test_a_rendered_text_cells_chrome_is_quiet_until_touched(notebook_page):
    """Walks one cell through all three chrome-visibility states: invisible
    until touched, revealed by hovering, and — opacity/pointer-events, not
    display:none, so a keyboard user never needs to hover first — revealed
    by tabbing onto a hidden control too."""
    cell = _quiet_text_cell(notebook_page)
    notebook_page.mouse.move(5, 5)  # away from the cell entirely
    assert_head_opacity(notebook_page, cell, "0")

    cell.hover()
    assert_head_opacity(notebook_page, cell, "1")

    notebook_page.mouse.move(5, 5)
    assert_head_opacity(notebook_page, cell, "0")

    cell.locator(".dm-icon-delete").focus()
    assert_head_opacity(notebook_page, cell, "1")


def _web_cell(page, html="", css=""):
    """Both editors are always visible, so unlike the old separate HTML/CSS
    cell helpers this replaced, there is no blur-to-render step — Render is
    the one explicit trigger."""
    page.locator(".dm-insert-btn", has_text="Web").last.click()
    cell = page.locator(".dm-cell-web").last
    editors = cell.locator(".cm-content")
    if html:
        editors.nth(0).click()
        page.keyboard.insert_text(html)
    if css:
        editors.nth(1).click()
        page.keyboard.insert_text(css)
    if html or css:
        cell.locator(".dm-icon-render").click()
    return cell


def test_a_web_cells_two_editors_are_both_always_visible(notebook_page):
    """No Edit/View toggle, unlike the read-not-run types that keep one —
    the whole point of merging the two old separate HTML/CSS cell types."""
    notebook_page.locator(".dm-insert-btn", has_text="Web").last.click()
    cell = notebook_page.locator(".dm-cell-web").last
    assert cell.locator(".cm-content").count() == 2
    assert cell.locator(".dm-icon-preview").count() == 0
    assert cell.locator(".dm-html-render").is_hidden()


def test_a_web_cells_html_renders_in_a_sandboxed_iframe(notebook_page):
    cell = _web_cell(notebook_page, html="<h2>Hello from HTML</h2>")
    frame_el = cell.locator(".dm-html-frame")
    assert frame_el.get_attribute("sandbox") == "allow-scripts"

    frame = frame_el.content_frame
    assert frame.locator("h2").text_content() == "Hello from HTML"


def test_a_web_cells_script_cannot_reach_the_parent_page(notebook_page):
    """The point of sandbox="allow-scripts" with no allow-same-origin: a
    script runs, but in an opaque-origin document that cannot touch this
    page's own window, localStorage, or DOM — including a cell imported
    from a shared file, not only one the reader wrote themselves."""
    _web_cell(
        notebook_page,
        html='<script>try { window.parent.document.title = "hijacked"; } catch (e) {}</script>',
    )
    notebook_page.wait_for_timeout(300)
    assert notebook_page.title() != "hijacked"


@pytest.mark.parametrize(
    "html",
    ["<h2>Styled</h2><button>Go</button>", ""],
    ids=["with-html", "without-html-falls-back-to-fixed-preview"],
)
def test_a_web_cells_css_styles_the_markup_it_renders(notebook_page, html):
    """What merging the two types unlocks that neither could alone: a CSS
    rule styling the *same* cell's own markup, not a fixed sample page —
    the pairing the old separate CSS cell's design note declined to guess
    at. A CSS-only cell — that old standalone CSS cell's own use case —
    still needs something real to style before the reader writes any
    markup, so it falls back to the fixed preview."""
    cell = _web_cell(
        notebook_page,
        html=html,
        css="h2 { color: rebeccapurple; } button { background: gold; }",
    )
    frame = cell.locator(".dm-html-frame").content_frame
    assert frame.locator("h2").evaluate("el => getComputedStyle(el).color") == "rgb(102, 51, 153)"
    if html:
        assert frame.locator("h2").text_content() == "Styled"
        assert frame.locator("button").evaluate(
            "el => getComputedStyle(el).backgroundColor"
        ) == "rgb(255, 215, 0)"


def test_rendering_a_web_cell_only_happens_on_render_click(notebook_page):
    """Explicit, not on blur — two editors both auto-rendering on focusout
    would fire twice for one edit."""
    notebook_page.locator(".dm-insert-btn", has_text="Web").last.click()
    cell = notebook_page.locator(".dm-cell-web").last
    editor = cell.locator(".cm-content").first
    editor.click()
    notebook_page.keyboard.insert_text("<p>Not rendered yet</p>")
    editor.evaluate("el => el.blur()")
    assert cell.locator(".dm-html-render").is_hidden()

    cell.locator(".dm-icon-render").click()
    assert cell.locator(".dm-html-render").is_visible()


def test_a_web_cells_chrome_is_also_quiet_until_touched(notebook_page):
    cell = _web_cell(notebook_page, html="<p>Hi</p>")
    notebook_page.evaluate("document.activeElement.blur()")
    notebook_page.mouse.move(5, 5)
    assert_head_opacity(notebook_page, cell, "0")

    hover_cell(notebook_page, cell)
    assert_head_opacity(notebook_page, cell, "1")


def test_a_web_cell_survives_a_reload(notebook_page):
    _web_cell(notebook_page, html="<p>Saved HTML</p>", css="p { color: teal; }")
    notebook_page.reload()
    notebook_page.wait_for_selector(".dm-toolbar")
    assert notebook_page.locator(".dm-cell-web").count() == 1
    frame = notebook_page.locator(".dm-cell-web .dm-html-frame").content_frame
    assert "Saved HTML" in frame.locator("p").text_content()
    assert frame.locator("p").evaluate("el => getComputedStyle(el).color") == "rgb(0, 128, 128)"


def test_a_web_cell_can_be_collapsed_and_duplicated(notebook_page):
    cell = _web_cell(notebook_page, html="<p>Some markup</p>")
    hover_cell(notebook_page, cell)
    cell.locator(".dm-collapse-toggle").click()
    assert cell.locator(".dm-cell-content").is_hidden()
    assert cell.locator(".dm-cell-collapsed-summary").is_visible()

    cell.locator(".dm-icon-duplicate").click()
    assert notebook_page.locator(".dm-cell-web").count() == 2


def test_old_html_and_css_cells_migrate_to_web_cells_on_load(notebook_page):
    """Each old `html`/`css` cell (since retired) becomes its own new
    `web` cell — never merged into one, since guessing which HTML an old
    CSS cell was meant to style is exactly the ambiguity this leaves
    unresolved."""
    notebook_page.evaluate(
        """() => {
            localStorage.setItem("notebook:notebooks:v1", JSON.stringify({
                active: "nb-1",
                notebooks: [{
                    id: "nb-1", name: "Notebook",
                    cells: [
                        { id: "c1", type: "html", content: "<p>Old HTML cell</p>", output: "", error: false },
                        { id: "c2", type: "css", content: "h2 { color: rebeccapurple; }", output: "", error: false },
                    ],
                }],
            }));
        }"""
    )
    notebook_page.reload()
    notebook_page.wait_for_selector(".dm-toolbar")

    cells = notebook_page.locator(".dm-cell-web")
    assert cells.count() == 2

    first_frame = cells.nth(0).locator(".dm-html-frame").content_frame
    assert "Old HTML cell" in first_frame.locator("p").text_content()

    second_frame = cells.nth(1).locator(".dm-html-frame").content_frame
    assert second_frame.locator("h2").evaluate("el => getComputedStyle(el).color") == "rgb(102, 51, 153)"


def add_sql_cell(page, script: str) -> None:
    """No blur: a SQL cell keeps Python-shaped chrome (RUNS_AGAINST_SESSION),
    so nothing renders until the reader actually clicks Run."""
    page.locator(".dm-insert-btn", has_text="SQL").last.click()
    editor = page.locator(".dm-cell-sql .cm-content").last
    editor.click()
    page.keyboard.insert_text(script)


@pytest.mark.parametrize(
    "add_cell,selector,code",
    [
        (add_python_cell, ".dm-cell-python", "1 + 1"),
        (add_sql_cell, ".dm-cell-sql", "select 1"),
    ],
    ids=["python", "sql"],
)
def test_a_run_cell_types_chrome_is_never_hidden(notebook_page, add_cell, selector, code):
    """Quiet-until-touched is a text-cell-only affordance — a cell meant to
    be run, not read past (Python or, since it runs against the shared
    session, SQL too), keeps its chrome visible regardless of hover."""
    add_cell(notebook_page, code)
    notebook_page.mouse.move(5, 5)
    cell = notebook_page.locator(selector).last
    assert_head_opacity(notebook_page, cell, "1")
    assert cell.locator(".dm-icon-preview").count() == 0
    assert cell.locator(".dm-cell-runline").count() == 1


def test_a_multi_statement_sql_script_renders_only_its_last_statement(notebook_page):
    """A SQL cell is a script, not a single query, so only its final
    statement's result renders."""
    add_sql_cell(
        notebook_page,
        "CREATE TABLE t (id INTEGER, name TEXT);\n"
        "INSERT INTO t VALUES (1, 'ada'), (2, 'alan');\n"
        "SELECT * FROM t ORDER BY id;",
    )
    notebook_page.locator(".dm-cell-sql .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-sql .dm-cell-output table", timeout=90_000)
    text = notebook_page.locator(".dm-cell-sql .dm-cell-output").last.inner_text()
    assert "ada" in text and "alan" in text


def test_a_non_select_sql_statement_reports_rows_affected(notebook_page):
    add_sql_cell(notebook_page, "CREATE TABLE t (id INTEGER);\nINSERT INTO t VALUES (1), (2), (3);")
    notebook_page.locator(".dm-cell-sql .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-sql .dm-cell-output:not(.dm-empty)", timeout=90_000)
    assert "3" in notebook_page.locator(".dm-cell-sql .dm-cell-output").last.inner_text()


def test_a_python_cell_can_read_what_a_sql_cell_wrote(notebook_page):
    """SQL cells run on Python's own sqlite3 rather than a separate engine
    (the sql.js → sqlite3 pivot), so the shared `db` connection is just
    there for an ordinary Python cell."""
    add_sql_cell(notebook_page, "CREATE TABLE t (id INTEGER, name TEXT);\nINSERT INTO t VALUES (1, 'grace');")
    notebook_page.locator(".dm-cell-sql .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-sql .dm-cell-output:not(.dm-empty)", timeout=90_000)

    add_python_cell(notebook_page, "import pandas as pd\npd.read_sql('select * from t', db)")
    notebook_page.locator(".dm-cell-python .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-python .dm-cell-output table", timeout=90_000)
    assert "grace" in notebook_page.locator(".dm-cell-python .dm-cell-output").last.inner_text()


def test_a_sql_cells_output_survives_a_reload(notebook_page):
    add_sql_cell(notebook_page, "select 6 * 7 as answer;")
    notebook_page.locator(".dm-cell-sql .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-sql .dm-cell-output table", timeout=90_000)

    notebook_page.reload()
    notebook_page.wait_for_selector(".dm-toolbar")
    assert notebook_page.locator(".dm-cell-sql").count() == 1
    assert "42" in notebook_page.locator(".dm-cell-sql .dm-cell-output").last.inner_text()


def test_a_bad_sql_statement_shows_an_error_not_a_silent_failure(notebook_page):
    add_sql_cell(notebook_page, "select * from a_table_that_does_not_exist;")
    notebook_page.locator(".dm-cell-sql .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-sql .dm-cell-output:not(.dm-empty)", timeout=90_000)
    cell = notebook_page.locator(".dm-cell-sql").last
    assert "dm-error" in (cell.get_attribute("class") or "")


def add_js_cell(page, code: str) -> None:
    """Python-shaped chrome, like SQL: no blur, nothing renders until
    Run."""
    page.locator(".dm-insert-btn", has_text="JS").last.click()
    editor = page.locator(".dm-cell-javascript .cm-content").last
    editor.click()
    page.keyboard.insert_text(code)


def test_console_log_is_captured_as_the_cells_output(notebook_page):
    add_js_cell(notebook_page, "console.log('hello from JS', 6 * 7);")
    notebook_page.locator(".dm-cell-javascript .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-javascript .dm-cell-output:not(.dm-empty)", timeout=30_000)
    text = notebook_page.locator(".dm-cell-javascript .dm-cell-output").last.inner_text()
    assert "hello from JS 42" in text


def test_rerunning_a_let_declaring_cell_does_not_throw(notebook_page):
    """Why a JS cell runs through indirect eval rather than an inserted
    <script> tag: a top-level `let` from a <script> tag joins the realm's
    one permanent global scope, so re-running an edited cell would throw
    "already been declared" on its second run; indirect eval's `let` is
    private to that one call."""
    add_js_cell(notebook_page, "let total = 0;\nfor (let i = 1; i <= 5; i++) { total += i; }\nconsole.log('total', total);")
    cell = notebook_page.locator(".dm-cell-javascript").last
    cell.locator(".dm-icon-run").click()
    notebook_page.wait_for_selector(".dm-cell-javascript .dm-cell-output:not(.dm-empty)", timeout=30_000)
    assert "total 15" in cell.locator(".dm-cell-output").inner_text()
    assert "dm-error" not in (cell.get_attribute("class") or "")

    cell.locator(".dm-icon-run").click()
    notebook_page.wait_for_timeout(500)
    assert "total 15" in cell.locator(".dm-cell-output").inner_text()
    assert "dm-error" not in (cell.get_attribute("class") or ""), \
        "re-running an unchanged `let`-declaring cell must not throw"


def test_var_declared_in_one_cell_is_visible_to_a_later_one(notebook_page):
    """The one form of cross-cell persistence indirect eval still gives:
    var/function declarations become real global-object properties, without
    the redeclaration risk `let`/`const` carry (see the test above)."""
    add_js_cell(notebook_page, "var shared = 10;")
    notebook_page.locator(".dm-cell-javascript .dm-icon-run").last.click()
    notebook_page.wait_for_timeout(500)

    add_js_cell(notebook_page, "console.log('shared is', shared + 1);")
    notebook_page.locator(".dm-cell-javascript .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-javascript .dm-cell-output:not(.dm-empty)", timeout=30_000)
    assert "shared is 11" in notebook_page.locator(".dm-cell-javascript .dm-cell-output").last.inner_text()


def test_a_thrown_error_shows_in_the_cells_output(notebook_page):
    add_js_cell(notebook_page, "thisNameDoesNotExist();")
    cell = notebook_page.locator(".dm-cell-javascript").last
    cell.locator(".dm-icon-run").click()
    notebook_page.wait_for_selector(".dm-cell-javascript .dm-cell-output:not(.dm-empty)", timeout=30_000)
    assert "dm-error" in (cell.get_attribute("class") or "")
    assert "thisNameDoesNotExist" in cell.locator(".dm-cell-output").inner_text()


def test_a_js_cells_output_survives_a_reload(notebook_page):
    add_js_cell(notebook_page, "console.log('reload me');")
    notebook_page.locator(".dm-cell-javascript .dm-icon-run").last.click()
    notebook_page.wait_for_selector(".dm-cell-javascript .dm-cell-output:not(.dm-empty)", timeout=30_000)

    notebook_page.reload()
    notebook_page.wait_for_selector(".dm-toolbar")
    assert notebook_page.locator(".dm-cell-javascript").count() == 1
    assert "reload me" in notebook_page.locator(".dm-cell-javascript .dm-cell-output").last.inner_text()


def test_restart_python_tears_down_the_js_session_too(notebook_page):
    """The JS session is torn down and recreated on Restart Python
    exactly like the Pyodide interpreter is."""
    add_js_cell(notebook_page, "var survivesRestart = 42;")
    notebook_page.locator(".dm-cell-javascript .dm-icon-run").last.click()
    notebook_page.wait_for_timeout(500)

    _open_panel(notebook_page, "#dl-settings-toggle")
    notebook_page.wait_for_selector("#settings-restart-python")
    notebook_page.once("dialog", lambda d: d.accept())
    notebook_page.click("#settings-restart-python")
    notebook_page.wait_for_timeout(1000)
    _open_panel(notebook_page, "#dl-settings-toggle")

    add_js_cell(notebook_page, "console.log('survivesRestart is', typeof survivesRestart);")
    cell = notebook_page.locator(".dm-cell-javascript").last
    cell.locator(".dm-icon-run").click()
    notebook_page.wait_for_selector(".dm-cell-javascript .dm-cell-output:not(.dm-empty)", timeout=30_000)
    assert "survivesRestart is undefined" in cell.locator(".dm-cell-output").last.inner_text()


def test_run_all_runs_python_and_javascript_cells_together(notebook_page):
    """"Run all" should not silently skip one type just because Python and
    JavaScript run through different engines."""
    add_js_cell(notebook_page, "console.log('js ran');")
    add_python_cell(notebook_page, "print('py ran')")
    notebook_page.locator("#run-all").click()
    notebook_page.wait_for_function(
        "document.querySelectorAll('.dm-cell-output')[1]?.innerText.trim().length > 0",
        timeout=90_000,
    )
    texts = notebook_page.locator(".dm-cell-output").all_inner_texts()
    assert any("js ran" in t for t in texts)
    assert any("py ran" in t for t in texts)


def test_the_inspector_shows_what_a_cell_actually_made(notebook_page):
    """The inspector against live Python — the part that cannot be faked."""
    notebook_page.click("#dm-workbench-toggle")
    add_python_cell(notebook_page, "answer = 42\nnames = ['ada', 'alan']\ngreeting = 'hello'")

    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_function(
        "document.querySelectorAll('#dm-variables .dm-variable').length >= 3",
        timeout=90_000,
    )

    shown = notebook_page.locator("#dm-variables").inner_text()
    assert "answer" in shown and "42" in shown
    assert "names" in shown and "2" in shown
    assert "greeting" in shown and "str" in shown


def test_the_inspector_folds_away_functions_and_modules(notebook_page):
    """Names seeded into the namespace at boot (show, check, load_csv…)
    would otherwise bury the one variable a reader came to see."""
    notebook_page.click("#dm-workbench-toggle")
    add_python_cell(notebook_page, "mine = 1")

    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_selector("#dm-variables .dm-variables-other", timeout=90_000)

    folded = notebook_page.locator("#dm-variables .dm-variables-other")
    assert not folded.locator("summary").inner_text().startswith("0")
    # The reader's own variable is not inside the folded section.
    assert "mine" not in folded.inner_text()


def test_a_full_storage_keeps_the_code_and_says_what_it_dropped(notebook_page):
    """The old version wrapped its one `setItem` in an empty `catch`, so a
    student who crossed the browser's ~5 MB quota had their work silently
    stop saving. Fills storage from the page itself rather than mocking
    `setItem`, since the behaviour under test is the real quota."""
    headroom = notebook_page.evaluate(
        """() => {
          const chunk = "x".repeat(64 * 1024);
          let i = 0;
          try {
            for (; i < 200; i += 1) localStorage.setItem(`filler:${i}`, chunk);
          } catch {}
          if (i === 0) return 0;
          localStorage.removeItem(`filler:${i - 1}`);
          return i;
        }"""
    )
    assert headroom > 0, "this browser let us write 200 chunks — the quota is not what we assumed"

    add_python_cell(notebook_page, 'print("y" * 300000)')
    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_selector(".dm-cell-output:not(.dm-empty)", timeout=90_000)

    notice = notebook_page.locator("#storage-notice")
    notice.wait_for(state="visible", timeout=30_000)
    assert notice.inner_text().strip()

    add_python_cell(notebook_page, "written_after = 1")

    notebook_page.reload()
    notebook_page.wait_for_selector(".dm-cell")
    assert notebook_page.locator(".dm-cell").count() == 2, "the save stopped working after the big output"
    text = notebook_page.locator(".cm-content").all_inner_texts()
    assert any('print("y" * 300000)' in t for t in text)
    assert any("written_after = 1" in t for t in text)
    assert notebook_page.locator(".dm-cell-output").first.inner_text().strip() == ""


def test_an_ordinary_save_says_nothing_about_storage(notebook_page):
    """The degraded path above must not leak into the normal one."""
    add_python_cell(notebook_page, "small = 1")
    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_function(
        "document.querySelectorAll('.dm-cell').length === 1", timeout=90_000
    )
    assert notebook_page.locator("#storage-notice").is_hidden()


def add_text_cell(page, prose: str) -> None:
    """Waits for the collapse after blur: a text cell's textarea hides and
    its shorter rendered markdown takes its place, so a click begun too
    soon can press one element and release over another."""
    page.locator(".dm-insert-btn", has_text="Text").last.click()
    box = page.locator(".dm-cell-text textarea").last
    box.click()
    page.keyboard.insert_text(prose)
    page.keyboard.press("Tab")
    box.wait_for(state="hidden")


def export_python(page, tmp_path):
    """Clicks the .py download and returns the file's text.

    Through the Settings panel, which is where a reader finds it.
    """
    _open_panel(page, "#dl-settings-toggle")
    with page.expect_download() as caught:
        page.click("#download-python")
    written = tmp_path / "exported.py"
    caught.value.save_as(written)
    _open_panel(page, "#dl-settings-toggle")
    return written


TINY_PNG = (
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
    "YPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="
)

# What real Jupyter leaves in a traceback: terminal colour codes, which are
# instructions to a terminal and line noise in a browser.
ANSI_TRACEBACK = "\x1b[0;31mZeroDivisionError\x1b[0m: division by zero"


def import_file(page, path):
    """Through the real file input, which is what picking a file from the
    Settings panel does."""
    page.set_input_files("#import-ipynb-file", str(path))
    page.wait_for_selector(".dm-tab")


def test_an_imported_notebooks_markdown_renders_tables_fences_lists_and_entities(notebook_page, tmp_path):
    """What a notebook's author writes in a Markdown cell is what the reader
    sees: a pipe table is a table, a fence is a code block that keeps its
    indentation, `&nbsp;` is a space rather than the letters, and a code span
    keeps its asterisks and underscores."""
    source = "\n".join([
        "| Name | Type |", "|---|:-:|", "| `has_letter` | bool |", "|  |  |",
        "",
        "```", "FUNCTION f(x)", "    RETURN $x * 2", "END FUNCTION", "```",
        "",
        "1. First", "2. Second **bold**", "",
        "> Teacher copy.", "",
        "Name:&nbsp;&nbsp;&nbsp;Number: <br> a &lt;b&gt; [site](https://example.com)",
        "",
        "Uses `vowels / letters * 100` and `a * b * c`.",
    ])
    notebook = {"nbformat": 4, "nbformat_minor": 5, "metadata": {}, "cells": [
        {"cell_type": "markdown", "metadata": {}, "source": source.splitlines(keepends=True)},
        {"cell_type": "markdown", "metadata": {},
         "attachments": {"dot.png": {"image/png": TINY_PNG}},
         "source": "![dot](attachment:dot.png)"},
    ]}
    path = tmp_path / "markdown.ipynb"
    path.write_text(json.dumps(notebook))
    import_file(notebook_page, path)
    notebook_page.wait_for_selector(".dm-doc-render")
    note = notebook_page.locator(".dm-doc-render").first

    assert note.locator("table th").all_inner_texts() == ["Name", "Type"]
    assert note.locator("table td").first.locator("code").inner_text() == "has_letter"
    assert note.locator("table tr").count() == 3, "the empty row of a blank data dictionary stays"
    assert note.locator("th.dm-align-center").count() == 1
    assert note.locator("pre.dm-doc-code").inner_text() == (
        "FUNCTION f(x)\n    RETURN $x * 2\nEND FUNCTION"), "indentation and $ survive"
    assert note.locator(".dl-math").count() == 0
    assert note.locator("ol li").all_inner_texts() == ["First", "Second bold"]
    assert note.locator("blockquote").inner_text() == "Teacher copy."
    text = note.inner_text()
    assert "&nbsp;" not in text and "<br>" not in text
    assert "a <b>" in text, "an escaped tag is shown as text, not obeyed"
    assert note.locator("a[href='https://example.com']").count() == 1
    assert note.locator("code").all_inner_texts()[-2:] == ["vowels / letters * 100", "a * b * c"]
    assert note.locator("em").count() == 0
    assert notebook_page.locator(".dm-doc-render img[src^='data:image/png;base64,']").count() == 1


def cell_kinds_and_text(page):
    """Reads the kind from the cell element's own class —
    createCellElement() writes `dm-cell dm-cell-<type>` onto one div, so a
    descendant lookup for `.dm-cell-python` inside `.dm-cell` would find
    nothing and silently call every cell a text cell."""
    page.wait_for_selector(".dm-cell")
    out = []
    for cell in page.locator(".dm-cell").all():
        classes = cell.get_attribute("class") or ""
        if "dm-cell-python" in classes.split():
            cell.locator(".cm-content").wait_for()
            out.append(("python", cell.locator(".cm-content").inner_text()))
        else:
            out.append(("text", cell.locator("textarea").input_value()))
    return out


def test_a_notebook_exported_as_python_comes_back_the_same(notebook_page, tmp_path):
    """`downloadAsPython()` and `parsePyCells()` are each other's inverse.
    Includes the two cases that make the reverse tricky: a code cell's own
    `#` comment, which must not read as note prose, and a note with a blank
    line, written out as a bare `#`."""
    add_text_cell(notebook_page, "A note.\n\nWith a blank line in it.")
    add_python_cell(notebook_page, "# a real comment\ntotal = 1 + 1")
    add_python_cell(notebook_page, "total * 2")

    before = cell_kinds_and_text(notebook_page)
    assert [kind for kind, _ in before] == ["text", "python", "python"]

    exported = export_python(notebook_page, tmp_path)
    import_file(notebook_page, exported)

    assert cell_kinds_and_text(notebook_page) == before


def test_a_plain_script_imports_as_one_python_cell(notebook_page, tmp_path):
    """A file with none of the Notebook's markers arrives whole rather than
    being cut up by guesswork."""
    script = tmp_path / "plain.py"
    script.write_text("import math\n\n# not a cell marker\nprint(math.pi)\n")

    import_file(notebook_page, script)

    cells = cell_kinds_and_text(notebook_page)
    assert len(cells) == 1
    assert cells[0][0] == "python"
    assert "import math" in cells[0][1] and "print(math.pi)" in cells[0][1]


def test_an_exported_file_uses_the_percent_format(notebook_page, tmp_path):
    """Asserted on the file's bytes, not only through the round trip: a
    round trip closes just as neatly on a private format, which is the
    thing this change exists to stop."""
    add_text_cell(notebook_page, "A heading.")
    add_python_cell(notebook_page, "value = 1")

    written = export_python(notebook_page, tmp_path).read_text()

    assert "# %% [markdown]" in written
    assert "\n# %%\nvalue = 1" in written
    assert "---- cell" not in written and "---- note" not in written
    for line in written.splitlines():
        assert line.startswith("#") or not line.strip() or "value = 1" in line


def test_a_percent_file_written_elsewhere_imports_as_cells(notebook_page, tmp_path):
    """The point of the format: a file the Notebook never wrote still opens as
    cells. Uses the shapes other tools actually produce."""
    foreign = tmp_path / "from_vscode.py"
    foreign.write_text(
        "import math\n"
        "\n"
        "# %% [markdown]\n"
        "# What this does.\n"
        "\n"
        "# %% Compute it tags=[\"slow\"]\n"
        "answer = math.sqrt(16)\n"
    )

    import_file(notebook_page, foreign)

    cells = cell_kinds_and_text(notebook_page)
    assert [kind for kind, _ in cells] == ["python", "text", "python"]
    # Code above the first marker is kept, not discarded.
    assert "import math" in cells[0][1]
    assert cells[1][1] == "What this does."
    # A marker's title and tags are not mistaken for a text cell.
    assert "answer = math.sqrt(16)" in cells[2][1]



def test_exporting_twice_does_not_grow_the_notebook(notebook_page, tmp_path):
    """The exported header sits above the first marker so it is not a cell
    — otherwise it would import as a note and accumulate one more of
    itself on every round trip."""
    add_python_cell(notebook_page, "value = 1")

    first = export_python(notebook_page, tmp_path)
    import_file(notebook_page, first)
    after_one = cell_kinds_and_text(notebook_page)

    second = tmp_path / "again.py"
    _open_panel(notebook_page, "#dl-settings-toggle")
    with notebook_page.expect_download() as caught:
        notebook_page.click("#download-python")
    caught.value.save_as(second)
    _open_panel(notebook_page, "#dl-settings-toggle")
    import_file(notebook_page, second)

    assert cell_kinds_and_text(notebook_page) == after_one
    assert second.read_text().count("dewlab Notebook export") == 1


def test_files_saved_under_the_notebooks_first_name_still_open_as_they_were(notebook_page, tmp_path):
    """Until December 2026 a .py began `# dewmini export` and a .ipynb kept
    each cell's kind under `dewmini`. Files saved then live on readers'
    computers for years, so both are still read: the header is still
    discarded, and a SQL cell still comes back as a SQL cell."""
    old_py = tmp_path / "old.py"
    old_py.write_text(
        "# dewmini export — 2026-10-01\n"
        "# Saved from the Notebook.\n"
        "\n"
        "# %%\n"
        "print('from october')\n"
    )
    import_file(notebook_page, old_py)
    cells = cell_kinds_and_text(notebook_page)
    assert cells == [("python", "print('from october')")], cells

    old_ipynb = write_ipynb(tmp_path / "old.ipynb", [{
        "cell_type": "markdown", "metadata": {"dewmini": {"type": "sql"}},
        "source": ["```sql\n", "SELECT 1\n", "```"],
    }])
    import_file(notebook_page, old_ipynb)
    expect(notebook_page.locator(".dm-cell-sql")).to_have_count(1)
    expect(notebook_page.locator(".dm-cell-sql .cm-content")).to_contain_text("SELECT 1")


def test_a_leading_comment_from_another_file_is_kept(notebook_page, tmp_path):
    """The Notebook's own header is discarded on import by matching its first
    line; a comment block someone else wrote is not the Notebook's to throw
    away."""
    foreign = tmp_path / "licensed.py"
    foreign.write_text(
        "# Copyright 2026 Somebody Else.\n"
        "# Licensed under the MIT licence.\n"
        "\n"
        "# %%\n"
        "print('hello')\n"
    )

    import_file(notebook_page, foreign)

    cells = cell_kinds_and_text(notebook_page)
    assert len(cells) == 2, "the licence header was dropped"
    assert "Copyright 2026 Somebody Else." in cells[0][1]
    assert "MIT licence" in cells[0][1]


def run_first_cell_and_wait(page, index=0):
    page.locator(".dm-cell .dm-icon-run").nth(index).click()
    page.wait_for_function(
        "(i) => {"
        " const out = document.querySelectorAll('.dm-cell-output')[i];"
        " return out && out.innerText.trim().length > 0;"
        "}",
        arg=index,
        timeout=120_000,
    )
    return page.locator(".dm-cell-output").nth(index).inner_text().strip()


def test_a_workspace_file_can_be_imported(notebook_page):
    """The point of putting the mount on `sys.path`: before this, the
    workspace was readable but not importable, so a student's second file
    was unreachable from the first."""
    add_python_cell(
        notebook_page,
        'open("/mnt/notebook/shapes.py", "w").write("def area(side):\\n    return side * side\\n")\n'
        "import shapes\n"
        "shapes.area(4)",
    )

    assert run_first_cell_and_wait(notebook_page) == "16"


def test_an_edited_import_is_reported_and_can_be_re_read(notebook_page):
    """Python keeps an imported module in `sys.modules`, so a student who
    fixes their .py and reruns the cell gets the same wrong answer with
    nothing on screen to explain it — the Notebook says so and offers to
    re-read, rather than reloading silently (which every other Python
    environment also does not do)."""
    add_python_cell(
        notebook_page,
        'open("/mnt/notebook/tools.py", "w").write("def double(n):\\n    return n + n\\n")\n'
        "import tools\n"
        "tools.double(5)",
    )
    assert run_first_cell_and_wait(notebook_page) == "10"

    # Editing from another cell: the only way to write into the workspace
    # before a file editor exists.
    add_python_cell(
        notebook_page,
        'open("/mnt/notebook/tools.py", "w").write("def double(n):\\n    return n * 2 + 100\\n")\n'
        '"edited"',
    )
    run_first_cell_and_wait(notebook_page, 1)

    add_python_cell(notebook_page, "tools.double(5)")
    assert run_first_cell_and_wait(notebook_page, 2) == "10", "Python should still be using the old module"

    notice = notebook_page.locator("#stale-imports-notice")
    notice.wait_for(state="visible", timeout=30_000)
    assert "tools.py" in notice.inner_text()

    notebook_page.click("#reload-stale-imports")
    assert notice.is_hidden()

    notebook_page.locator(".dm-cell .dm-icon-run").nth(2).click()
    notebook_page.wait_for_function(
        "document.querySelectorAll('.dm-cell-output')[2].innerText.trim() === '110'",
        timeout=120_000,
    )
def export_ipynb(page, tmp_path, name="exported.ipynb"):
    """Clicks the .ipynb download and returns the parsed notebook."""
    _open_panel(page, "#dl-settings-toggle")
    with page.expect_download() as caught:
        page.click("#download-ipynb")
    written = tmp_path / name
    caught.value.save_as(written)
    _open_panel(page, "#dl-settings-toggle")
    return json.loads(written.read_text())


def write_ipynb(path, cells):
    path.write_text(json.dumps({
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {},
        "cells": cells,
    }))
    return path


def code_cell(source, outputs):
    return {
        "cell_type": "code",
        "metadata": {},
        "execution_count": 1,
        "source": [source],
        "outputs": outputs,
    }


def test_a_printed_output_reaches_the_exported_ipynb(notebook_page, tmp_path):
    """`downloadAsIpynb()` used to write `outputs: []` for every code cell.
    Asserted on nbformat's own shape rather than only through a round trip,
    since the point of the published format is that other programs read
    it."""
    add_python_cell(notebook_page, 'print("forty two")')
    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_selector(".dm-cell-output:not(.dm-empty)", timeout=120_000)

    notebook = export_ipynb(notebook_page, tmp_path)
    outputs = notebook["cells"][0]["outputs"]

    assert len(outputs) == 1
    assert outputs[0]["output_type"] == "stream"
    assert outputs[0]["name"] == "stdout"
    assert "forty two" in "".join(outputs[0]["text"])


def _download_html(notebook_page, site_dir, name):
    """The .html download, written beside the site so its server serves it."""
    _open_panel(notebook_page, "#dl-settings-toggle")
    with notebook_page.expect_download() as caught:
        notebook_page.click("#download-html")
    (site_dir / name).write_text(Path(caught.value.path()).read_text())


def _open_downloaded(notebook_page, site_dir, base_url, name):
    """Opens a downloaded .html. The file asks the CDN for Pyodide, so its
    requests are answered here from the copy staged beside the site."""
    staged = site_dir / "pyodide"

    def from_staged(route):
        file = route.request.url.removeprefix(pyodide_cdn()).split("?")[0]
        if not (staged / file).is_file():
            route.fulfill(status=404, body=f"not staged: {file}")
            return
        kind = "application/wasm" if file.endswith(".wasm") else (
            mimetypes.guess_type(file)[0] or "application/octet-stream")
        route.fulfill(path=str(staged / file), headers={
            "Access-Control-Allow-Origin": "*", "Content-Type": kind,
        })

    reader = notebook_page.context.new_page()
    reader.route(pyodide_cdn() + "**", from_staged)
    reader.goto(f"{base_url}/{name}")
    status = reader.locator("body")
    expect(status).to_contain_text(re.compile("Ready|failed to load"), timeout=180_000)
    assert "failed to load" not in status.inner_text(), status.inner_text()[:600]
    return reader


def test_the_html_download_runs_on_its_own(notebook_page, tmp_path, site_dir, base_url):
    """`downloadAsHtml()` writes a file that starts its own Pyodide and
    writes the Python tools itself (`TOOLS_SRC`, every file in TOOLS_FILES),
    apart from everything else that loads them, and runs from the site's
    own server."""
    add_python_cell(notebook_page, (
        "import pandas as pd\n"
        "import dewlab_tools, tutorial_tools\n"
        "show_table(pd.DataFrame({'planet': ['Mars'], 'moons': [2]}))\n"
        "print('one show:', tutorial_tools.show is dewlab_tools.show)\n"
        "print('compare:', callable(tutorial_tools.compare))"
    ))
    _download_html(notebook_page, site_dir, "downloaded-notebook.html")
    reader = _open_downloaded(notebook_page, site_dir, base_url, "downloaded-notebook.html")

    output = reader.locator(".output").first
    expect(output.locator("table")).to_contain_text("Mars")
    expect(output).to_contain_text("one show: True")
    expect(output).to_contain_text("compare: True")
    reader.close()


def test_the_html_download_runs_sql_cells_against_the_same_db(notebook_page, site_dir, base_url):
    """The copy once labelled a SQL cell "Text", never ran it, and had no
    `db`, so a Python cell that read the table stopped with a NameError.
    Each kind is labelled by what it is, SQL runs, and the code of the two
    kinds the copy cannot run is still there to read."""
    add_sql_cell(notebook_page, "CREATE TABLE moons (planet TEXT, count INTEGER);\n"
                                "INSERT INTO moons VALUES ('Mars', 2);\n"
                                "SELECT * FROM moons")
    add_python_cell(notebook_page, "print('rows:', db.execute('SELECT count FROM moons').fetchall())")
    notebook_page.locator(".dm-insert-btn", has_text="JS").last.click()
    notebook_page.locator(".dm-cell-javascript .cm-content").last.click()
    notebook_page.keyboard.insert_text("console.log('from js')")
    _download_html(notebook_page, site_dir, "downloaded-sql.html")
    reader = _open_downloaded(notebook_page, site_dir, base_url, "downloaded-sql.html")

    heads = reader.locator(".cell-head").all_inner_texts()
    assert [h.lower() for h in heads] == ["sql", "python", "javascript, not run in this copy"], heads
    outputs = reader.locator(".output")
    expect(outputs.nth(0).locator("table")).to_contain_text("Mars")
    expect(outputs.nth(1)).to_contain_text("rows: [(2,)]")
    assert outputs.count() == 2, "a JavaScript cell got an output it cannot fill"
    expect(reader.locator(".cell-javascript .code")).to_contain_text("console.log('from js')")
    reader.close()


def test_an_imported_notebooks_outputs_are_shown(notebook_page, tmp_path):
    """`parseIpynbCells()` used to set every imported cell's output to the
    empty string, silently dropping a notebook's results on import."""
    path = write_ipynb(tmp_path / "with_results.ipynb", [code_cell(
        "print('from the file')\n",
        [{"output_type": "stream", "name": "stdout", "text": ["from the file\n"]}],
    )])

    import_file(notebook_page, path)

    output = notebook_page.locator(".dm-cell-output").first
    output.wait_for(state="visible")
    assert "from the file" in output.inner_text()


def test_an_image_survives_the_round_trip_as_a_png(notebook_page, tmp_path):
    """A figure has to travel as a real `image/png`, not HTML with a
    base64 string buried in it. Goes in as a file and back out as one,
    exercising both translations without paying for a matplotlib figure."""
    path = write_ipynb(tmp_path / "with_figure.ipynb", [code_cell(
        "plot()\n",
        [{"output_type": "display_data", "data": {"image/png": TINY_PNG}, "metadata": {}}],
    )])

    import_file(notebook_page, path)
    assert notebook_page.locator(".dm-cell-output img").count() == 1

    notebook = export_ipynb(notebook_page, tmp_path, "round-tripped.ipynb")
    outputs = notebook["cells"][0]["outputs"]
    assert len(outputs) == 1
    assert "image/png" in outputs[0]["data"], "the figure came back as something other than an image"
    assert "".join(outputs[0]["data"]["image/png"]).strip() == TINY_PNG


def test_an_embedded_sound_survives_import_and_an_address_does_not(notebook_page, tmp_path):
    """A sound from play() (#415), or from Jupyter's own Audio(), is a WAV
    inside the notebook, and keeps its player. A sound from an address is
    dropped, for the same reason a remote image is."""
    wav = "UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAAA="
    html = (
        f'<figure class="dl-sound"><audio controls src="data:audio/wav;base64,{wav}"></audio>'
        "<figcaption>ours</figcaption></figure>"
        f'<audio controls="controls"><source src="data:audio/wav;base64,{wav}" type="audio/wav"></audio>'
        '<audio controls src="https://example.invalid/tracker.wav"></audio>'
    )
    path = write_ipynb(tmp_path / "with_sound.ipynb", [code_cell(
        "play(note)\n",
        [{"output_type": "display_data", "data": {"text/html": [html]}, "metadata": {}}],
    )])

    import_file(notebook_page, path)

    output = notebook_page.locator(".dm-cell-output").first
    output.wait_for(state="visible")
    players = output.locator("audio")
    assert players.count() == 2, "only the two embedded sounds keep a player"
    assert players.nth(0).get_attribute("src").startswith("data:audio/wav;base64,")
    assert players.nth(1).locator("source").get_attribute("src").startswith("data:audio/wav;base64,")
    assert all(players.nth(i).get_attribute("controls") is not None for i in range(2))
    assert "example.invalid" not in output.inner_html()


def test_html_output_from_an_imported_notebook_cannot_bring_anything_active(notebook_page, tmp_path):
    """An imported .ipynb is a file from anywhere, and its HTML outputs go
    into the page — only an allow-list is safe here, since a list of things
    to remove is as good as its author's imagination."""
    hostile = (
        "<table><tr><td>keep this number</td></tr></table>"
        "<script>window.__ranFromNotebook = true;</script>"
        '<img src="x" onerror="window.__ranFromNotebook = true">'
        '<img src="https://example.invalid/tracker.gif">'
        '<a href="javascript:void(0)">a link</a>'
    )
    path = write_ipynb(tmp_path / "hostile.ipynb", [code_cell(
        "frame\n",
        [{"output_type": "display_data", "data": {"text/html": [hostile]}, "metadata": {}}],
    )])

    import_file(notebook_page, path)

    output = notebook_page.locator(".dm-cell-output").first
    output.wait_for(state="visible")

    assert "keep this number" in output.inner_text(), "the table's own content was thrown away"
    assert output.locator("script").count() == 0
    assert output.locator("img").count() == 0, "neither <img> here has a source worth keeping"
    assert output.locator("a").count() == 0, "an anchor is not on the allow-list"
    assert notebook_page.evaluate("window.__ranFromNotebook === true") is False


def test_an_error_output_from_a_file_reads_as_an_error(notebook_page, tmp_path):
    """Real Jupyter leaves terminal colour codes in its traceback text."""
    path = write_ipynb(tmp_path / "with_error.ipynb", [code_cell(
        "1 / 0\n",
        [{
            "output_type": "error",
            "ename": "ZeroDivisionError",
            "evalue": "division by zero",
            "traceback": [ANSI_TRACEBACK],
        }],
    )])

    import_file(notebook_page, path)

    output = notebook_page.locator(".dm-cell-output").first
    output.wait_for(state="visible")
    shown = output.inner_text()
    assert "ZeroDivisionError" in shown and "division by zero" in shown
    assert "0;31m" not in shown, "terminal colour codes reached the page"
    assert output.locator(".dl-error").count() == 1


def switch_view(page, which: str) -> None:
    page.locator(f"#dm-view-{which}").click()


def test_the_file_view_shows_the_notebook_as_one_python_file(notebook_page):
    add_python_cell(notebook_page, "x = 1")
    add_python_cell(notebook_page, "print(x)")
    switch_view(notebook_page, "file")

    text = notebook_page.locator(".dm-fileview-editor .cm-content").inner_text()
    assert "# %%" in text
    assert "x = 1" in text
    assert "print(x)" in text
    assert notebook_page.locator(".dm-cell").count() == 0


def test_a_round_trip_through_the_file_view_loses_nothing(notebook_page):
    """One notebook carries the three payloads a Cells→File→Cells round
    trip has to get right: a note (parsePyCells() round-trips it as a
    `#` comment), a cell whose output is stored under its own id (mint a
    fresh id per cell, without merging by content, and every output in the
    notebook empties silently), and a blank cell (flush() inside
    parsePyCells() used to skip any cell whose content was blank after
    trimming, so a reader who inserted a fresh cell, or cleared one out
    while editing, lost it the moment the view switched back)."""
    add_python_cell(notebook_page, "print('kept')")
    before = run_first_cell_and_wait(notebook_page)
    assert before == "kept"

    notebook_page.locator(".dm-insert-btn", has_text="Text").last.click()
    notebook_page.locator(".dm-cell-text textarea").last.fill("A note about it")
    notebook_page.locator("h1").click()  # blur, so the text cell commits

    notebook_page.locator(".dm-insert-btn", has_text="Python").last.click()  # left blank

    assert notebook_page.locator(".dm-cell").count() == 3

    switch_view(notebook_page, "file")
    text = notebook_page.locator(".dm-fileview-editor .cm-content").inner_text()
    assert "# %% [markdown]" in text
    assert "# A note about it" in text

    switch_view(notebook_page, "cells")

    assert notebook_page.locator(".dm-cell").count() == 3, "the blank cell must survive too"
    assert notebook_page.locator(".dm-cell-output").first.inner_text().strip() == "kept"
    kinds = notebook_page.evaluate(
        "() => [...document.querySelectorAll('.dm-cell')]"
        ".map(c => c.className.includes('dm-cell-text') ? 'text' : 'python')"
    )
    assert kinds == ["python", "text", "python"]


def cells_by_kind(page):
    """Each cell's kind, from its class, and the text of each of its code
    editors: one for SQL and JavaScript, two for a web cell (HTML, CSS)."""
    return page.evaluate("""() => [...document.querySelectorAll('.dm-cell')].map((c) => [
        ['python', 'text', 'sql', 'javascript', 'web'].find((k) => c.classList.contains('dm-cell-' + k)),
        [...c.querySelectorAll('.cm-content')].map((e) => e.innerText),
    ])""")


def three_cells_python_cannot_run(page):
    add_sql_cell(page, "CREATE TABLE pets (name TEXT);\nSELECT * FROM pets;")
    add_js_cell(page, "console.log(6 * 7);")
    _web_cell(page, "<h1>Hi</h1>", "h1 { color: teal; }")
    cells = cells_by_kind(page)
    assert [kind for kind, _ in cells] == ["sql", "javascript", "web"]
    return cells


def test_sql_javascript_and_web_cells_survive_the_file_view(notebook_page):
    """The File view writes the notebook as Python and reads it back. These
    three used to go in as code under a bare `# %%`, so each came back as a
    Python cell, and a web cell's CSS came back inside its HTML."""
    before = three_cells_python_cannot_run(notebook_page)
    switch_view(notebook_page, "file")
    text = notebook_page.locator(".dm-fileview-editor .cm-content").inner_text()
    assert "# %% [sql]" in text and "# SELECT * FROM pets;" in text
    switch_view(notebook_page, "cells")
    assert cells_by_kind(notebook_page) == before


@pytest.mark.parametrize("suffix", [".py", ".ipynb"])
def test_sql_javascript_and_web_cells_survive_a_download(notebook_page, tmp_path, suffix):
    """The .py used to be a file Python refused, and came back as Python
    cells; the .ipynb came back as Text cells."""
    before = three_cells_python_cannot_run(notebook_page)
    _open_panel(notebook_page, "#dl-settings-toggle")
    with notebook_page.expect_download() as caught:
        notebook_page.click("#download-python" if suffix == ".py" else "#download-ipynb")
    written = tmp_path / f"exported{suffix}"
    caught.value.save_as(written)
    _open_panel(notebook_page, "#dl-settings-toggle")

    if suffix == ".py":
        compile(written.read_text(), str(written), "exec")
    else:
        cells = json.loads(written.read_text())["cells"]
        assert [cell["metadata"]["dewlab"]["type"] for cell in cells] == ["sql", "javascript", "web"]
        # Jupyter, Colab and GitHub show these as code that does not run.
        assert "".join(cells[0]["source"]).startswith("```sql\n")

    import_file(notebook_page, written)
    assert cells_by_kind(notebook_page) == before


def test_editing_in_the_file_view_reaches_the_cells(notebook_page):
    add_python_cell(notebook_page, "x = 1")
    switch_view(notebook_page, "file")

    editor = notebook_page.locator(".dm-fileview-editor .cm-content")
    editor.click()
    notebook_page.keyboard.press("Control+End")
    notebook_page.keyboard.insert_text("\n# %%\ny = 2\n")

    switch_view(notebook_page, "cells")
    contents = notebook_page.evaluate(
        "() => [...document.querySelectorAll('.dm-cell .cm-content')]"
        ".map(e => e.innerText.trim())"
    )
    assert any("y = 2" in c for c in contents)


def test_the_file_view_survives_a_reload(notebook_page, notebook_url):
    add_python_cell(notebook_page, "x = 1")
    switch_view(notebook_page, "file")
    notebook_page.goto(notebook_url)
    notebook_page.wait_for_selector(".dm-fileview-editor")
    assert notebook_page.locator("#dm-view-file").get_attribute("aria-pressed") == "true"


def test_running_the_file_runs_the_whole_thing_in_order(notebook_page):
    add_python_cell(notebook_page, "a = 2")
    add_python_cell(notebook_page, "print(a * 3)")
    switch_view(notebook_page, "file")

    notebook_page.locator(".dm-fileview-run").click()
    notebook_page.wait_for_function(
        "() => {"
        " const out = document.querySelector('.dm-fileview-output');"
        " return out && out.innerText.trim() === '6';"
        "}",
        timeout=120_000,
    )


def write_workspace_file(page, name: str, text: str) -> None:
    """Through a cell rather than the filesystem interface directly, since
    that is how a student's own file gets there, and it guarantees Python
    has started before the Files panel is asked for a listing."""
    add_python_cell(page, f"open({name!r}, 'w').write({text!r})")
    run_first_cell_and_wait(page, page.locator(".dm-cell").count() - 1)


def open_files_panel(page):
    page.locator("#dm-workbench-toggle").click()
    page.wait_for_selector("#settings-file-list li")


def test_a_py_file_in_the_workspace_opens_as_a_file(notebook_page):
    write_workspace_file(notebook_page, "shapes.py", "def area(r):\n    return 3.14 * r * r\n")
    open_files_panel(notebook_page)

    notebook_page.locator(".dm-filelist-item-name", has_text="shapes.py").click()
    notebook_page.wait_for_selector(".dm-fileview-editor")

    assert notebook_page.locator("#dm-view-file").get_attribute("aria-pressed") == "true"
    assert "def area" in notebook_page.locator(".dm-fileview-editor .cm-content").inner_text()


def test_an_ipynb_in_the_workspace_opens_as_cells(notebook_page):
    """Opens rendered rather than as a file, because that format carries
    outputs."""
    notebook = (
        '{"nbformat": 4, "nbformat_minor": 5, "metadata": {}, "cells": ['
        '{"cell_type": "code", "execution_count": null, "metadata": {},'
        ' "source": ["print(\\"from a file\\")"], "outputs": []}]}'
    )
    write_workspace_file(notebook_page, "saved.ipynb", notebook)
    open_files_panel(notebook_page)

    notebook_page.locator(".dm-filelist-item-name", has_text="saved.ipynb").click()
    notebook_page.wait_for_selector(".dm-cell")

    assert notebook_page.locator("#dm-view-cells").get_attribute("aria-pressed") == "true"
    contents = notebook_page.evaluate(
        "() => [...document.querySelectorAll('.dm-cell .cm-content')]"
        ".map(e => e.innerText)"
    )
    assert any("from a file" in c for c in contents)


def test_editing_an_opened_file_writes_back_to_the_workspace(notebook_page):
    """The difference between a file manager and an import button."""
    write_workspace_file(notebook_page, "notes.py", "x = 1\n")
    open_files_panel(notebook_page)
    notebook_page.locator(".dm-filelist-item-name", has_text="notes.py").click()
    notebook_page.wait_for_selector(".dm-fileview-editor")

    editor = notebook_page.locator(".dm-fileview-editor .cm-content")
    editor.click()
    notebook_page.keyboard.press("Control+End")
    notebook_page.keyboard.insert_text("\ny = 2\n")

    notebook_page.wait_for_timeout(1500)
    notebook_page.locator("#new-notebook").click()
    add_python_cell(notebook_page, "print(open('notes.py').read())")
    shown = run_first_cell_and_wait(notebook_page)
    assert shown == "x = 1\ny = 2"


@pytest.mark.parametrize(
    "filename,content,edit,expected_markers",
    [
        ("plain.py", "x = 1\n", "\ny = 2\n", 0),
        ("multi.py", "# %%\nx = 1\n\n# %%\ny = 2\n", None, 2),
    ],
    ids=["markerless-file-stays-markerless", "multi-cell-file-keeps-its-markers"],
)
def test_a_files_marker_state_survives_being_opened(notebook_page, filename, content, edit, expected_markers):
    """The two branches of one if/else in parsePyCells(): opening or
    editing a plain script with no "# %%" markers must not turn it into
    something that looks like a notebook export the reader never asked
    for, while the marker is load-bearing once there is more than one cell
    to tell apart — omitting it would merge two cells back into one on the
    next open."""
    write_workspace_file(notebook_page, filename, content)
    open_files_panel(notebook_page)
    notebook_page.locator(".dm-filelist-item-name", has_text=filename).click()
    notebook_page.wait_for_selector(".dm-fileview-editor")

    if expected_markers == 0:
        assert "# %%" not in notebook_page.locator(".dm-fileview-editor .cm-content").inner_text()

    if edit:
        editor = notebook_page.locator(".dm-fileview-editor .cm-content")
        editor.click()
        notebook_page.keyboard.press("Control+End")
        notebook_page.keyboard.insert_text(edit)
    notebook_page.wait_for_timeout(1500)  # settle any debounced write before re-reading

    notebook_page.locator("#new-notebook").click()
    add_python_cell(notebook_page, f"print(open({filename!r}).read())")
    shown = run_first_cell_and_wait(notebook_page)
    assert shown.count("# %%") == expected_markers
    if expected_markers == 0:
        assert shown == "x = 1\ny = 2"


def test_renaming_a_file_follows_the_tab_that_is_open_on_it(notebook_page):
    """A tab left pointing at the old name would recreate it on the next
    key."""
    write_workspace_file(notebook_page, "before.py", "x = 1\n")
    open_files_panel(notebook_page)
    notebook_page.locator(".dm-filelist-item-name", has_text="before.py").click()
    notebook_page.wait_for_selector(".dm-fileview-editor")

    notebook_page.once("dialog", lambda d: d.accept("after.py"))
    notebook_page.locator(".dm-filelist-item-rename").first.click()
    notebook_page.wait_for_selector(".dm-filelist-item-name:has-text('after.py')")

    names = notebook_page.locator(".dm-filelist-item-name").all_inner_texts()
    assert "before.py" not in names


def test_a_file_the_notebook_cannot_open_says_so_and_stays_put(notebook_page):
    write_workspace_file(notebook_page, "readings.csv", "a,b\n1,2\n")
    open_files_panel(notebook_page)

    tabs_before = notebook_page.locator(".dm-tab").count()
    notebook_page.locator(".dm-filelist-item-name", has_text="readings.csv").click()

    assert notebook_page.locator("#dm-status").inner_text().strip()
    assert notebook_page.locator(".dm-tab").count() == tabs_before


def test_a_file_a_cell_writes_lands_in_the_workspace_and_can_be_imported(notebook_page):
    """Python's own working directory used to be a temporary folder nothing
    in the interface showed — a student's open("notes.txt", "w") went
    somewhere they could not see, import from, or keep past a reload."""
    add_python_cell(notebook_page, "open('notes.txt', 'w').write('hello')\nprint('written')")
    assert run_first_cell_and_wait(notebook_page) == "written"

    open_files_panel(notebook_page)
    names = notebook_page.locator(".dm-filelist-item-name").all_inner_texts()
    assert "notes.txt" in names

    add_python_cell(notebook_page, "open('shapes.py', 'w').write('def area(r):\\n    return 3 * r * r\\n')\nprint('written')")
    assert run_first_cell_and_wait(notebook_page, 1) == "written"

    add_python_cell(notebook_page, "import shapes\nprint(shapes.area(2))")
    assert run_first_cell_and_wait(notebook_page, 2) == "12"


def test_the_project_is_on_the_left_and_the_reference_on_the_right(notebook_page):
    notebook_page.click("#dm-workbench-toggle")
    notebook_page.click("#dm-library-toggle")

    workbench = notebook_page.locator("#dm-workbench").bounding_box()
    library = notebook_page.locator("#dm-library").bounding_box()
    assert workbench["x"] < library["x"], "files and variables belong on the left"

    assert notebook_page.locator("#dm-workbench #settings-file-list").count() == 1
    assert notebook_page.locator("#dm-workbench #dm-variables").count() == 1
    assert notebook_page.locator("#dm-library #dm-reference-section").count() == 1


def test_a_site_discovers_matching_css_and_js_files(notebook_page):
    """No fixed three names: a same-base-name .css and .js beside the .html
    open with it, since a site need not be index.html/style.css/script.js.
    Also covers the bare case — opening as a site at all — since a lone
    .html opening with no matching files is just the empty end of the same
    discovery."""
    write_workspace_file(notebook_page, "page.css", "h1 { color: rebeccapurple; }")
    write_workspace_file(notebook_page, "page.js", "document.querySelector('h1').textContent += '!';")
    write_workspace_file(notebook_page, "page.html", "<h1>Hi</h1>")
    open_files_panel(notebook_page)

    notebook_page.locator(".dm-filelist-item-name", has_text="page.html").click()
    notebook_page.wait_for_selector(".dm-siteview")

    panes = notebook_page.locator(".dm-siteview-pane")
    assert panes.count() == 3
    assert "rebeccapurple" in panes.nth(1).locator(".cm-content").inner_text()
    assert "textContent" in panes.nth(2).locator(".cm-content").inner_text()

    frame = notebook_page.locator(".dm-siteview-frame").content_frame
    assert frame.locator("h1").text_content() == "Hi!"
    assert frame.locator("h1").evaluate(
        "el => getComputedStyle(el).color"
    ) == "rgb(102, 51, 153)"


def test_a_site_with_no_css_or_js_still_opens(notebook_page):
    """A lone .html is still a whole site — the CSS and JS panes are just
    empty, not a reason to refuse opening it."""
    write_workspace_file(notebook_page, "lonely.html", "<p>Just me</p>")
    open_files_panel(notebook_page)

    notebook_page.locator(".dm-filelist-item-name", has_text="lonely.html").click()
    notebook_page.wait_for_selector(".dm-siteview")

    panes = notebook_page.locator(".dm-siteview-pane")
    assert panes.nth(1).locator(".cm-content").inner_text().strip() == ""
    assert panes.nth(2).locator(".cm-content").inner_text().strip() == ""
    frame = notebook_page.locator(".dm-siteview-frame").content_frame
    assert frame.locator("p").text_content() == "Just me"


def test_editing_a_sites_html_updates_the_preview_live(notebook_page):
    """The preview follows typing, unlike a Web cell's separate Render
    press — a site is what a reader keeps looking at while they work."""
    write_workspace_file(notebook_page, "index.html", "<p>Before</p>")
    open_files_panel(notebook_page)
    notebook_page.locator(".dm-filelist-item-name", has_text="index.html").click()
    notebook_page.wait_for_selector(".dm-siteview")

    editor = notebook_page.locator(".dm-siteview-pane").nth(0).locator(".cm-content")
    editor.click()
    notebook_page.keyboard.press("Control+A")
    notebook_page.keyboard.insert_text("<p>After</p>")

    frame = notebook_page.locator(".dm-siteview-frame").content_frame
    expect(frame.locator("p")).to_have_text("After")


def test_editing_a_sites_css_writes_back_to_its_own_file(notebook_page):
    """The CSS and JS halves each save to their own file, not into the HTML
    file or into localStorage alone."""
    write_workspace_file(notebook_page, "index.html", "<h1>Hi</h1>")
    open_files_panel(notebook_page)
    notebook_page.locator(".dm-filelist-item-name", has_text="index.html").click()
    notebook_page.wait_for_selector(".dm-siteview")

    css_editor = notebook_page.locator(".dm-siteview-pane").nth(1).locator(".cm-content")
    css_editor.click()
    notebook_page.keyboard.insert_text("h1 { color: gold; }")

    notebook_page.wait_for_timeout(3000)

    notebook_page.locator("#new-notebook").click()
    add_python_cell(notebook_page, "print(open('index.css').read())")
    shown = run_first_cell_and_wait(notebook_page)
    assert "gold" in shown


def test_a_site_survives_a_reload(notebook_page, notebook_url):
    write_workspace_file(notebook_page, "index.html", "<h1>Hi</h1>")
    open_files_panel(notebook_page)
    notebook_page.locator(".dm-filelist-item-name", has_text="index.html").click()
    notebook_page.wait_for_selector(".dm-siteview")
    notebook_page.wait_for_timeout(3000)

    notebook_page.goto(notebook_url)
    notebook_page.wait_for_selector(".dm-siteview")
    frame = notebook_page.locator(".dm-siteview-frame").content_frame
    assert frame.locator("h1").text_content() == "Hi"


def test_the_cell_toolbar_hides_for_a_site_tab(notebook_page):
    """Cells/File, Run all and the rest are about a notebook of Python
    cells, which a site tab does not have."""
    write_workspace_file(notebook_page, "index.html", "<h1>Hi</h1>")
    open_files_panel(notebook_page)
    notebook_page.locator(".dm-filelist-item-name", has_text="index.html").click()
    notebook_page.wait_for_selector(".dm-siteview")

    assert notebook_page.locator("#run-all").is_hidden()
    assert notebook_page.locator("#dm-view-cells").is_hidden()

    notebook_page.locator(".dm-tab-label", has_text="Notebook").first.click()
    assert notebook_page.locator("#run-all").is_visible()


def fresh_page(page, notebook_url):
    """Unlike the `notebook_page` fixture, which seeds Web and SQL on for
    convenience — the default-off behaviour can only be seen from a page
    that fixture never touched."""
    page.goto(notebook_url)
    page.evaluate("localStorage.clear()")
    page.goto(notebook_url)
    page.wait_for_selector(".dm-toolbar")
    return page


def open_cell_type_settings(page):
    _open_panel(page, "#dl-settings-toggle")
    page.wait_for_selector("#dl-settings-cell-types")


def test_web_defaults_off_sql_and_javascript_default_on(page, notebook_url):
    """Web is the one extra a reader turns on when they mean to use it;
    SQL and JavaScript are offered from the first visit."""
    fresh_page(page, notebook_url)
    buttons = page.locator(".dm-insert-btn").all_inner_texts()
    assert "Web" not in buttons
    assert "SQL" in buttons
    assert "JS" in buttons


def test_turning_on_a_cell_type_adds_it_to_the_seam(page, notebook_url):
    fresh_page(page, notebook_url)
    open_cell_type_settings(page)
    page.click('.dl-seg[data-dm="celltype-web"] button[data-value="on"]')
    page.click("#dl-settings-close")

    assert "Web" in page.locator(".dm-insert-btn").all_inner_texts()


def test_turning_a_type_off_does_not_touch_a_cell_already_there(notebook_page):
    """Only what a reader can *add* changes — a cell already in the
    notebook keeps showing and keeps running."""
    cell = _web_cell(notebook_page, html="<p>Still here</p>")
    frame = cell.locator(".dm-html-frame").content_frame
    assert frame.locator("p").text_content() == "Still here"

    open_cell_type_settings(notebook_page)
    notebook_page.click('.dl-seg[data-dm="celltype-web"] button[data-value="off"]')
    notebook_page.click("#dl-settings-close")

    assert notebook_page.locator(".dm-cell-web").count() == 1
    assert "Web" not in notebook_page.locator(".dm-insert-btn").all_inner_texts()
    assert cell.locator(".dm-html-frame").content_frame.locator("p").text_content() == "Still here"


def test_a_cell_type_toggle_survives_a_reload(notebook_page, notebook_url):
    open_cell_type_settings(notebook_page)
    notebook_page.click('.dl-seg[data-dm="celltype-sql"] button[data-value="off"]')
    notebook_page.click("#dl-settings-close")

    notebook_page.goto(notebook_url)
    notebook_page.wait_for_selector(".dm-toolbar")
    assert "SQL" not in notebook_page.locator(".dm-insert-btn").all_inner_texts()


def open_texture_settings(page):
    _open_panel(page, "#dl-settings-toggle")
    page.wait_for_selector('.dl-seg[data-texture="theme"]')


def test_the_theme_group_announces_itself_as_a_radiogroup(notebook_page):
    """Every .dl-seg is a mutually-exclusive single-choice group, not a row
    of independent toggle buttons."""
    open_texture_settings(notebook_page)
    group = notebook_page.locator('.dl-seg[data-texture="theme"]')
    expect(group).to_have_attribute("role", "radiogroup")

    buttons = group.locator("button")
    for i in range(buttons.count()):
        expect(buttons.nth(i)).to_have_attribute("role", "radio")

    # "auto" (system) is the default theme, so it starts out checked.
    expect(group.locator('button[data-value="system"]')).to_have_attribute("aria-checked", "true")
    expect(group.locator('button[data-value="light"]')).to_have_attribute("aria-checked", "false")


@pytest.mark.parametrize(
    "start_value,expected_value",
    [("system", "light"), ("dark", "system")],
    ids=["moves-focus-and-selection-together", "wraps-from-last-option-to-first"],
)
def test_arrow_right_moves_focus_and_selection_together(notebook_page, start_value, expected_value):
    open_texture_settings(notebook_page)
    group = notebook_page.locator('.dl-seg[data-texture="theme"]')
    start = group.locator(f'button[data-value="{start_value}"]')
    start.click()
    start.focus()

    notebook_page.keyboard.press("ArrowRight")

    expected = group.locator(f'button[data-value="{expected_value}"]')
    expect(expected).to_have_attribute("aria-checked", "true")
    expect(expected).to_be_focused()
    expect(start).to_have_attribute("aria-checked", "false")


class TestStatusAnnouncer:
    """`aria-live="polite"` only announces on an actual text change, so two
    runs that both end "Ran." need updateStatus()'s clear-then-set to be
    heard the second time too."""

    def wait_for_status_other_than(self, page, text: str, timeout: int = 5_000):
        """The status line says something, whatever the words: it is the
        announcement a screen reader hears, and what matters is that it is
        made again after a second run."""
        page.wait_for_function(
            "text => document.getElementById('dm-status').textContent.trim() !== text",
            arg=text,
            timeout=timeout,
        )

    def test_running_the_same_cell_twice_announces_both_times(self, notebook_page):
        page = notebook_page
        add_python_cell(page, "print('hi')")
        run_first_cell_and_wait(page)
        self.wait_for_status_other_than(page, "")

        page.evaluate("document.getElementById('dm-status').textContent = 'sentinel'")
        run_first_cell_and_wait(page)
        self.wait_for_status_other_than(page, "sentinel")


def open_site(page, html: str, js: str, name: str = "page") -> None:
    write_workspace_file(page, f"{name}.js", js)
    write_workspace_file(page, f"{name}.html", html)
    open_files_panel(page)
    page.locator(".dm-filelist-item-name", has_text=f"{name}.html").click()
    page.wait_for_selector(".dm-siteview")


def site_console_lines(page):
    return page.locator(".dm-siteview-console-line")


def test_a_sites_script_logs_and_errors_into_its_console(notebook_page):
    open_site(notebook_page, "<h1>Hi</h1>", 'console.log("start", { a: 1 });\nnope();\nconsole.log("never");')
    lines = site_console_lines(notebook_page)
    lines.nth(1).wait_for()
    assert lines.count() == 2
    assert lines.nth(0).inner_text() == 'start {"a":1}'
    assert "ReferenceError: nope is not defined (JavaScript, line 2)" in lines.nth(1).inner_text()
    # The hint names the missing word; its sentence is the app's to reword.
    assert "nope" in notebook_page.locator(".dm-siteview-console-output .dl-error-hint").inner_text()


def test_a_sites_javascript_runs_on_run_or_ctrl_enter_not_on_typing(notebook_page):
    """HTML and CSS stay live; the JavaScript pane waits for an explicit
    trigger — the Run button or Ctrl+Enter, both calling the same run() —
    and the preview keeps the last-run script until then."""
    open_site(notebook_page, "<h1>Hi</h1>", 'console.log("first");')
    site_console_lines(notebook_page).first.wait_for()
    assert site_console_lines(notebook_page).first.inner_text() == "first"

    js_editor = notebook_page.locator(".dm-siteview-pane").nth(2).locator(".cm-content")
    js_editor.click()
    notebook_page.keyboard.press("Control+A")
    js_editor.fill('console.log("typed");')
    notebook_page.wait_for_timeout(400)
    assert site_console_lines(notebook_page).first.inner_text() == "first"

    # A live HTML edit redraws with the *last-run* script, not the typed one.
    html_editor = notebook_page.locator(".dm-siteview-pane").nth(0).locator(".cm-content")
    html_editor.click()
    notebook_page.keyboard.press("Control+A")
    html_editor.fill("<h1>Changed</h1>")
    frame = notebook_page.locator(".dm-siteview-frame").content_frame
    frame.locator("h1", has_text="Changed").wait_for()
    site_console_lines(notebook_page).first.wait_for()
    assert site_console_lines(notebook_page).first.inner_text() == "first"

    notebook_page.locator(".dm-siteview-run").click()
    notebook_page.locator(".dm-siteview-console-line", has_text="typed").wait_for()
    assert site_console_lines(notebook_page).count() == 1

    js_editor.click()
    notebook_page.keyboard.press("Control+A")
    js_editor.fill('console.log("keys");')
    js_editor.press("Control+Enter")
    notebook_page.locator(".dm-siteview-console-line", has_text="keys").wait_for()


def test_go_to_line_selects_the_failing_line(notebook_page):
    open_site(notebook_page, "<p>x</p>", 'var a = 1;\nnope();')
    notebook_page.locator(".dm-siteview-goto").first.wait_for()
    notebook_page.locator(".dm-siteview-goto").first.click()
    assert notebook_page.evaluate("() => window.getSelection().toString()") == "nope();"


def test_jedi_completes_a_modules_attributes(notebook_page):
    """The Notebook's editors take the same Jedi completion as a tutorial's
    cells. Jedi loads in the background once Python has booted, so this
    runs a cell first, then asks until Jedi is there to answer: `sqrt`
    after `math.` can only come from Jedi, since none of the editor's own
    sources looks inside a module."""
    add_python_cell(notebook_page, "import math\nmath.pi")
    notebook_page.locator(".dm-cell .dm-icon-run").first.click()
    notebook_page.wait_for_selector(".dm-cell-output:not(.dm-empty)", timeout=90_000)
    editor = notebook_page.locator(".dm-cell-python .cm-content").first
    editor.click()
    notebook_page.keyboard.press("Control+End")
    notebook_page.keyboard.type("\nmath.sq")
    for _ in range(30):
        notebook_page.keyboard.press("Control+Space")
        notebook_page.wait_for_timeout(1000)
        labels = notebook_page.eval_on_selector_all(
            ".cm-tooltip-autocomplete .cm-completionLabel", "els => els.map(e => e.textContent)")
        if "sqrt" in labels:
            break
        notebook_page.keyboard.press("Escape")
    assert "sqrt" in labels


# The hunt that followed the two-press delete: controls
# that break when the page redraws under them, keyboard paths that do not
# match the mouse, and a touch screen that could not reach a note's header.

SLOW_CELL = "import time\nprint('start')\ntime.sleep(2)\nprint('done')"


def _start_slow_cell(page):
    """Boots Python on a quick run first, so the slow run that follows is
    measured from a running interpreter, not from a cold start."""
    add_python_cell(page, "print('booted')")
    run_first_cell_and_wait(page)
    page.locator(".dm-cell-python .cm-content").first.click()
    page.keyboard.press("Control+a")
    page.keyboard.insert_text(SLOW_CELL)
    idle_label = page.locator(".dm-cell .dm-icon-run .dl-btn-label").first.inner_text()
    page.locator(".dm-cell .dm-icon-run").first.click()
    page.wait_for_function(
        "() => document.querySelector('.dm-cell-runline').classList.contains('dm-cell-runline-active')")
    return idle_label


def _wait_until_ran(page):
    page.wait_for_function(
        "() => { const el = document.querySelector('.dm-cell-runline');"
        " return !el.classList.contains('dm-cell-runline-active')"
        " && !el.classList.contains('dm-cell-runline-notrun')"
        " && !el.classList.contains('dm-cell-runline-queued'); }",
        timeout=30_000)


@pytest.mark.parametrize("redraw", ["add a cell", "switch tabs"])
def test_a_cells_output_survives_a_redraw_while_it_runs(notebook_page, redraw):
    """renderCells() built every cell a fresh, empty output element, so a
    cell still running when the notebook was redrawn wrote the rest of its
    output into an element hidden as empty, and saved only what the old one
    had caught. A tab switch was worse: its output had nowhere to go."""
    idle_label = _start_slow_cell(notebook_page)
    if redraw == "add a cell":
        notebook_page.locator(".dm-insert-btn", has_text="Text").last.click()
        assert notebook_page.locator(".dm-cell .dm-icon-run .dl-btn-label").first.inner_text() != idle_label, \
            "the redrawn Run button still reads Stop while the cell runs"
    else:
        notebook_page.click("#new-notebook")
        notebook_page.wait_for_timeout(2500)
        notebook_page.locator(".dm-tab-label").first.click()
    _wait_until_ran(notebook_page)

    output = notebook_page.locator(".dm-cell-python .dm-cell-output").first
    expect(output).to_be_visible()
    assert output.inner_text().split() == ["start", "done"]
    notebook_page.reload()
    notebook_page.wait_for_selector(".dm-cell")
    assert notebook_page.locator(".dm-cell-output").first.inner_text().split() == ["start", "done"]


def test_new_and_close_leave_the_view_switch_on_the_notebook_shown(notebook_page):
    """openNotebook() and closeNotebook() never repainted the Cells/File
    switch, so New from the File view left File pressed over a notebook of
    cells, and Cells, already that notebook's view, did nothing."""
    add_python_cell(notebook_page, "x = 1")
    switch_view(notebook_page, "file")

    notebook_page.click("#new-notebook")
    assert notebook_page.locator("#dm-view-cells").get_attribute("aria-pressed") == "true"
    assert notebook_page.locator("#dm-view-file").get_attribute("aria-pressed") == "false"

    notebook_page.click("#new-notebook")  # a third, so closing one lands on a cells tab
    notebook_page.locator(".dm-tab-label").first.click()
    assert notebook_page.locator("#dm-view-file").get_attribute("aria-pressed") == "true"
    notebook_page.once("dialog", lambda dialog: dialog.accept())
    notebook_page.locator(".dm-tab-close").first.click()
    assert notebook_page.locator(".dm-fileview").count() == 0
    assert notebook_page.locator("#dm-view-cells").get_attribute("aria-pressed") == "true"


def test_typing_in_the_file_view_then_pressing_new_keeps_the_edit(notebook_page):
    """The File view reads its text back into cells 400 ms after the last
    key. New redrew the page inside that window without reading it first."""
    add_python_cell(notebook_page, "x = 1")
    switch_view(notebook_page, "file")
    notebook_page.locator(".dm-fileview-editor .cm-content").click()
    notebook_page.keyboard.press("Control+End")
    notebook_page.keyboard.insert_text("\ny = 2")
    notebook_page.click("#new-notebook")

    notebook_page.locator(".dm-tab-label").first.click()
    assert "y = 2" in notebook_page.locator(".dm-fileview-editor .cm-content").inner_text()


def test_a_notes_header_can_be_tapped_on_a_touch_screen(browser, notebook_url):
    """A rendered note hides its header until hovered. The (hover: none)
    rule meant to undo that on a phone had the lower specificity and never
    applied, so Delete, Duplicate and Edit were invisible and untappable."""
    context = browser.new_context(viewport={"width": 390, "height": 844},
                                  is_mobile=True, has_touch=True)
    page = context.new_page()
    try:
        page.goto(notebook_url)
        page.evaluate("localStorage.clear()")
        page.goto(notebook_url)
        page.locator("#dm-empty-add-text").tap()
        page.locator(".dm-textarea").fill("A note")
        page.locator("h1").tap()  # away, so the note renders and loses focus

        cell = page.locator(".dm-cell-text")
        expect(cell.locator(".dm-cell-head")).to_have_css("opacity", "1")
        cell.locator(".dm-icon-preview .dl-btn-label").tap()
        assert cell.locator(".dm-textarea").is_visible(), "Edit reopens the note"

        page.locator("h1").tap()
        cell.locator(".dm-icon-delete .dl-btn-icon").tap()
        cell.locator(".dm-icon-delete .dl-btn-label").tap()
        assert page.locator(".dm-cell").count() == 0
    finally:
        context.close()


def test_escape_closes_a_suggestion_list_without_closing_the_panel(notebook_page):
    notebook_page.click("#dm-library-toggle")
    add_python_cell(notebook_page, "pri")
    notebook_page.wait_for_selector(".cm-tooltip-autocomplete")
    notebook_page.keyboard.press("Escape")
    expect(notebook_page.locator(".cm-tooltip-autocomplete")).to_have_count(0)
    assert notebook_page.locator("#dm-library").is_visible()


def test_escape_from_inside_a_panel_returns_focus_to_its_toggle(notebook_page):
    """The close button already did this; Escape dropped focus to <body>."""
    notebook_page.click("#dm-workbench-toggle")
    notebook_page.click("#dm-notes")
    notebook_page.keyboard.press("Escape")
    assert notebook_page.locator("#dm-workbench").is_hidden()
    assert notebook_page.evaluate("document.activeElement.id") == "dm-workbench-toggle"


def test_a_panel_closed_by_its_neighbour_says_so_on_its_toggle(notebook_page):
    notebook_page.click("#dm-library-toggle")
    notebook_page.click("#dl-settings-toggle")
    assert notebook_page.locator("#dm-library").is_hidden()
    assert notebook_page.get_attribute("#dm-library-toggle", "aria-expanded") == "false"


def test_escape_closes_a_cells_run_menu(notebook_page):
    add_python_cell(notebook_page, "x = 1")
    notebook_page.locator(".dm-icon-more .dl-btn-icon").click()
    menu = notebook_page.locator(".dm-cell-run-menu")
    assert menu.is_visible()
    notebook_page.keyboard.press("Escape")
    assert menu.is_hidden()
    assert notebook_page.evaluate("document.activeElement.classList.contains('dm-icon-more')")


def test_a_collapsed_cell_opens_from_the_keyboard_with_space_too(notebook_page):
    add_python_cell(notebook_page, "x = 1")
    notebook_page.locator(".dm-collapse-toggle").click()
    summary = notebook_page.locator(".dm-cell-collapsed-summary")
    assert summary.get_attribute("role") == "button"
    summary.focus()
    notebook_page.keyboard.press(" ")
    assert summary.is_hidden()
    assert notebook_page.evaluate("document.activeElement.classList.contains('dm-collapse-toggle')")


def test_clear_output_clears_the_file_views_output_too(notebook_page):
    add_python_cell(notebook_page, "print('hi')")
    switch_view(notebook_page, "file")
    notebook_page.locator(".dm-fileview-run").click()
    notebook_page.wait_for_function(
        "() => document.querySelector('.dm-fileview-output').innerText.trim() === 'hi'",
        timeout=120_000)
    notebook_page.click("#clear-output")
    assert notebook_page.locator(".dm-fileview-output").is_hidden()


def test_a_dataset_on_a_site_tab_says_why_it_adds_no_cell(notebook_page):
    """A site tab shows files, not cells, so a cell added there was saved
    but never seen, while the status said it had been added."""
    write_workspace_file(notebook_page, "index.html", "<h1>Hi</h1>")
    open_files_panel(notebook_page)
    notebook_page.locator(".dm-filelist-item-name", has_text="index.html").click()
    notebook_page.wait_for_selector(".dm-siteview")

    notebook_page.click("#dm-library-toggle")
    notebook_page.locator(".dm-dataset button").first.click()
    assert notebook_page.locator("#dm-status").inner_text().strip()
    site_cells = notebook_page.evaluate(
        "() => JSON.parse(localStorage.getItem('notebook:notebooks:v1'))"
        ".notebooks.find(nb => nb.view === 'site').cells.length")
    assert site_cells == 0


class TestNameDocsOnRightClick:
    """A name's doc used to open whenever the pointer paused over it, on
    top of the lines above. In the notebook it now opens when asked for."""

    TOOLTIP = ".cm-dewlab-doc-tooltip"

    @pytest.fixture
    def documented(self, notebook_page):
        add_python_cell(notebook_page, 'def helper_fn():\n    """my own real docstring"""\n\nprint("defined")')
        notebook_page.locator(".dm-cell .dm-icon-run").first.click()
        notebook_page.wait_for_selector(".dm-cell-output:not(.dm-empty)", timeout=90_000)
        return notebook_page

    def point(self, page, word="helper_fn"):
        """Where a word sits on screen: CodeMirror does not always give a
        bare name an element of its own, so this finds it in the text."""
        return page.evaluate("""(word) => {
            const root = document.querySelector(".dm-cell-python .cm-content");
            const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
            let rect = null;
            while (walker.nextNode()) {
                const at = walker.currentNode.textContent.indexOf(word);
                if (at === -1) continue;
                walker.currentNode.parentElement.scrollIntoView({ block: "center" });
                const range = document.createRange();
                range.setStart(walker.currentNode, at);
                range.setEnd(walker.currentNode, at + word.length);
                const r = range.getBoundingClientRect();
                rect = { x: r.x + r.width / 2, y: r.y + r.height / 2 };
            }
            return rect;
        }""", word)

    def right_click(self, page, word="helper_fn"):
        spot = self.point(page, word)
        page.mouse.click(spot["x"], spot["y"], button="right")
        return spot

    def test_pausing_on_a_name_opens_nothing(self, documented):
        spot = self.point(documented)
        documented.mouse.move(spot["x"], spot["y"])
        documented.wait_for_timeout(1200)
        assert documented.locator(self.TOOLTIP).count() == 0

    def test_right_clicking_a_name_opens_its_doc_beneath_it(self, documented):
        spot = self.right_click(documented)
        documented.wait_for_selector(self.TOOLTIP)
        assert "my own real docstring" in documented.inner_text(self.TOOLTIP)
        # CodeMirror inserts a tooltip at top: -10000px and moves it into place
        # on its next measure, so where it is only means something once it has
        # left that parking spot.
        documented.wait_for_function(
            "(selector) => document.querySelector(selector).getBoundingClientRect().top > -1000",
            arg=self.TOOLTIP,
        )
        assert (documented.locator(self.TOOLTIP).bounding_box()["y"]
                > spot["y"]), "below the name, not over the code above it"

    def test_escape_and_typing_close_it(self, documented):
        self.right_click(documented)
        documented.wait_for_selector(self.TOOLTIP)
        documented.keyboard.press("Escape")
        documented.wait_for_selector(self.TOOLTIP, state="detached")

        self.right_click(documented)
        documented.wait_for_selector(self.TOOLTIP)
        documented.keyboard.insert_text("x")
        documented.wait_for_selector(self.TOOLTIP, state="detached")

    def test_a_long_doc_scrolls_inside_a_capped_box(self, notebook_page):
        # The name is right-clicked where it is called, on the last line: in a
        # cell this tall the `def` itself is scrolled out of the lines
        # CodeMirror keeps in the page.
        lines = "\n".join(f"    line {n} of a very long docstring" for n in range(80))
        add_python_cell(notebook_page, f'def long_fn():\n    """\n{lines}\n    """\n\nprint(long_fn)')
        notebook_page.locator(".dm-cell .dm-icon-run").first.click()
        notebook_page.wait_for_selector(".dm-cell-output:not(.dm-empty)", timeout=90_000)
        self.right_click(notebook_page, "long_fn")
        notebook_page.wait_for_selector(self.TOOLTIP)
        box = notebook_page.locator(self.TOOLTIP)
        assert box.evaluate("el => el.scrollHeight > el.clientHeight")
        cap = notebook_page.evaluate(
            "() => Math.min(14 * parseFloat(getComputedStyle(document.documentElement).fontSize),"
            " innerHeight * 0.4)")
        assert box.bounding_box()["height"] <= cap + 1

    def test_a_name_with_no_help_says_so_instead_of_doing_nothing(self, notebook_page):
        # Run something first: the answer comes from the Python engine, which
        # only starts with the first run.
        add_python_cell(notebook_page, 'print("ready")\n# unknown_word')
        notebook_page.locator(".dm-cell .dm-icon-run").first.click()
        notebook_page.wait_for_selector(".dm-cell-output:not(.dm-empty)", timeout=90_000)
        self.right_click(notebook_page, "unknown_word")
        notebook_page.wait_for_selector(self.TOOLTIP)
        assert notebook_page.inner_text(self.TOOLTIP).strip()

    def test_over_a_selection_the_browsers_own_menu_is_left_alone(self, documented):
        spot = self.point(documented)
        documented.mouse.dblclick(spot["x"], spot["y"])  # selects the word
        documented.mouse.click(spot["x"], spot["y"], button="right")
        documented.wait_for_timeout(500)
        assert documented.locator(self.TOOLTIP).count() == 0
