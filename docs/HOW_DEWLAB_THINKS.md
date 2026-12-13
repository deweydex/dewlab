# How dewlab Thinks

dewlab is a place to read, explore and practise without needing to install
software or have a dewlab account. Its design tries to give learners room
to think, make mistakes, ask for help and keep their own work.

The [pedagogical style guide](../planning/PEDAGOGICAL_STYLE_GUIDE.md) is the
main guide for teaching and writing. It offers questions and examples, not
a set of rules to comply with. This document explains the distinction between
educational choices and technical requirements.

<a id="what-the-machine-holds-you-to"></a>
## Which Rules Are Enforced

| Requirement | Why it matters |
|---|---|
| Runnable cells have unique ids; world variants use the appropriate suffix | The tutorial id and cell id identify saved work. Renaming them can lose access to that work |
| Frontmatter, fences and references between blocks are valid | The page needs to build and display correctly |
| Required links, images, datasets and includes exist | Learners need to reach the material |
| Solutions used for comparisons run | An answer or comparison needs to work as intended |
| Images have appropriate alt text (empty for purely decorative images) | Learners using assistive technology need access to the information |

See [Writing tutorials](WRITING_TUTORIALS.md) for the exact syntax and
[Check your work](CHECK_YOUR_WORK.md) for the commands. A deliberate error
in an example or an unfinished exercise is different from a broken worked
solution.

The project's advisory checks report possible maintenance or editorial
issues. They do not block a pull request. A phrase match, a choice of page
structure, a number of hints or a length of code cannot establish whether a
tutorial is good. Such questions belong in editorial discussion.

<a id="why-and-how-far-it-bends"></a>
## Educational Choices

<a id="being-wrong"></a>
<a id="no-verdicts"></a>
<a id="discover-then-name"></a>
<a id="nothing-is-taught-once"></a>
<a id="two-to-four-predictions"></a>
<a id="plain-words"></a>
<a id="help-that-waits"></a>
<a id="code-on-the-page"></a>
<a id="worlds"></a>
The software supports several ways of teaching. A prediction can make a run
answer a question; a worked example can introduce a method; a hint can offer
help; a practice problem can revisit an idea; a choice of contexts can give
a learner a reason to investigate. None is required merely because the
software supports it.

The [pedagogical guide](../planning/PEDAGOGICAL_STYLE_GUIDE.md) discusses
when such approaches might be useful. We do not prescribe a tutorial's
duration, number of predictions, number of problems or length of cells.

The choice not to score tutorial attempts is a feature of dewlab, not a
claim that assessment or feedback has no place in education. Teachers can
use the materials alongside their own assessment practices.

<a id="disagreeing"></a>
## Disagreeing

We are interested in why a choice helps learners, not whether it matches a
preference already written down. Contributors are welcome to use different
approaches and to propose changes to the guidance itself. A pull request
or discussion is an opportunity to learn from one another, not to justify
every departure from a template.

Technical requirements should also be open to improvement, but a change
to them needs to preserve the functionality, accessibility and existing
work that they protect.
