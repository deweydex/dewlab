"""A cell's imports load before it runs (loadImportedPackages() in
assets/pyodide-setup.js), so a library Pyodide ships but no page loads at
start arrives when a cell imports it. mpmath stands in for scipy, sympy and
the rest: dev/fetch_pyodide.py keeps it in the copy these tests serve, and
leaves scipy out, which stands in for a library that cannot be fetched.

A tutorial page is driven both ways, with Python in a Worker and on the main
thread as a downloaded page runs it. The Notebook is driven on the main
thread, the one path of its own: its Worker is the tutorial page's."""

from __future__ import annotations

import pytest

from test_compare import _open, _serve
from test_dewmini_workbench import add_python_cell, dewmini_url  # noqa: F401 - dewmini_url is a fixture

PAGE = "tutorials/comparing.html"


@pytest.fixture(params=["worker", "main-thread"])
def tab(request, browser, base_url, site_dir):
    route = _serve(site_dir, standalone=request.param == "main-thread")
    context, tab = _open(browser, f"{base_url}/{PAGE}", route)
    tab.evaluate("localStorage.clear()")
    try:
        yield tab
    finally:
        context.close()


def run_code(tab, code: str) -> str:
    """Puts `code` in the page's first cell, runs it to the end, start-up
    included, and gives back what the cell shows."""
    cell_id = tab.evaluate("globalThis.dewlab.cells[0].id")
    tab.evaluate(
        "([id, code]) => globalThis.dewlab.cells.find((c) => c.id === id).editor.setValue(code)",
        [cell_id, code],
    )
    tab.evaluate("(id) => globalThis.dewlab.runCell(id)", cell_id)
    return tab.inner_text(f".dl-cell[data-cell-id='{cell_id}'] .dl-output")


class TestATutorialPage:
    def test_a_library_a_cell_imports_is_loaded_before_it_runs(self, tab):
        shown = run_code(tab, 'import mpmath\nprint("a third is", mpmath.mpf(1) / 3)')
        assert "a third is 0.333333333333333" in shown
        assert "ModuleNotFoundError" not in shown
        assert not tab.problems

    def test_a_library_that_cannot_be_fetched_leaves_pythons_error_and_a_way_on(self, tab):
        shown = run_code(tab, "import scipy")
        assert "No module named 'scipy'" in shown
        assert "could not be downloaded" in shown
        # The failed download stopped nothing: the next run is an ordinary one.
        assert "4" in run_code(tab, "print(2 + 2)")


def test_the_notebook_loads_a_cells_imports_on_the_main_thread(browser, dewmini_url):  # noqa: F811
    context = browser.new_context()
    # Without a Worker, the engine runs Python on the page's own thread, as
    # it does on a page opened from disk.
    context.add_init_script("delete globalThis.Worker;")
    page = context.new_page()
    try:
        page.goto(dewmini_url)
        page.evaluate("localStorage.clear()")
        page.goto(dewmini_url)
        page.wait_for_selector(".dm-toolbar")
        add_python_cell(page, 'import mpmath\nprint("a third is", mpmath.mpf(1) / 3)')
        page.keyboard.press("Shift+Enter")
        page.wait_for_function(
            "/a third is|Error/.test(document.querySelector('.dm-cell-output')?.innerText || '')",
            timeout=240_000,
        )
        assert "a third is 0.333333333333333" in page.inner_text(".dm-cell-output")
    finally:
        context.close()
