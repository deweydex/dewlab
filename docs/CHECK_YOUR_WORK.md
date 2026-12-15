# Check Your Work

`check.py` reads your page the way the site does, runs its code, and can open a
pull request for you. If this is your first page, start with
[`YOUR_FIRST_TUTORIAL.md`](YOUR_FIRST_TUTORIAL.md).

## Check a Page

| Command | What it checks | Time |
|---|---|---|
| `python3 check.py tutorials/<id> --no-pr` | One tutorial and its practice page | About 15 seconds |
| `python3 check.py courses/<id>.yaml --no-pr` | One course | A second |
| `python3 check.py` | The whole site | About two minutes, the first time |

You can name several at once.

| A line starts with | Meaning |
|---|---|
| **OK** | This part is fine |
| **Problem** | This would stop the build, or break the page. Fix it, and check again |
| **Note** | Nothing is broken |

`check.py` does not check the links between tutorials, or that every `<img>` has
an `alt`. `python3 build.py --serve` checks both, and shows you the page.

## Open a Pull Request

1. Make a branch, if you are not on one: `git switch -c my-change`.
2. Name every tutorial and course file you changed, and add `--pr`:

   ```bash
   python3 check.py tutorials/first-steps courses/programming-design-principles.yaml --pr
   ```

   The command commits those files, pushes them, and opens GitHub with a pull
   request written for you. Commit anything else, such as a file in `data/`,
   yourself.
3. Read the title and the description. Where somebody could have done it
   differently, say why you chose this way.
4. Press the green button.

Use `--no-pr` when you only want to check files: it does not commit or push.
Without either flag, the command can ask whether you want to commit and push.
Use `--pr` when you are ready to do so without the confirmation prompt.

GitHub then runs the tests. To run them yourself:

```bash
python3 -m pytest tests --ignore=tests/e2e -n auto
```

## If Something Goes Wrong

| What you see | What to do |
|---|---|
| *You are on the `main` branch* | Make a branch: `git switch -c my-change` |
| *git could not push* | Make your own copy of the project: [Before You Start](YOUR_FIRST_TUTORIAL.md#before-you-start) |
| *A package the build needs is not installed*, or *ModuleNotFoundError* | Run `pip install -r requirements-dev.txt` |
| *it calls input() and nobody can type* | Add a [`typed`](WRITING_TUTORIALS.md#typed) block |
| *the site does not read while … has a problem* | Another page is broken. `python3 check.py` says why |
| A **Problem** you do not understand | Paste it into an [issue](https://github.com/deweydex/dewlab/issues/new) |
