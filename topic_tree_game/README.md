# Topic Pairs

A page for a phone that shows two topics and asks which one a student needs
first. Open `index.html` in a browser, or go to
<https://deweydex.github.io/dewlab/topic_tree_game/>. No page links to it. The
**help** button opens the guide, `help.html`.

## Judge Some Pairs

1. Judge pairs. Your answers stay on the device.
2. After a dozen or so, tap **save**. GitHub opens with a file already written.
3. Sign in and tap **Commit changes**. The file goes into
   `planning/curriculum/review/pairs/`.
4. Run `python3 dev/pair_results.py`, which writes
   `planning/curriculum/review/pair-results.md`.
5. Read the report and decide what goes into `topics.yaml`. The report changes
   nothing by itself.

A web address holds about a dozen answers. When you have more than two
addresses' worth, the page offers **Save a file** first; upload that file to the
same folder. Without a GitHub account, use **Copy everything** and send the text
to somebody who has one.

## The Order of the Pairs

There are about ten thousand pairs, in three groups:

1. The links the graph already has.
2. Pairs inside one section of a module descriptor, where a missing link is most
   likely.
3. Everything else, shuffled.

The counter shows how many are left in the first two, which are the ones worth
finishing.

## The Other Buttons

| Button | What it does |
|---|---|
| **Both ways** | Says each topic needs the other. The report lists the pair as something to split or teach together |
| **Refine** | Opens a sheet for a better name, the groups a topic belongs to, and a flag for one to think about |

The groups start from `planning/curriculum/topic-groups.yaml`, and you can add
one.
