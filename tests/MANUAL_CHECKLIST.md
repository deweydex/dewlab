# Manual Checklist

Checks for a person, where the automated tests cannot reach. Run the sections
that apply to what you changed, and all of them before a release.

## Set Up

```sh
pip install -r requirements-dev.txt
python3 build.py --clean
python3 -m http.server -d site 8000
```

Open `http://localhost:8000/tutorials/first-steps.html`. Use the live site for
the checks that need a real network or a real device.

## Machines and Networks

- [ ] **A school machine on the school network** runs a cell. If the network
      blocks Pyodide's address, fetch a copy with `dev/fetch_pyodide.py` for the
      site to serve itself.
- [ ] Time the first load at school and at home: how long before the **Run**
      buttons work?
- [ ] The second load is much faster.
- [ ] In Safari and in Firefox, a page loads, a cell runs, and **Stop** stops
      `while True: pass`.
- [ ] On the live site, a page that loads a dataset shows its table.

## Eyes and Hands

- [ ] Every theme and typeface in Settings is readable at the smallest and the
      largest text size, including code and tables.
- [ ] A chart fits the page and is not clipped or blurred.
- [ ] With the keyboard only, you can reach a cell, run it, leave it (Escape,
      then Tab), and open and close each panel.

## A Phone

At 375px wide, on a tutorial and on a practice page:

- [ ] Nothing scrolls sideways.
- [ ] The launcher at the foot of the screen opens every panel, and each one
      closes.
- [ ] You can read and edit a cell's code without pinching.

## A Screen Reader

- [ ] A tutorial reads in a sensible order from the top.
- [ ] Opening the Reference panel is announced.
- [ ] Running a cell announces that there is output.

## The Notebook With No Network

```sh
python3 dev/fetch_pyodide.py --out assets/vendor/pyodide \
    --packages numpy pandas matplotlib sqlite3 Pillow jedi pyodide-http \
    scipy sympy
python3 build.py --clean
python3 -m http.server -d site/download/notebook 8200
```

Turn the network off and open `http://127.0.0.1:8200/`. With the network on, a
Notebook with no copy of Pyodide fetches it from the web, and looks as if it
works.

- [ ] The page loads with no failed requests.
- [ ] A Python cell with `print(6 * 7)` shows `42`.
- [ ] A Python cell with `import sympy` and `print(sympy.factor("x**2 - 1"))`
      shows `(x - 1)*(x + 1)`: sympy is not loaded at start, so it came from
      the folder.
- [ ] **Stop** stops `while True: pass`.
- [ ] `print("Hi " + input("Name? "))` shows a box. Typing `Ada` and pressing
      Enter shows `Name? Ada` and `Hi Ada`.
- [ ] A text cell with `Solve $x^2 = 4$.` shows the formula as maths.

Last checked 2026-08-30, all but the maths.

## A Dataset From the Web

In the Notebook, open the **Library**, find a dataset marked *from the web*
under **Data**, and run the cell it adds.

- [ ] The table appears, or the cell says that the other site does not allow the
      request and suggests **Files**.

A dataset that always fails should come off the list in
`compose/data-catalogue.json`. Never checked.
