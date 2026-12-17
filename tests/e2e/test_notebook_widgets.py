"""Widgets in the Notebook: a text box's value reaches Python in
the Worker, for its own cell and another, and a slider runs its own cell
and survives a redraw. The
same page-side code as a tutorial page (assets/cell-widgets.js), driven
here through the Notebook's own engine."""

from __future__ import annotations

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
