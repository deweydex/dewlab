"""Widgets in the Notebook: a text box's value reaches Python in
the Worker, for its own cell and another, and a slider runs its own cell
and survives a redraw. The
same page-side code as a tutorial page (assets/cell-widgets.js), driven
here through the Notebook's own engine."""

from __future__ import annotations

import base64
import re
from pathlib import Path

from test_notebook import add_python_cell, notebook_page, notebook_url  # noqa: F401

OUTPUT = ".dm-cell-output"
STRIP = ".dm-cell .dl-slider-strip"


def run_first_cell(page) -> None:
    page.locator(".dm-cell .dm-icon-run").first.click()


def wait_for_output(page, text: str) -> None:
    page.wait_for_function(
        f"[...document.querySelectorAll({OUTPUT!r})].some(o => o.textContent.includes({text!r}))",
        timeout=120_000,
    )


def test_what_a_reader_types_reaches_the_next_run(notebook_page):  # noqa: F811 (a pytest fixture, imported)
    add_python_cell(notebook_page, 'name = text_input("Name", value="Ada", id="name")\nprint("hello", name.value)')
    run_first_cell(notebook_page)
    wait_for_output(notebook_page, "hello Ada")

    notebook_page.locator(f"{OUTPUT} input[type=text]").fill("Grace")
    run_first_cell(notebook_page)
    wait_for_output(notebook_page, "hello Grace")


def test_another_cell_reads_what_a_reader_typed(notebook_page):  # noqa: F811
    """Each change is posted to the Worker as it is typed
    (wireWorkerWidget() in assets/pyodide-engine.js), as on a tutorial
    page, so a second cell reads the box without the first running again."""
    add_python_cell(notebook_page, 'name = text_input("Name", value="Ada", id="name")')
    add_python_cell(notebook_page, 'print("hello", name.value)')
    run_first_cell(notebook_page)
    notebook_page.wait_for_selector(f"{OUTPUT} input[type=text]", timeout=120_000)

    notebook_page.locator(f"{OUTPUT} input[type=text]").fill("Grace")
    notebook_page.locator(".dm-cell .dm-icon-run").nth(1).click()
    wait_for_output(notebook_page, "hello Grace")


def test_a_button_and_a_picture_chooser_say_what_to_do_instead(notebook_page):  # noqa: F811
    """Neither can run where Python is in a Worker (_require_dom_sink() in
    assets/dewlab_tools.py). The error is the only place a student finds
    out, so it has to be true of the Notebook and name something to try."""
    for number, code in enumerate(['button("Go")', "image_input()"]):
        name = code.split("(")[0]
        add_python_cell(notebook_page, code)
        notebook_page.locator(".dm-cell .dm-icon-run").nth(number).click()
        wait_for_output(notebook_page, f"{name}() can't be used here")
        text = notebook_page.locator(OUTPUT).nth(number).inner_text()
        assert "open Settings and download this page as an .html file" in text
        assert "tutorial" not in text
    # The control the message sends them to is there.
    assert notebook_page.locator("#dl-settings #download-html").count() == 1


# A red square, 4 pixels across.
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAQAAAAECAIAAAAmkwkpAAAAEElEQVR4nGP4z8AARwzEcQCukw/x0F8jngAAAABJRU5ErkJggg=="
)


def test_a_button_and_a_picture_chooser_work_in_the_html_copy(notebook_page, site_dir, base_url):  # noqa: F811
    """What the error above promises, in the file the Notebook saves. Each
    widget is its cell's last line, so its value is shown as well, and the
    copy runs every cell in turn: one that fails stops the rest."""
    add_python_cell(notebook_page, 'def greet():\n    print("clicked " + "it")\n\nbutton("Go", on_click=greet)')
    add_python_cell(notebook_page, "picture = image_input()\npicture")
    add_python_cell(
        notebook_page,
        "def look():\n    print('size', getattr(picture.value, 'size', None) or len(picture.value))\n\n"
        'button("Look", on_click=look)',
    )
    with notebook_page.expect_download() as info:
        notebook_page.evaluate("document.getElementById('download-html').click()")
    copy = re.sub(r"https://cdn\.jsdelivr\.net/pyodide/[^/\"]+/full/", "/pyodide/", Path(info.value.path()).read_text())
    (site_dir / "notebook-copy.html").write_text(copy)

    tab = notebook_page.context.new_page()
    tab.goto(f"{base_url}/notebook-copy.html")
    tab.get_by_role("button", name="Look").wait_for(timeout=120_000)
    tab.get_by_role("button", name="Go").click()
    tab.get_by_text("clicked it").wait_for()
    tab.locator("input[type=file]").set_input_files({"name": "red.png", "mimeType": "image/png", "buffer": PNG})
    # The file is read after the choice, so look until it has arrived.
    for _ in range(20):
        tab.get_by_role("button", name="Look").click()
        if tab.get_by_text(re.compile(r"size \(4, 4\)|size \d+")).count():
            break
        tab.wait_for_timeout(250)
    assert tab.get_by_text(re.compile(r"size \(4, 4\)|size \d+")).count()


def test_a_slider_runs_its_cell_and_survives_a_redraw(notebook_page):  # noqa: F811
    add_python_cell(notebook_page, 'amp = slider("Amp", 1, 5, value=2, id="amp")\nprint("amp is", amp.value)')
    run_first_cell(notebook_page)
    wait_for_output(notebook_page, "amp is 2")
    assert notebook_page.locator(f"{STRIP} input[type=range]").count() == 1
    assert notebook_page.locator(f"{OUTPUT} .dl-slider").count() == 0

    notebook_page.locator(f"{STRIP} input[type=range]").focus()
    notebook_page.keyboard.press("ArrowRight")
    wait_for_output(notebook_page, "amp is 3")

    # Switching tabs redraws the cell; its slider comes back where it was.
    notebook_page.click("#new-notebook")
    notebook_page.locator(".dm-tab").first.click()
    notebook_page.wait_for_selector(f"{STRIP} input[type=range]")
    assert notebook_page.locator(f"{STRIP} input[type=range]").input_value() == "3"

    notebook_page.locator(f"{STRIP} input[type=range]").focus()
    notebook_page.keyboard.press("ArrowRight")
    wait_for_output(notebook_page, "amp is 4")
    assert notebook_page.locator(f"{STRIP} input[type=range]").count() == 1
