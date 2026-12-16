# dewlab documentation

Start with the task you want to do. You do not need to read these documents in
order.

## Learning

- [Studying here](https://deweydex.github.io/dewlab/studying.html): choosing a
  course and learning with the tutorials.
- [Using dewlab](FOR_STUDENTS.md): running code, finding your way and keeping
  your work.
- [Reading helpers](https://deweydex.github.io/dewlab/reading-helpers.html):
  accessibility, translation and listening to a page.
- [Notebook and Workspace](NOTEBOOK_AND_WORKSPACE.md): working on your own code and projects.
- [Frequently asked questions](FAQ.md) and [reporting a problem](REPORTING_A_PROBLEM.md).

## Teaching

- [Licence and classroom use](../LICENSE.md): free to use and adapt with a class;
  please get in touch when you do.
- [About dewlab](https://deweydex.github.io/dewlab/about.html): the project,
  its contributors and suggested assessments available on request.
- [Curriculum map](../planning/CURRICULUM_MAP.md): how tutorials relate to QQI
  learning outcomes.
- [Features for teachers](https://deweydex.github.io/dewlab/features.html#for-teachers):
  course organisation, downloads and classroom demonstrations.
- [Marking copies of student work](MARKING_COPIES.md): preparing submitted
  notebooks for marking or moderation.
- [dewmark](https://github.com/deweydex/dewmark): a separate project for
  browser-based exams.

## Writing and editing tutorials

Start here if you want to contribute teaching material rather than change the
software.

- [Edit a page in your browser](EDITING_A_PAGE.md): small changes to an existing
  tutorial.
- [Write your first tutorial](YOUR_FIRST_TUTORIAL.md): from a template to a
  pull request.
- [Check and submit your work](CHECK_YOUR_WORK.md): checking tutorials and
  troubleshooting submissions.
- [Pedagogical style guide](../planning/PEDAGOGICAL_STYLE_GUIDE.md): questions
  for educators and examples of possible approaches.
- [How dewlab thinks](HOW_DEWLAB_THINKS.md): the distinction between educational choices and
  requirements the software enforces.

### Authoring reference

Use these when looking up a particular feature.

- [Writing tutorials](WRITING_TUTORIALS.md): Markdown, page types, cells, hints,
  solutions and other interactive features.
- [Example templates](templates/README.md): working examples of different
  page shapes.
- [Courses, datasets and site pages](COURSES_AND_DATA.md): editing the material
  around tutorials.
- [Pictures](PICTURES.md): drawing and adding illustrations.

## Developing and maintaining dewlab

- [Contributing code](../CONTRIBUTING.md): setup, commands, testing and
  submitting changes.
- [Architecture](../ARCHITECTURE.md): how the build and browser software work.
- [Topic map](../map/README.md), [topic editor](../topic_editor/README.md) and
  [topic tree game](../topic_tree_game/README.md): tools for the topic structure.
- [Planning](../planning/TODO.md): current plans and outstanding questions.

## How to Write One

When a feature changes, update the document that owns its explanation in the
same pull request. Link to it from other documents rather than repeating
the explanation.

Write for the person who needs the information: a short sequence of steps
for a task, a working example and field descriptions for a reference, or prose
for the reasoning behind a decision. Tables are useful when they make
comparisons easier to scan.

Use descriptive links and preserve existing heading anchors when reorganising
a guide. Check links after editing with `python3 dev/check_doc_links.py` from
the repository root.
