# AI from Scratch: from zero to hero

> A second course, **AI Architect: from Zero to Hero** (architecture patterns, then Java and Spring AI), lives in [architect/](architect/README.md).

A university-level course that explains artificial intelligence from the ground up, with clear lessons and illustrations. Each module is delivered as a PDF.

## Modules

| # | Module | PDF |
|---|--------|-----|
| 1 | What Is Artificial Intelligence? | [dist/Module-01-What-is-AI.pdf](dist/Module-01-What-is-AI.pdf) |
| 2 | The Maths You Really Need | [dist/Module-02-The-Maths-You-Need.pdf](dist/Module-02-The-Maths-You-Need.pdf) |
| 3 | Data: The Fuel of AI | [dist/Module-03-Data.pdf](dist/Module-03-Data.pdf) |
| 4 | Your First Models | [dist/Module-04-Your-First-Models.pdf](dist/Module-04-Your-First-Models.pdf) |
| 5 | How Machines Learn | [dist/Module-05-How-Machines-Learn.pdf](dist/Module-05-How-Machines-Learn.pdf) |
| 6 | The Classic ML Toolbox | [dist/Module-06-Classic-ML-Toolbox.pdf](dist/Module-06-Classic-ML-Toolbox.pdf) |
| 7 | Neural Networks | [dist/Module-07-Neural-Networks.pdf](dist/Module-07-Neural-Networks.pdf) |
| 8 | Seeing and Hearing | [dist/Module-08-Seeing-and-Hearing.pdf](dist/Module-08-Seeing-and-Hearing.pdf) |
| 9 | Language and Sequences | [dist/Module-09-Language-and-Sequences.pdf](dist/Module-09-Language-and-Sequences.pdf) |
| 10 | Large Language Models | [dist/Module-10-Large-Language-Models.pdf](dist/Module-10-Large-Language-Models.pdf) |
| 11 | Agents and Reinforcement Learning | [dist/Module-11-Agents-and-RL.pdf](dist/Module-11-Agents-and-RL.pdf) |
| 12 | Responsible AI and Your Project | [dist/Module-12-Responsible-AI-and-Your-Project.pdf](dist/Module-12-Responsible-AI-and-Your-Project.pdf) |

The whole course in one PDF (259 pages, with a bookmark per module): [dist/AI-from-Scratch-Complete-Course.pdf](dist/AI-from-Scratch-Complete-Course.pdf). Rebuild it with `python build/combine-pdf.py`.

The full 12-module roadmap is on page 2 of Module 1.

## Layout

- `modules/<nn>-<slug>/` holds each module's source as HTML, with inline SVG illustrations.
- `assets/course.css` is the shared print style (A4, lesson boxes, figures, tables).
- `build/build-pdf.js` renders a module to PDF with headless Chromium (Playwright).
- `dist/` holds the built PDFs.

## Build a PDF

Requires Node.js, Playwright with Chromium, the Inter font, and `pdfunite` (poppler-utils).

Modules 2 to 12 have plotted figures computed by a script (`build/gen-module-0N-figures.py`), so their HTML is generated from `module-0N.src.html` first. For example:

```sh
python3 build/gen-module-02-figures.py modules/02-maths/module-02.src.html modules/02-maths/module-02.html
node build/build-pdf.js modules/02-maths/module-02.html dist/Module-02-The-Maths-You-Need.pdf
```

Module 1:

```sh
node build/build-pdf.js modules/01-what-is-ai/module-01.html dist/Module-01-What-is-AI.pdf
```
