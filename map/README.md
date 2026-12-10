# The Topic Map

`map.html` draws every topic as a town on a map, and lists them all underneath
for a reader who cannot use the picture. This folder holds its data.

| File | What it holds | Who writes it |
|---|---|---|
| `graph.json` | The continents, countries, districts, topics and landmarks, and what each topic needs | A person |
| `layout.json` | Where everything stands | `python3 dev/map_layout.py`, and nobody by hand |

Page titles, section headings and courses come from the tutorials.

## Change the Map

1. Edit `graph.json`.
2. Run `python3 dev/map_layout.py`, which takes about ten seconds.
3. Run `python3 build.py`. It stops if `graph.json` names a tutorial, a topic or
   a place that is not there.
4. Commit both files, and say in the pull request that the map moved. A new
   layout can move every town.

A tutorial that is not on the map needs adding as a step of the topic it
teaches, or as a landmark. The build says how many are missing.

## The Levels

| Level | In `graph.json` | What it is |
|---|---|---|
| Continent | `continents` | A group of countries. Each country is on one. The one of kind `start` holds the tower |
| Country | `regions` | A subject, such as Number or Databases |
| District | `districts` | Three to ten related topics, such as Fractions |
| Town | `topics` | One thing a learner can say "I can do this" about |
| Street | a topic's `steps` | A page, or a section of one, in reading order |
| Landmark | `landmarks` | A page that is not an idea, such as a project |

A topic:

```json
{
  "id": "adding-fractions",
  "name": "Adding and subtracting fractions",
  "district": "fractions",
  "plain": "Putting fractions together and taking one from another.",
  "needs": ["equivalent-fractions"],
  "steps": [
    {"tutorial": "adding-slices", "section": null, "role": "teaches"},
    {"tutorial": "the-hidden-bracket", "section": null, "role": "closer-look"}
  ],
  "outcomes": ["MIT-2.1"],
  "replaces": [],
  "size": "Two short pages for a beginner."
}
```

| Field | What to write |
|---|---|
| `id` | Short, with hyphens, and specific: `python-lists`, never `lists`. No outcome code |
| `name` | What a learner would call it, in one to six common words |
| `plain` | One or two short sentences. Names and descriptions follow the [style guide](../planning/PEDAGOGICAL_STYLE_GUIDE.md#plain-language) |
| `needs` | The topics a learner cannot sensibly start without |
| `steps` | `tutorial` is a page's id. `section` is the anchor of one heading, or `null` for the whole page. A page may be named more than once |
| `outcomes` | The codes from `planning/curriculum/outcomes.yaml` that it serves, if any |
| `replaces` | Codes it succeeds in `planning/curriculum/topics.yaml`, if any |
| `size` | Why it is one topic |

| A step's `role` | When |
|---|---|
| `teaches` | The page or section teaches this topic |
| `closer-look` | It takes up one misunderstanding about the topic |
| `context` | It is background reading |
| `applies` | It uses the topic without teaching it. Use sparingly |

| A landmark's `kind` | What it is |
|---|---|
| `project` | Something to make |
| `orientation` | How a course or the site works |
| `review` | Looking back over earlier work |
| `context` | Background reading that fits no topic |

A landmark's `at` lists the topics it draws on.

## Choosing Topics

**A topic is one to three sittings of work for the learner arriving at it.** Near
the start a topic holds little, because small steps are where a beginner gets
stuck. Further in, a topic can hold much more.

| Do this | When |
|---|---|
| Split a topic | Something later needs only part of it, or it covers more than about four pages that teach different things |
| Merge two topics | Nothing needs one without the other |
| Make it a step | Nothing outside the topic needs it by itself |
| Leave it off | It is a history, a survey of tools or a personal quality. List the outcome in `outcomes_culled`, with a reason |

**Use as few needs as are true.** Being taught earlier, or being related, is not
a need. List direct needs only: if C needs B and B needs A, C does not list A.

## Scripts

Run these from the top of the repository.

| Command | What it does |
|---|---|
| `python3 planning/topic-map/inventory.py` | Lists every page, for `validate.py` to read |
| `python3 planning/topic-map/validate.py graph map/graph.json` | Checks that every page is placed, that needs make no loop, and that topics are even in size |
| `python3 planning/topic-map/continents.py map/graph.json` | Suggests which countries belong on one continent, from the needs between them |
