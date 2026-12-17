"""Downloadable copies and the series and course archives."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from helpers import *  # noqa: F401,F403
from helpers import FRONTMATTER, b

class TestTheDownloadableCopy:
    """One tutorial with a cell and no maths, built with `standalone=True`:
    the copy is written beside the site, the page links to it, and
    everything it needs to run travels inside it, its datasets included.
    The version list does not travel."""

    def standalone(self, repo) -> str:
        return b.read_copy(repo / "site" / "download", "sample")

    def test_a_tutorial_with_a_cell_gets_a_self_contained_copy_the_page_links_to(self, repo_with_assets):
        write(repo_with_assets, "Some prose, and no maths at all.\n\n```python exec\nid: c\n1 + 1\n```\n")
        b.build(standalone=True)
        # It is written beside the site, as a skeleton of its own and pieces
        # every copy shares, which the browser joins (assets/downloads.js).
        download = repo_with_assets / "site" / "download"
        skeleton = (download / "parts" / "sample.html").read_text()
        assert "<!--dl-part:runtime-" in skeleton
        assert len(skeleton) < 100_000
        assert any(p.name.startswith("runtime-") for p in (download / "shared").iterdir())
        # The page links to it, to be saved under the page's own name.
        page = built(repo_with_assets)
        assert 'href="../download/parts/sample.html" data-dl-save-as="sample.html"' in page
        copy = self.standalone(repo_with_assets)
        # The stylesheet travels inside it.
        assert "--dl-navy" in copy
        # The runtime travels inside it, as a classic script.
        assert "pyodide.js" in copy
        assert len(copy) > 300_000  # confirms the bundle itself is embedded, not a stub
        # It marks itself as standalone.
        assert manifest(copy)["standalone"] is True
        # Nothing is left pointing outside the file.
        assert '<link rel="stylesheet"' not in copy
        assert '<script type="module"' not in copy
        # The Python tools travel inside it, both files of them.
        tools = manifest(copy)["toolsSources"]
        assert list(tools) == ["dewlab_tools.py", "tutorial_tools.py"]
        assert "def show(" in tools["dewlab_tools.py"]
        assert "def compare(" in tools["tutorial_tools.py"]
        # Nothing is left to join.
        assert "<!--dl-part:" not in copy
        # A tutorial without maths does not carry the maths fonts.
        assert ".katex-html" not in copy
        assert "data:font/woff2;base64," in copy  # the accessible fonts still do

    def test_the_version_list_does_not_travel_with_it(self, repo_with_assets):
        # Only the default gets a downloadable copy, so the other releases
        # are not on the reader's disk; a picker offering them would be
        # worse than no picker.
        for version in ("2026.06.02.1", "2026.09.15.1"):
            folder = repo_with_assets / "tutorials" / "sample"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / f"v{version}.md").write_text(
                '---\ntitle: "The Tutorial"\n'
                f'year: "2026-2027"\nversion: {version}\n'
                "status: live\n---\n\nProse.\n"
            )
        set_order(repo_with_assets, "computational-methods", "python-fundamentals",
                  ["sample"])
        b.build(standalone=True)
        hosted = (repo_with_assets / "site" / "tutorials" / "sample.html").read_text()
        assert len(manifest(hosted)["versions"]) == 2
        assert "versions" not in manifest(self.standalone(repo_with_assets))

    def test_a_declared_dataset_travels_inside_the_copy(self, repo_with_assets):
        # A page opened from disk, or offline, cannot fetch data/, so the
        # snapshot and its index entry are in the manifest (#324).
        import base64
        import gzip

        path = write(repo_with_assets, '```python exec\nid: c\ndf = await load_csv("x.csv")\n```\n')
        add_frontmatter(path, "datasets: [x]\n")
        dataset(repo_with_assets, "x")
        b.build(standalone=True)
        copy = manifest(self.standalone(repo_with_assets))
        assert copy["dataIndex"] == {"x.csv": {"snapshot": "2026-09-26"}}
        assert gzip.decompress(base64.b64decode(copy["dataFiles"]["x.csv"])) == b"a,b\n1,2\n"
        # The hosted page fetches both instead.
        hosted = manifest((repo_with_assets / "site" / "tutorials" / "sample.html").read_text())
        assert "dataFiles" not in hosted and "dataIndex" not in hosted
        index = json.loads((repo_with_assets / "site" / "data" / "index.json").read_text())
        assert index == {"x.csv": {"snapshot": "2026-09-26"}}

    def test_an_undeclared_dataset_fails_the_build(self, repo_with_assets):
        # Declaring is what puts a dataset in the downloaded copy.
        write(repo_with_assets, '```python exec\nid: c\ndf = await load_csv("x.csv")\n```\n')
        dataset(repo_with_assets, "x")
        with pytest.raises(b.BuildError, match="datasets: does not list x"):
            b.build()

    def test_it_notes_a_web_address_that_data_keeps_no_copy_of(self, repo_with_assets, capsys):
        write(repo_with_assets, '```python exec\nid: c\n'
                                'df = await load_csv("https://example.org/y.csv")\n```\n')
        b.build(standalone=True)
        assert "keeps no copy of" in capsys.readouterr().err

    def test_a_web_address_data_keeps_a_copy_of_needs_declaring_and_is_not_noted(
            self, repo_with_assets, capsys):
        address = "https://example.org/y.csv"
        recipe = (f"recipe:\n  source: Example\n  url: {address}\n  columns: [a, b]\n"
                  "live: true\naddress: true\n")
        dataset(repo_with_assets, "y", extra=recipe)
        path = write(repo_with_assets, f'```python exec\nid: c\ndf = await load_csv("{address}")\n```\n')
        with pytest.raises(b.BuildError, match="datasets: does not list y"):
            b.build(standalone=True)
        add_frontmatter(path, "datasets: [y]\n")
        capsys.readouterr()
        b.build(standalone=True)
        assert "keeps no copy of" not in capsys.readouterr().err
        index = manifest(self.standalone(repo_with_assets))["dataIndex"]
        assert index["y.csv"]["address"] is True
        assert index["y.csv"]["live"]["url"] == address


class TestTheSeriesArchive:
    """A series of two maths tutorials becomes one archive, with a
    start-here page and a download button on the contents page, and each
    copy inside it runs, carries its fonts, and has no navigation; a
    practice page follows its tutorial into it and is counted. A series of
    one is offered in the singular; a build without the copies offers
    nothing at all. The two helpers that need no build (the filename slug,
    the readable size) are here too."""

    def two_tutorials(self, repo):
        for n in (1, 2):
            path = tutorial_path(repo, f"t{n}")
            path.write_text(
                f'---\ntitle: "T{n}"\n'
                f'year: "2026-2027"\nversion: 2026.08.23.1\n---\n\nAn equation: $x^2$.\n'
            )
        set_order(repo, "computational-methods", "Core skills", ["t1", "t2"])

    def archive(self, repo) -> Path:
        return repo / "site" / "download" / "computational-methods-core-skills.json"

    def test_a_series_of_two_becomes_one_archive_with_a_start_here_page_the_contents_page_offers(self, repo_with_assets):
        self.two_tutorials(repo_with_assets)
        b.build(standalone=True)
        # A series is gathered into one archive.
        assert self.archive(repo_with_assets).is_file()
        files = b.read_archive(self.archive(repo_with_assets))
        # It holds every downloadable copy in the series.
        assert sorted(files) == [
            "computational-methods-core-skills/0-start-here.html",
            "computational-methods-core-skills/01-t1.html",
            "computational-methods-core-skills/02-t2.html",
        ]
        page = files["computational-methods-core-skills/01-t1.html"]
        start_here = files["computational-methods-core-skills/0-start-here.html"]
        # The zip the browser builds is named for the series.
        assert json.loads(self.archive(repo_with_assets).read_text())["zip"] == (
            "computational-methods-core-skills.zip")
        # What it holds still runs.
        assert "pyodide.js" in page
        assert "--dl-navy" in page
        # The start-here page links to every file, in order.
        first = start_here.index("01-t1.html")
        second = start_here.index("02-t2.html")
        assert first < second
        assert 'href="01-t1.html"' in start_here
        assert 'href="02-t2.html"' in start_here
        # The contents page offers it.
        index = (repo_with_assets / "site" / "all-tutorials.html").read_text()
        assert 'href="download/computational-methods-core-skills.json"' in index
        assert "Download all 2" in index
        # The download link sits above the list, not below it.
        link = index.index('href="download/computational-methods-core-skills.json"')
        listing = index.index('<ol class="dl-contents">')
        assert link < listing
        # The download link is a button with a hidden icon.
        assert (
            '<a class="dl-download" href="download/computational-methods-core-skills.json" '
            'data-dl-save-as="computational-methods-core-skills.zip">'
            '<span class="dl-download-icon" aria-hidden="true"></span>'
            "Download all 2" in index
        )
        # The copy of a tutorial in a series: navigation is dropped rather
        # than left broken, and the maths fonts travel with a maths tutorial.
        page = b.read_copy(repo_with_assets / "site" / "download", "t1")
        assert "<nav" not in page
        assert "data:font/woff2;base64," in page

    def test_a_practice_page_follows_its_tutorial_into_the_archive_and_into_the_count(self, repo_with_assets):
        self.two_tutorials(repo_with_assets)
        practice_path = tutorial_path(repo_with_assets, "t1-practice")
        practice_path.write_text(
            '---\ntitle: "T1 practice"\n'
            'year: "2026-2027"\n'
            'version: 2026.08.23.1\npractice_for: t1\n'
            '---\n\n**1.** A question.\n'
        )
        b.build(standalone=True)
        names = sorted(b.read_archive(self.archive(repo_with_assets)))
        # The practice page follows its tutorial.
        assert names == [
            "computational-methods-core-skills/0-start-here.html",
            "computational-methods-core-skills/01-t1.html",
            "computational-methods-core-skills/02-t1-practice.html",
            "computational-methods-core-skills/03-t2.html",
        ]
        # The count includes practice pages: zip_sequence() places them right
        # after their tutorial, so the download count must include them too,
        # or it undersells the zip.
        index = (repo_with_assets / "site" / "all-tutorials.html").read_text()
        assert "Download all 3" in index
        assert "Download all 2" not in index

    def test_a_build_without_the_copies_offers_nothing_to_download(self, repo_with_assets):
        self.two_tutorials(repo_with_assets)
        b.build()
        # No copy is written unless asked.
        assert not (repo_with_assets / "site" / "download").exists()
        # Neither the series archive nor the course archive is offered.
        index = (repo_with_assets / "site" / "all-tutorials.html").read_text()
        assert "dl-download" not in index
        assert "computational-methods-all" not in index

    def test_a_name_and_a_size_are_written_for_people(self, tmp_path):
        # A series name written for people becomes a filename.
        assert b.series_slug("MIT-PDP", "Maths & Programming") == "mit-pdp-maths-programming"
        # A size is reported in units a person reads.
        small = tmp_path / "small"
        small.write_bytes(b"x" * 4000)
        big = tmp_path / "big"
        big.write_bytes(b"x" * 2_500_000)
        assert b.readable_size(small) == "4 KB"
        assert b.readable_size(big) == "2 MB"
        assert b.readable_bytes(2_500_000) == "2 MB"


class TestTheCourseArchive:
    """One archive per course file (a "module" on the contents page):
    every series numbered as a single sequence, a practice page still
    behind its tutorial, and the course's mixed problem sets at the end.
    Each scenario matches the whole listing, so they stay apart."""

    def practice(self, repo, slug: str, **frontmatter) -> Path:
        path = tutorial_path(repo, slug)
        extra = "".join(
            f"{key}: {value}\n" if not isinstance(value, list)
            else f"{key}:\n" + "".join(f"  - {v}\n" for v in value)
            for key, value in frontmatter.items()
        )
        path.write_text(
            FRONTMATTER.format(version="2026.08.23.1").replace(
                "version: 2026.08.23.1\n", f"version: 2026.08.23.1\n{extra}")
            + "**1.** A question.\n"
        )
        return path

    def archive(self, repo) -> Path:
        return repo / "site" / "download" / "computational-methods-all.json"

    def test_two_series_are_numbered_continuously_with_a_practice_page_following_its_tutorial_and_a_mixed_set_at_the_end(self, repo_with_assets):
        write(repo_with_assets, "One.\n", slug="one")
        self.practice(repo_with_assets, "one-practice", practice_for="one")
        write_in_series(repo_with_assets, "Two.\n", slug="two", series="simulation")
        set_order(repo_with_assets, "computational-methods", "simulation", ["two"])
        self.practice(repo_with_assets, "mixed", practice_across=["one", "two"])
        b.build(standalone=True)
        # It gathers every series in the course.
        assert self.archive(repo_with_assets).is_file()
        files = b.read_archive(self.archive(repo_with_assets))
        names = sorted(files)
        start_here = files["computational-methods/0-start-here.html"]
        # Numbering does not restart between series, a practice page follows
        # its own tutorial rather than being sorted separately, and the
        # mixed set lands at the end, after both series.
        assert names == [
            "computational-methods/0-start-here.html",
            "computational-methods/01-one.html",
            "computational-methods/02-one-practice.html",
            "computational-methods/03-two.html",
            "computational-methods/04-mixed.html",
        ]
        assert "Mixed problems" in start_here
        assert start_here.index("03-two.html") < start_here.index("04-mixed.html")
        # The contents page offers it.
        index = (repo_with_assets / "site" / "all-tutorials.html").read_text()
        assert 'href="download/computational-methods-all.json"' in index
        assert 'data-dl-save-as="computational-methods-all.zip"' in index


class TestDownloadsDoNotCollide:
    """An id is site-wide, so the download folder is flat: one copy per
    page at download/parts/<id>.html, and a tutorial listed on two courses has
    one copy, not one per course, while each course's archive gathers its
    own listing."""

    def test_a_tutorial_on_two_courses_has_one_copy_and_a_place_in_each_archive(self, repo_with_assets):
        write(repo_with_assets, "One.\n", slug="first-steps")
        write(repo_with_assets, "Two.\n", slug="second")
        course(repo_with_assets, "zz-other", {"Intro": ["first-steps"]})
        b.build(standalone=True)
        # Every page has one downloadable copy, by its id.
        pages = list((repo_with_assets / "site" / "tutorials").rglob("*.html"))
        download = repo_with_assets / "site" / "download"
        copies = list((download / "parts").glob("*.html"))
        assert len(copies) == len(pages) == 2
        assert (download / "parts" / "first-steps.html").is_file()
        page = built(repo_with_assets, "first-steps")
        assert 'href="../download/parts/first-steps.html"' in page
        # Each course archive gathers its own listing.
        assert list(b.read_archive(download / "zz-other-all.json")) == [
            "zz-other/01-first-steps.html", "zz-other/0-start-here.html"]
        assert sorted(b.read_archive(download / "computational-methods-all.json")) == [
            "computational-methods/0-start-here.html",
            "computational-methods/01-first-steps.html",
            "computational-methods/02-second.html",
        ]
        # The pieces every copy repeats are on the site once, not once a copy.
        runtimes = [p for p in (download / "shared").iterdir() if p.name.startswith("runtime-")]
        assert len(runtimes) == 1


class TestTheNotebookToKeep:
    """download/notebook/: the Notebook and the Workspace, copied so they
    open without the site. The build copies compose/ whole, but takes the
    files it needs from assets/ off a list kept by hand
    (NOTEBOOK_ASSET_FILES), so a file the pages start to use and the list
    leaves out is missing only from the download. A missing script stops
    the page's own script from starting: the Notebook draws, and none of
    its buttons does anything."""

    # A quoted address that starts ./ or ../: an import, a <script> or
    # <link>, a fetch, a worker, or a link.
    ADDRESS = re.compile(r"""["'`](\.{1,2}/[^"'`?#\s]+)["'`]""")

    def test_every_address_in_it_has_a_file_behind_it(self, repo_with_assets):
        write(repo_with_assets, "Prose.\n")
        b.build(standalone=True)
        bundle = repo_with_assets / "site" / "download" / "notebook"
        compose = bundle / "compose"
        pending = sorted(compose.glob("*.html")) + sorted(compose.glob("*.js"))
        read, missing = set(), []
        while pending:
            source = pending.pop().resolve()
            if source in read:
                continue
            read.add(source)
            for address in self.ADDRESS.findall(source.read_text()):
                target = (source.parent / address).resolve()
                if not target.exists():
                    missing.append(f"{source.relative_to(bundle.resolve())} names {address}")
                # dewlab's own scripts import others in turn. The vendored
                # bundles are built to need nothing beside them.
                elif target.suffix == ".js" and "vendor" not in target.parts:
                    pending.append(target)
        assert read > {p.resolve() for p in compose.glob("*.js")}, "the scan read no scripts"
        assert not missing, "\n".join(missing)

    def test_it_opens_from_one_file_at_the_top_and_comes_zipped(self, repo_with_assets):
        write(repo_with_assets, "Prose.\n")
        b.build(standalone=True)
        download = repo_with_assets / "site" / "download"
        assert (download / "notebook" / "compose" / "notebook.html").is_file()
        top = (download / "notebook" / "index.html").read_text()
        assert 'window.location.replace("compose/notebook.html")' in top
        assert (download / "notebook.zip").is_file()

    def test_its_page_offers_no_copy_of_itself(self, repo_with_assets):
        write(repo_with_assets, "Prose.\n")
        b.build(standalone=True)
        site = repo_with_assets / "site"
        assert "notebook.zip" in (site / "compose" / "notebook.html").read_text()
        assert "notebook.zip" not in (site / "download" / "notebook" / "compose" / "notebook.html").read_text()
