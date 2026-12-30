---
name: figures
description: Draw figures (architecture diagrams, sequence diagrams, step flows, timelines, schematics, roadmaps, small charts) as offline files in the repo being worked on, with shared light/dark styles, a title that states the finding, a caption with the source, and a rendered check for overlapping labels. Use whenever a figure is needed, inside an explanation page (explain-in-html relies on it), a README, a notebook, teaching material or slides, or when the user asks for "a figure", "a diagram", "draw this".
---

# Figures

How figures are made, wherever they appear. The explanation pages of the explain-in-html skill use it for every figure; anything else that needs a figure (a README, a notebook, teaching material, slides) uses it too. The user's instructions and the project's own (`CLAUDE.md`, `AGENTS.md`) take precedence where they differ, for example about where files may be written.

Before drawing, read `~/.claude/skill-notes/figures.md` if it exists: the user's own adjustments to this skill, which take precedence over it. A new preference of the user goes there, not in this skill. If that file does not exist and the user states a preference about figures, offer to create it with that preference.

## Offline and local

- **Every file lives in the repo being worked on**, next to what it illustrates: not in a cloud document or a claude.ai artifact unless the user asks for one, and never only in `/tmp`.
- **Nothing is fetched when the figure opens:** no CDN, no web fonts, no online renderer (mermaid.ink, Kroki and the like). Everything a figure needs is inside its file.
- **JavaScript is allowed**, inline, for a toggle or a hover detail. Every fact stays visible without clicking or hovering: interaction may add, never hide, because a print or a screenshot shows only the static view.

## Two forms

1. **In an HTML page**: a `<figure>` block. The page's `<style>` holds [figures.css](figures.css) whole (explain-in-html's `new_page.py` puts it there), and the page has the arrowhead `<defs>` once (see below).

   ```html
   <figure>
   <div class="ftitle">The finding, as a sentence</div>
   <svg viewBox="0 0 760 H" role="img" aria-label="What the figure shows">…</svg>
   <figcaption>Source, assumptions, and whether it is schematic.</figcaption>
   </figure>
   ```

2. **A standalone `.svg` file** (for Markdown, notebooks, slides): put figures.css whole in a `<style><![CDATA[ … ]]></style>` inside the `<svg>` (an SVG file is XML, and CDATA keeps the CSS from being read as markup), and the arrowhead `<defs>` too, so the file keeps its styles and both themes wherever it is shown; the theme follows the viewer's system setting. Give the `<svg>` `width` and `height` equal to its viewBox. The title and the caption go in the surrounding text, since they are not in the SVG.

Arrowhead, once per page or per standalone SVG:

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
  <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" class="ahp"/>
  </marker>
