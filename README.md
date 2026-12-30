# explain-in-html

A Claude Code plugin with two skills that turn a substantial explanation into a self-contained local HTML page with figures, read top-down, the way an expert onboards a newcomer: the conclusion first, every term explained where it appears, and a hand-drawn figure wherever the content has a shape.

- **explain-in-html** writes the page: who it is for, its structure (the topic in one minute, the words you need, how the parts fit, the details, decisions and what comes next, a glossary), and how it is written.
- **figures** draws the figures: which kind of figure fits the content, the standard notation it follows (C4-style architecture, UML sequence and state diagrams, flowcharts), shared light and dark styles, and a check that renders the page in dark and in light and looks for overlapping labels. It also works on its own, for figures in a README, a notebook or slides.

[An example page](plugins/explain-in-html/skills/explain-in-html/example.html), made with the plugin, explains how the two skills work together. GitHub shows its source: download it and open it in a browser.

## Install

In Claude Code:

```
/plugin marketplace add avidaldo/explain-in-html
/plugin install explain-in-html@explain-in-html
```

To get later changes, run `/plugin marketplace update explain-in-html`, or turn on auto-update for this marketplace in `/plugin`.

Requirements, for the check that renders each page before handing it over:

- Python 3.10 or later, with the package Pillow (`pip install pillow`);
- Chrome, Chromium or Edge. The check finds them on `PATH` and in their usual install folders on macOS and Windows; otherwise it takes the path with `--browser`.

Optional: create `~/.claude/skill-notes/explain-in-html.md` with what is yours alone, such as terms your pages need not explain, or a page of yours to take as the model. See [Your own adjustments](#your-own-adjustments).

## Use

Ask for an explanation of something substantial, such as "explain this plan in an HTML page" or "help me understand how this architecture fits together", or call it directly with `/explain-in-html:explain-in-html`. Claude writes `<topic>_explained.html` next to the material it explains, checks it rendered, and tells you how to open it.

The page is written in the language of your request. Your own instructions and the project's (`CLAUDE.md`, `AGENTS.md`) take precedence over the skills' defaults, for example about where files go or which terms need no explanation.

## Your own adjustments

Each skill reads a notes file of your own when it runs, if it exists: `~/.claude/skill-notes/explain-in-html.md` and `~/.claude/skill-notes/figures.md`. Write there what is yours alone, such as terms your pages need not explain, or a page of yours to take as the model. The files live outside the plugin, so an update never touches them, and they are read only when the skill runs. When Claude learns a new preference of yours for these skills, it records it there too, and offers to create the file if it does not exist yet.

## Layout

```
.claude-plugin/marketplace.json           the marketplace: one plugin
plugins/explain-in-html/
  .claude-plugin/plugin.json
  skills/explain-in-html/                 the page: SKILL.md, template.html, new_page.py, example.html
  skills/figures/                         the figures: SKILL.md, figures.css, render_check.py
```

The two skills must stay side by side: every page inlines `figures/figures.css`, and the page skill runs `figures/render_check.py`.

## Licence

The [WTFPL](LICENSE): do what the fuck you want to.
