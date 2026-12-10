# Video Library

Videos that could sit beside a dewlab page, for whoever is writing one. Titles
and view counts are as they stood on 26 September 2026.

| File | Rows | What it holds |
|---|---|---|
| `picks.csv` | 895 | Videos chosen by hand. Start here |
| `channels.csv` | 119 | Every channel considered, ranked, with a reason |
| `all-videos.csv` | 8,625 | Every long video on the 58 channels reviewed, for searching by title |

Open any of them in a spreadsheet, and filter by column.

**The picks were made from titles, and nobody has watched them. Watch a video
before you link it.**

## The Columns of `picks.csv`

| Column | What it says |
|---|---|
| `priority` | **A** (244): link it from a tutorial. **B** (382): link it from a practice page or project. **C** (269): for authors |
| `use` | `companion` explains what a tutorial teaches. `build seed` is something a reader could build. `background` has no tutorial yet |
| `dewlab_tutorials` | The tutorials it fits, separated by `;`. `project-ideas` marks a project |
| `topics` | One or more of a fixed list of 38 |
| `note` | Why it is here, written for authors |
| `nebula_url` | The same video on Nebula, for 90 of them |

In `channels.csv`, **1 core** (26) and **2 selective** (32) were reviewed video
by video, **3** (23) has not been reviewed, and **4** (38) is out of scope. In
`all-videos.csv`, `auto_topics` is guessed from the title and often wrong.

## Link a Video From a Page

1. Filter `dewlab_tutorials` by your tutorial's id, and watch what you find.
2. Cite it in the page's `## Where to Read More` section, as you would a book:
   creator, year, title in italics, the link, and a sentence on what the reader
   will get from it.

`dev/check_video_links.py` checks every linked video once a week, and opens an
issue when one is gone.

## Add to the Library

Add a row to `picks.csv` by hand. To list a channel's videos for
`all-videos.csv`, use [yt-dlp](https://github.com/yt-dlp/yt-dlp), which prints
them without downloading any:

```bash
yt-dlp --flat-playlist --print "%(id)s	%(title)s	%(duration)s" \
  "https://www.youtube.com/@SebastianLague/videos"
```
