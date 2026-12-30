---
name: explain-in-html
description: Writes a new, self-contained local HTML page with figures that explains a plan, an architecture, a workflow, a set of decisions and their variants, or a concept, top-down, as an expert onboarding a newcomer. Use when the user asks to explain something substantial or to help them understand how it fits together ("explain the plan", "help me understand how this fits together", "an HTML page with figures", "for someone onboarding"), or invokes /explain-in-html. Also the yardstick when the user asks to review documentation for how well it explains.
---

# Explaining something in a new HTML page

A substantial explanation is delivered as one local HTML file with figures, read top-down, the way an expert onboards a newcomer: the conclusion first, every term explained where it appears, and a figure wherever the content has a shape.

The figures follow the **figures** skill that comes with this one (listed as `explain-in-html:figures` when installed as a plugin, as `figures` when installed as a personal skill): load it before drawing the first figure. It owns which figure fits, how it is drawn, the shared styles (`figures.css`) and the rendered check. This skill owns the page around them.

The user's instructions and the project's own (its `CLAUDE.md`, `AGENTS.md`) take precedence where they say something different, for example about where files may be written or which terms need no explanation.

Before writing, read `~/.claude/skill-notes/explain-in-html.md` if it exists: the user's own adjustments to this skill, which take precedence over it. A new preference of the user goes there, not in this skill. If that file does not exist and the user states a preference about pages, offer to create it with that preference.

[example.html](example.html) is a page made with this skill; it explains the two skills. Open it only when unsure of the tone or the density of figures: it is long.

## When to use it

- **A substantial explanation becomes a page.** A quick question stays in chat.
- **Local and offline.** Write a file next to the work, not a claude.ai artifact or a cloud document, unless the user asks for one. The page opens offline: its CSS, JavaScript and figures are inside the file, with no CDN and no web fonts. JavaScript is allowed, but every fact stays visible without clicking or hovering, because a print or a screenshot shows only the static view.
- **Save it next to the material it explains**, named `<topic>_explained.html`: the plan in `new_plan/plan.md` gets `new_plan/plan_explained.html`. Do not put it inside a project's documentation folder unless asked: those folders usually have their own rules.
- **Start it from the template**, which copies [template.html](template.html) with the figures skill's `figures.css` inlined, and refuses to overwrite an existing file:

  ```bash
  python3 "${CLAUDE_SKILL_DIR}/new_page.py" <dir>/<topic>_explained.html
  ```

- **Auto by default, with a theme switch.** The template carries an Auto · Dark · Light switch at the top right; keep it in that order, with Auto checked. Auto follows the viewer's system setting (`prefers-color-scheme`); Dark and Light force a theme. The switch is three radio buttons that `figures.css` reads with `:has()`, so it needs no JavaScript. The page does not follow an editor's theme, but a viewer may add its own styles: VS Code's web views set a text colour for `code` and links. So the template sets every text colour itself.
- **Write in the language of the request**, unless the user asks for another. Set `<html lang>` to it and translate the template's fixed labels: the theme switch and its `aria-label`, "How to read this page", "Contents", the status tags and "Glossary".

## The reader

- **Decide who the page is for before writing:** the user, unless they name someone else ("for the new team member", "for my students"). The one-line lead under the title says who the page is for.
- **Explain what that reader does not already know.** Skip a term only if the user or their instructions name it as known to the reader; otherwise explain it. When in doubt, explain: a needless sentence costs less than a lost reader.

## Scope: the main ideas and how they fit

- **Explain what was asked**, at the level of its main ideas and how the parts fit together.
- **Leave out incidental detail** (old versions, past bugs, the history of the code) unless it changes the picture. A page on the architecture of a new workflow needs the workflow, not a setting of the system it replaced.
- **Read the sources before writing**: the plan, its decision notes, its measurements. Take every number from them. Do not read side topics "for completeness". Do not invent a number: if it is not in the sources, leave it out, or give it as an estimate or a worked example, labelled as such.

## Structure, top-down

