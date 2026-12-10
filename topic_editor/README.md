# The Topic Editor

A page for drawing the topic graph: which topic needs which, what helps, and
what goes together. Open `index.html` in a browser, or go to `/topic_editor/` on
the site, where no page links to it. The **Help** button opens the guide,
`help.html`.

## Change the Graph

1. Draw in the editor. Your work stays in the browser.
2. Press **Export**, which saves `topic-graph-edits.json`.
3. Run `python3 dev/apply_topic_edits.py topic-graph-edits.json`. The script
   writes your changes into `topics.yaml`, `strands.yaml` and
   `topic-positions.json`, in `planning/curriculum/`.
4. Run `python3 dev/generated.py --fix`, which puts the new graph back into the
   editor and the pair game.

After step 3, `topics.yaml` says `authored: true`, and the graph is read from
the YAML. The judgements in `planning/curriculum/review/` stop counting.

## The Kinds of Link

| In the editor | In `topics.yaml` | Direction |
|---|---|---|
| requires | `needs`, on the topic that needs the other | One way, and decides the order |
| helps | `helps`, on the topic that helps | One way |
| applied in | `applied_in`, on the tool | One way |
| interdependent | `interdependent`, on both | None |
| involves | `involves`, on both | None |

A `requires` link that would make a loop becomes `helps`.

## Layout

Topics push each other apart, links pull them together, and a one-way link puts
its far end lower. A topic you drag stays where you put it. *Build out from
here* puts one topic at the centre with the unlinked ones in rings around it,
and a tap brings one in.
