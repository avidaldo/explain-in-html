# Working on this repository

- **This repository is public.** The skills hold no personal details, private paths, names of private projects or dated anecdotes about a user. Each rule keeps its reason as a short example that holds for anyone.
- **A user's own adjustments are not part of the skills:** they go in that user's notes file, `~/.claude/skill-notes/<skill>.md`, which each skill reads when it runs (the README explains it).
- **The two skills stay side by side:** `explain-in-html` inlines `../figures/figures.css` into every page and runs `../figures/render_check.py`.
- **Before committing:** run `claude plugin validate .`, and after a change to `figures.css`, the template or the example, render `example.html` with `render_check.py` and look at every part.