1. **Title and a one-line lead**: what the page explains, and for whom. Below it, a meta line with the as-of date and where the numbers come from.
2. **A "How to read this page" box**: sections open with their conclusion, terms are in bold, and the status tags mean what they say.
3. **A table of contents.**
4. **"X in one minute"**: three numbered points.
5. **The words you need**, with a figure if the vocabulary has a shape (kinds of record, roles).
6. **The architecture or workflow figure**, followed by a numbered list explaining each box.
7. **The details, one section each.** Every section opens with a line `Conclusion: ...`.
8. **Decisions and variants**, when the topic has choices. Put an inline status box where each one acts. At the end, an "at a glance" table with four columns: variant, where it acts, what it changes, status.
9. **What happens next**, as a roadmap figure, when the topic has a future (a plan, a migration).
10. **A glossary** of every term in bold.

A concept or a finished system usually has no sections 8 and 9: leave them out, and also remove the sentence on status tags from the "How to read" box. Headings are not numbered, so that a section can be dropped or moved without renumbering the rest.

## Writing

- **The voice of a senior colleague onboarding a newcomer.** Plain words, short sentences, no preamble. Use the field's real terms and current practices, since the reader wants to learn them: name each one and explain it, rather than avoid it.
- **Conclusion first**, in the page and in every section. Then the reasons.
- **One line of thought per paragraph.** Who decides, what is possible, what it costs and how it is measured are separate lines of thought, so they go in separate paragraphs. When the text moves from one to the next, it says so.
- **Each sentence names who acts:** "the scheduler drops the job", not "the job gets dropped"; "the team's rules exclude these providers", not "the data excludes them".
- **Nothing depends on what the reader has not seen:** a figure that is not on the page, a conversation, a draft, an earlier version.
- **Terms.**
  - A term appears in bold (`<dfn>`), explained in one sentence where it first appears (what it is, and why it matters here), and again in the glossary.
  - **One name per thing, and one thing per name.** Before writing, list the terms the page needs and settle one name for each. Look for a word with two meanings (*provider* for both a company that serves models and one that rents out machines) and for two names of one thing (*hosted model* and *a provider's model*).
  - **Name things by what they are:** "draw the subjects first", not "D8". Give the code in brackets after it, so the reader can find it in the sources.
  - **Coin a label only when it truly helps.** A short name made up for a part, an option or a version ("route B", "the gather") is one more term for the reader to learn. Use a descriptive phrase ("the option that caches the results") instead. If a short name really helps, introduce it like any other term: explain it where it first appears and add it to the glossary.
- **Analogies and small worked examples.** Each mechanism gets one worked example with small round numbers, and may get one everyday analogy.
  - **An analogy is used once**, where the term is introduced. After that the text uses the real term.
  - **Use an analogy only if it fits the mechanism.** A sample drawn by hashing each record's ID is not a "lottery": a lottery draws different winners each time, while the hash picks the same subset on every run. When no analogy fits, say plainly what the thing is.
- **Say how you know.** Every number comes from a source, and the caption or the text says which. Every claim about a tool or a library is one checked in the sources or its documentation. Estimates and made-up examples are labelled as such.
- **Status tags**: decided (green), open (amber), proposal (blue), withdrawn (red).

## Check before handing over

Never hand over a page you have not seen rendered. Run the figures skill's check on the whole page, which renders it in dark and in light. Read every dark part, then the light parts that hold a figure or a coloured box; fix, and render again:

```bash
python3 "${CLAUDE_SKILL_DIR}/../figures/render_check.py" <page.html>
```

It needs Chrome, Chromium or Edge, and the Python package Pillow. If one is missing, its message says which and how to fix it: ask the user to install it. If the check still cannot run, read the page as its reader would to verify every figure, link, and layout element displays correctly before handing it over.

Then read the page once more as its reader would: every section opens with its conclusion, every bold term is explained where it first appears and in the glossary, every number says where it comes from.

## Hand-over

A short chat message containing:

- who the page is written for, in one line;
- the path to the file, and the command that opens it on the user's system (`xdg-open` on Linux, `open` on macOS, `start` on Windows);
- the list of sections;
- which numbers are estimates.

Do not repeat the page's content in chat.

## As criteria for reviewing documentation

When asked to review documentation for how well it explains, check each page for:

- the conclusion first;
- every term explained where it first appears, one name per thing, and a coined label only where it helps and is explained like any other term;
- a figure wherever the content has a shape;
- descriptive names rather than codes;
- one line of thought per paragraph, and sentences that name who acts;
- numbers and claims traceable to a source;
- scope kept to the main ideas.
