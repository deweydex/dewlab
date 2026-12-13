# Page Templates

Examples you can adapt or learn from. Together they make a small series,
*Running totals*, which is never published. These are possible approaches,
not models that every tutorial or course needs to follow.

| Shape | Copy | What to look for in it |
|---|---|---|
| Tutorial | [running-totals.md](running-totals.md) | An experiment with predictions, a code explanation and optional contexts |
| Practice page | [running-totals-practice.md](running-totals-practice.md) | Different kinds of problems, worked answers and opportunities to revisit earlier ideas |
| Closer look | [where-the-total-starts.md](where-the-total-starts.md) | Two ideas, and an experiment only one of them fits |
| Mixed set | [mixed-running-totals.md](mixed-running-totals.md) | Problems that do not say which page they come from |
| Making task | [a-total-you-can-see.md](a-total-you-can-see.md) | A first step anyone can take, then the reader's own work |
| Project brief | [a-scale-model-of-the-solar-system.md](a-scale-model-of-the-solar-system.md) | A group version, an individual version, and questions for looking back |

- For a tutorial and its practice page, run
  `python3 new.py my-tutorial "A title for it"`. Add `--no-practice` for the
  tutorial alone.
- For any other shape, copy the file to `tutorials/<id>/<id>.md`, and change its
  title and version.
- Change the content, and delete the notes in `<!-- -->`.

Possible uses of each shape are in the style guide's
[Page Shapes](../../planning/PEDAGOGICAL_STYLE_GUIDE.md#page-shapes). How to write
each block is in [`WRITING_TUTORIALS.md`](../WRITING_TUTORIALS.md#blocks).
