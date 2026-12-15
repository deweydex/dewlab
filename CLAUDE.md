# dewlab

Markdown in, a static site out. This file is what you need before touching
anything. [`README.md`](README.md) describes the project, and
[`docs/README.md`](docs/README.md) lists every guide.

## Running Things

```bash
pip install -r requirements-dev.txt     # first time only
python3 build.py --clean                # writes site/ from scratch
python3 build.py --serve                # builds, and shows the site at localhost:8000
python3 new.py <id> "A title"           # starts a tutorial and its practice page
python3 check.py tutorials/<id>         # checks one tutorial and runs its solutions
python3 -m pytest tests --ignore=tests/e2e -n auto   # unit tests
python3 -m pytest tests/e2e             # browser tests; CONTRIBUTING.md says what they need
```

## Technical Requirements and Editorial Guidance

- **Never rename a cell's id or a tutorial's id (its folder name).** A
  student's saved work is stored under both, and renaming either loses it. A
  cell in a world variant ends in its world (`your-turn-1--planets`), which is
  part of its id.
- **Never edit `site/`.** Every build rewrites it.
- **Rebuild `assets/vendor/` after changing `vendor-src/`,
  `assets/tutorial-runtime.js` or a file the runtime imports**: run
  `npm ci && npm run build` in `vendor-src/` and commit the result. The unit
  tests do not notice, and CI fails.
- Consult the [pedagogical guide](planning/PEDAGOGICAL_STYLE_GUIDE.md) when
  writing or editing learner-facing material. Its suggestions are not rules:
  use educational judgement, preserve what works and do not impose a template,
  quota or mechanical rewrite.
- **Change the document with the code.** A change is finished when the document
  and the comments that describe it are right.

## Where the Rest Lives

| Doing | Read |
|---|---|
| Writing or editing a tutorial | [`docs/YOUR_FIRST_TUTORIAL.md`](docs/YOUR_FIRST_TUTORIAL.md) if new to this, then [`docs/WRITING_TUTORIALS.md`](docs/WRITING_TUTORIALS.md) and the style guide |
| Adding a course or a dataset | [`docs/COURSES_AND_DATA.md`](docs/COURSES_AND_DATA.md) |
| Adding a picture | [`docs/PICTURES.md`](docs/PICTURES.md) |
| Writing a glossary file | `.claude/skills/tutorial-glossary/SKILL.md` |
| Reviewing a tutorial's cell code | `.claude/skills/cell-code-review/SKILL.md` |
| Working an issue from the report links | `.claude/skills/triage-report/SKILL.md` |
| Changing the build or the runtime | [`CONTRIBUTING.md`](CONTRIBUTING.md), then [`ARCHITECTURE.md`](ARCHITECTURE.md). `build.py` is the command, and the code is in `builder/` |
| Changing the topic map | [`map/README.md`](map/README.md) |
| Looking for a video to link to | `planning/video-library/README.md` |
| Finding out why something works as it does | The comment beside the code, then `git blame` for its pull request |
| Finding out which rules are enforced | [`docs/HOW_DEWLAB_THINKS.md`](docs/HOW_DEWLAB_THINKS.md#what-the-machine-holds-you-to) |
| Seeing what is planned | [`planning/TODO.md`](planning/TODO.md) |
