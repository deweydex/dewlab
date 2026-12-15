# Editing a Page in Your Browser

For a teacher who sees something to fix on a page, such as a typo or a sentence
that is hard to follow. You do not need Git, and there is nothing to install.

Your change goes to the course owner as a proposal, which GitHub calls a **pull
request**. The page changes for everyone once the proposal is merged and the site rebuilds.

## What You Need

- A GitHub account, and an invitation to this repository from the course owner.
- A computer, or a tablet held wide.
- A token, which you make once.

## Make a Token

A **token** is a credential that lets the editor act on GitHub on your behalf.
The permissions below allow it to write repository contents and pull requests.
Limit it to this repository, keep it private, and revoke it in GitHub if you
think someone else has obtained it.

1. Sign in to GitHub. Open **Settings**, **Developer settings**, **Personal
   access tokens**, **Fine-grained tokens**, and press **Generate new token**.
2. Give it a name, such as "dewlab editing", and choose how long it lasts. A few
   months is sensible.
3. Under **Repository access**, choose **Only select repositories** and
   `deweydex/dewlab`.
4. Under **Repository permissions**, set **Contents** and **Pull requests** to
   **Read and write**. Leave the rest alone.
5. Press **Generate token** and copy it. GitHub shows it once.

## Edit a Page

1. Open the page. Open **Settings**, at the edge of the page, scroll to the
   bottom, and press **Edit this page**.
2. The first time, paste your token and press **Start editing**. The token is saved in this browser. Use a trusted device and press **Forget my
   token** when you no longer need it.
3. Click a heading or a paragraph, and type. Click somewhere else to finish.
4. Open **Settings** and press **Open pull request**. The page shows where your
   proposal is.
5. To add more, keep editing and press **Open pull request** again.

| Button | What it does |
|---|---|
| **Discard my changes** | Puts the page back as it was |
| **Stop editing** | Leaves edit mode. If you have unsaved changes, it asks, then loses them |

You can also start by adding `#edit` to the end of the page's address.

## What You Can Change

| Part of the page | How |
|---|---|
| A heading, paragraph, list or quote | Type in place. Maths shows as `$x^2$`: change it, and keep the dollar signs |
| A fold, such as a hint or an answer | Every fold opens. Type in its text, or in its title |
| A table | Click a cell, type, and press Enter. You cannot add a row or a column |
| A code block, a picture, maths on its own line, or a list inside a list | A box shows the markdown. Change the words, and keep the symbols around them |
| A code cell | Edit its code, its hints and its solutions. **Its id is fixed, because readers' saved work depends on it** |
| A question, a web editor, a challenge, or text that pages share | Locked. Edit its file on GitHub |

The page's address names its file:

| Address ends in | File |
|---|---|
| `tutorials/<id>.html` | `tutorials/<id>/<id>.md` |
| `tutorials/<id>-practice.html` | `tutorials/<id>/<id>-practice.md` |

## What Happens Next

The course owner reads your proposal, and may ask you a question. Once it is
approved and merged, the site rebuilds with your change.

## If Something Goes Wrong

| What you see | What to do |
|---|---|
| `deweydex/dewlab` is not in GitHub's list | You do not have access yet. Ask the course owner |
| *Could not read this page's source from GitHub* | Press **Forget my token**, and make a new one |
| *Editing needs a larger screen* | Open the page on a computer |
| *This page has changed on GitHub since the site was built* | Reload the page, and make your changes again |
| A part of the page does not respond | It is locked: see the table above |
| You are not sure about a change | Press **Discard my changes**. Nothing is sent until you press **Open pull request** |
