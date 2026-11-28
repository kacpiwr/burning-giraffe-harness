---
name: report
description: Use when the user asks for a report, explanation or summary of work done, code written, research or a long document. Builds a short, interactive HTML report signed "Report". Asks for report type and detail level first.
---

# Report

Turn work (code, research, long material) into one self-contained HTML report that is easy to scan and as short as possible without losing substance.

## Rule zero

Simple and short. Plain words. No filler, no repeating the same point, no "in conclusion". If a sentence can go and nothing is lost, it goes. A table or chart beats a paragraph. Exhaustive on facts, minimal on words.

## Step 1: ask first

Before writing anything, call AskUserQuestion with two questions. Skip a question only if the user already answered it in the request.

1. **Report type** (header: "Rodzaj")
   - Kod: explains code and the workflow that works now (for Claude Code work)
   - Research: answers a question from gathered sources
   - Streszczenie: summarizes a long input
2. **Detail level** (header: "Szczegółowość")
   - Przegląd: only key changes or findings
   - Standard: key parts with explanation (default)
   - Pełny: everything, step by step

Detail level controls how much input is covered. Example: a 2000-line PR gets the 5-10 most important changes at Przegląd, each meaningful file or function at Standard, every part at Pełny. State at the top what was covered and what was left out.

## Step 2: gather before writing

Read the real material first: the diff, files, sources, document. Never describe code or sources you have not opened. Compute numbers by running code, do not estimate them.

## Step 3: structure by type

All types start with a **one-glance summary** at the top (3-4 sentences max) and a **clickable table of contents** (sticky, anchors to every section).

### Kod

1. Summary: what was done, does it work (yes / partly / no)
2. Workflow diagram: clickable steps, each jumps to its section
3. One section per element: code snippet (collapsible for long ones) plus 1-2 sentences on what it does. Mark what runs today versus what is planned.
4. Charts or diagrams only if they explain something (data flow, sizes, timings)
5. Not working yet and next steps (short list)

### Research

1. Answer to the question in 3-4 sentences
2. Key findings: each one a line, expands on click
3. Comparison table when options are compared
4. Recommendation and risks
5. Sources at the bottom, as links

### Streszczenie

1. General summary of the whole input
2. Table of contents
3. Section-by-section summary, one block per element of the source
4. Tables, charts and visualizations wherever there are numbers or comparisons (these matter most here)
5. Open points, if any

## Design

- Palette (two modes, default is light):
  - Light: background `#F4EBDD` (beige), text `#3A2618` (dark brown), accent `#8A5A36`, muted `#6B5443`, cards `#EBDFCB`
  - Dark: background `#3A2618`, text `#F4EBDD`, accent `#D9A56B`, cards `#4A3322`
  - Add a small toggle for the switch. Respect `prefers-color-scheme` as the starting point.
- Headings: serif, Lora (Google Fonts), with `Georgia, serif` fallback
- Body: readable sans, Inter, with `system-ui, sans-serif` fallback
- Code: monospace on card background, no neon syntax colors, stay in the palette
- Max content width about 760px, generous line height, 16px side padding on phones
- Charts: inline SVG or Chart.js (pinned version from cdnjs), colors taken from the palette, labeled directly, no decoration
- Interactive: sticky TOC with anchors, collapsible details, clickable workflow nodes. No animation for its own sake.
- Language: the user's language (Polish by default)

## Signature

Every report ends with the same footer: the logo from `assets/logo.svg` (next to this file), then `Report` and the date.

- Read `assets/logo.svg` and paste its `<svg>` inline in the footer, so the report stays self-contained. Add `class="logo"`.
- The SVG uses `currentColor`. Style it with `.logo{height:84px;width:auto;color:var(--accent)}` so it follows light and dark mode.
- This skill is general: never tie the report to Spot On Shot unless the content is about it.

## Delivery

Write one self-contained `.html` file (inline CSS and JS, only the font and chart library loaded from a CDN). Publish it as an artifact when the Artifact tool is available, otherwise send the file. One line in the reply says what the report is. Do not paste the report into the chat.

## Check before delivering

- Every code snippet and number matches the source
- TOC links all work
- Readable in both light and dark mode and at phone width
- Nothing in the report can be cut without losing a fact
- Detail level and what was omitted are stated at the top

## Gotchas

(Add here each time a report goes wrong. Start empty.)