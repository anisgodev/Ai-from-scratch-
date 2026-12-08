# AI from Scratch: from zero to hero

A university-level course that explains artificial intelligence from the ground up, with clear lessons and illustrations. Each module is delivered as a PDF.

## Modules

| # | Module | PDF |
|---|--------|-----|
| 1 | What Is Artificial Intelligence? | [dist/Module-01-What-is-AI.pdf](dist/Module-01-What-is-AI.pdf) |

The full 12-module roadmap is on page 2 of Module 1.

## Layout

- `modules/<nn>-<slug>/` holds each module's source as HTML, with inline SVG illustrations.
- `assets/course.css` is the shared print style (A4, lesson boxes, figures, tables).
- `build/build-pdf.js` renders a module to PDF with headless Chromium (Playwright).
- `dist/` holds the built PDFs.

## Build a PDF

Requires Node.js, Playwright with Chromium, the Inter font, and `pdfunite` (poppler-utils).

```sh
node build/build-pdf.js modules/01-what-is-ai/module-01.html dist/Module-01-What-is-AI.pdf
```
