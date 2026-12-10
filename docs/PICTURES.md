# Pictures

How to add a drawn picture to a tutorial, or change one. Every picture is written
by a Python script in `dev/graphics/`, so anyone can fix it.

## Choose the Kind

Use the first one that fits.

| Kind | Use it when | Examples |
|---|---|---|
| A live chart | The picture comes from numbers the reader can change | *Counting darts*, *Parabolas* |
| A live preview | A page's own HTML and CSS are the demonstration | *Hover and focus*, *Media queries* |
| Interactive markup | The subject changes as something moves. Put the script in `assets/tutorial-runtime.js`, and start the control `hidden` | The grid map |
| Still markup | The picture is made of the thing it teaches, with labels | The box model, the traceback |
| A drawing | The structure is fixed: an ER diagram, a tree, a state diagram | `plushies-erd.svg` |

A picture is worth drawing when it shows a structure that sentences cannot, or a
standard notation the reader will meet again (crow's feet, UML, flowcharts). If
the caption has to explain the picture, leave it out.

## Draw or Change One

1. Install the drawing library once:
   `python3 -m pip install -r dev/graphics/requirements.txt`.
2. Find the script for the course in `dev/graphics/`, and add or edit the
   function that returns the picture.
3. See what would change: `python3 dev/graphics/<script>.py`.
4. Write it into the tutorial's folder: `python3 dev/graphics/<script>.py --write`.
5. Refer to it by its plain name, and say what it shows:
   `![Two tables joined by product_id](product-sale-erd.svg)`.

A frozen release shows whatever the file holds now. To **fix** a picture, write
it again under the same name. To **change what it says**, give it a new name.

## Colours

Use these tokens, and the picture follows all four themes by itself.

| For | Use |
|---|---|
| Ink | `currentColor`, set as `fill` on the root of the SVG |
| A white mask | `var(--dl-bg)` |
| Grey text | `var(--dl-muted)` |
| Grey lines | `var(--dl-rule)` |
| A tinted area | `var(--dl-highlight-bg)`, or `-green`, `-blue`, `-pink` |
| A coloured line or label | `var(--dl-type-python)`, or `-sql`, `-html`, `-css`, `-js` |

- Return the picture through `finished()` in `dev/graphics/palette.py`. It adds
  the patterns for a reader who cannot tell the tints apart.
- Give each part a name as well as a colour.
- Run `dev/normalise_svg.py` on a picture from draw.io, which changes its colours
  to these tokens.

## Two Problems to Expect

| Problem | Fix |
|---|---|
| A container query flips at the wrong width | It measures inside the padding and border. Put the frame on a child element |
| A preview's readout differs from the width a page names | Add `body { margin: 0 }` to the page's CSS cell |