</defs></svg>
```

## Choose the figure by the shape of the content

| Content | Figure | Notation it follows |
| --- | --- | --- |
| An architecture | boxes and arrows | the C4 model, at the container and component levels: a box per part with its name and kind (web app, database, the model's server), a boundary around the parts of one system, each arrow labelled with what flows |
| An exchange between parts, in time order (a login, a request) | a sequence diagram (see below) | a UML sequence diagram |
| The states something goes through (a ticket's status, an agent's loop) | a state diagram | a UML state machine: a rounded box per state, a `dot` for the start, each arrow labelled with the event that moves it, and its condition in brackets when it has one |
| A procedure | a step flow, with side tags for the variants of each step | a flowchart (a UML activity diagram): a box per step, a diamond per decision |
| Years, or what each period is for | a timeline with one lane per kind | none |
| A mechanism | a schematic with a worked example | none: its encoding is invented, so keep one meaning per axis (see *Drawing*) and say in the text what its shapes mean |
| Measured counts | bars or a line, values on the marks | the chart's own conventions (see *Charts*) |
| The order of work | a roadmap | a Gantt chart, when the work has dates |

**Prefer a standard notation whenever the content has one.** Its shapes then mean what that notation says, in its simplest form (no activation bars, no multiplicities unless the point is about them): readers who know it read the figure without guessing, and readers who don't learn a notation they will meet at work. Invent an encoding only where no standard fits, as in a mechanism. Draw a standard notation by hand with figures.css, not with an engine such as Mermaid: hand layout keeps control of placement, and an SVG file renders the same in Jupyter, VS Code and GitHub.

No figure when the content has no shape: a list stays a list, a comparison of attributes stays a table.

## Drawing

- **Inline SVG, coordinates written by hand**, `viewBox="0 0 760 H"`, H as small as the content allows.
- **Only the classes and colours of figures.css**, never an inline colour, so both themes work. Text: `t`, `ts`, `tm`, `tb`. Boxes: `node`, `node-new` (new in this change), `node-dash` (optional or proposed), `node-ok`/`node-open`/`node-prop`/`node-no` (by status), `card`, `lanebg`. Arrows: `arrow` (a call or a step), `arrow-back` (dashed: a reply or a return), `arrow-event` (dotted: an event); `dot` and `link` (a line with no head) where branches meet; `frame`, `frame-tab` and `frame-sep` for alternatives in a sequence diagram. A label that has to cross a line, such as a lifeline in a sequence diagram, sits on a `mask` rect drawn just before it. A hue for a kind of thing: `<hue>-t` for its boxes, `<hue>` for its marks, `c-<hue>` for its labels, `l-<hue>` (with `dashed`) for its lines; hues are blue, orange, pink, teal, purple and grey.
- **One hue per kind of thing, kept across the whole page.** If the server is teal in the first figure, it is teal in every figure.
- **Each figure states its finding** in the title (`.ftitle`), outside the SVG. The caption gives the source of every number and the assumptions; a schematic says it is one.
- **No label overlaps a mark, a line or another label.** A legend only when direct labels do not fit.
- **Connectors run horizontally and vertically, turning at right angles** (`d="M x1,y1 H x2 V y2"`), never diagonally. Lines that run along the boxes' sides are easier to follow, and two lines that cross do so at a right angle, which reads clearly. Lines of data in a chart, and the shapes of a schematic, are not connectors.
- **A decision is a diamond** (a `<polygon>` with a box class) holding a short question, with a label on every exit: yes and no, or the outcome. Branches that join again run into a `dot` as `link` lines, and one arrow leaves it.
- **A part that lives inside another is drawn inside it**, not beside it with an arrow: the interceptor inside the HTTP client, the security filter inside the server. An arrow says one part talks to another; nesting says one is part of the other, and swapping them tells the reader the wrong thing. The outer box's name sits at its top-left, and the boxes inside keep at least 10 units from its border.
- **One meaning per axis.** When rows or columns are moments (calls, steps, turns), draw each moment whole, repeating what takes part in each. A box drawn once across several moments says it is one thing that lasts through them and keeps state: draw it once only when that is true (the program that keeps the conversation), never for a part that starts afresh each time (a server that keeps nothing between calls). A sequence diagram's lifeline is the exception: by convention it says only that the part exists while time runs down.
- **Small enough to read: at most about nine boxes and twelve arrows** (in a sequence diagram, twelve messages). Each box is a distinct idea, and a line is drawn only when it says something the layout does not. Above that, split: an overview with one box per group, then a detail figure for each group that needs one. A sequence diagram splits by phase.

## Sequence diagrams

The parts across the top, one lifeline each (`dash`), time running down.

- **One line style per kind of message:** `arrow` for a call, `arrow-back` for its reply, `arrow-event` for an event, a notice nobody waits for (a stored value changes, a stream emits). The caption says which style is which.
- **Alternative paths go in one frame**, not one after another as if they happened in turn: a `frame` with `alt` in its `frame-tab`, one section per alternative split by a `frame-sep`, each section opening with its condition in brackets. Draw the frame after the lifelines; a condition that crosses a lifeline sits on a `mask`, like any label.

```html
<rect class="frame" x="10" y="200" width="740" height="190"/>
<path class="frame-tab" d="M10,200 h40 v14 l-6,6 h-34 z"/>
<text class="tm tw" x="18" y="214">alt</text>
<rect class="mask" x="56" y="203" width="92" height="14"/>
<text class="tm mono" x="58" y="214">[token valid]</text>
<!-- the messages of the first alternative -->
<path class="frame-sep" d="M10,300 H750"/>
<rect class="mask" x="16" y="305" width="104" height="14"/>
<text class="tm mono" x="18" y="316">[token expired]</text>
<!-- the messages of the second alternative -->
```

## Charts

When a `dataviz` skill is available, it also applies to any chart: follow its rules for the chart's form and marks, but take the colours from figures.css, so that a page reads as one system.

## Check before handing over

Never hand over a figure you have not seen rendered.

```bash
python3 "${CLAUDE_SKILL_DIR}/render_check.py" <page.html or figure.svg>
```

It renders the file with headless Chrome, Chromium or Edge, in the dark theme and in the light one, cuts each screenshot into parts (`dark_part00.png`, `light_part00.png`…), and prints the folder they are in. `--theme dark` or `--theme light` renders only one. It needs the Python package Pillow; if Pillow or the browser is missing, its message says how to fix it.

1. **Dark first:** read every dark part, and look for overlapping labels, clipped text, truncated legend lines and text too faint for its background.
2. **Then light:** read the light parts that hold a figure or a coloured box. The layout is the same in both themes, so look only at the colours: a label that reads well on a dark box can be faint on its light version.
3. Fix what you found.
4. Render again and look at the figures you changed, in both themes.
5. Read the figure as a newcomer would: for each box drawn once, each box drawn inside another and each line between rows, say what it claims, and check that the finding in the title agrees. A single model box drawn across three calls says the model lasts and keeps state, which contradicts a title such as "The model remembers nothing".

## Worked example

The explain-in-html skill's `example.html` has figures drawn with these rules: an architecture with parts nested inside their owner, and a step flow with a decision and a loop.
