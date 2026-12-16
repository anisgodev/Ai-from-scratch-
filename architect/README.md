# AI Architect: from Zero to Hero

The second course of this repository. It teaches AI architecture in two parts, one PDF per module:

- **Part 1 · Think like an AI architect** (Modules 1–8): building blocks, design patterns and reference architectures, with diagrams and real case studies.
- **Part 2 · Build it** (Modules 9–15): a hands-on tutorial in Java 21, Spring Boot 4.2 and Spring AI 2.1 that implements the patterns in one growing project, the Orbitel HelpDesk Copilot.

| # | Module | PDF |
|---|--------|-----|
| 1 | The AI Architect and the Anatomy of an AI System | [dist/Architect-Module-01-The-AI-Architect.pdf](dist/Architect-Module-01-The-AI-Architect.pdf) |
| 2 | Model Integration Patterns | [dist/Architect-Module-02-Model-Integration-Patterns.pdf](dist/Architect-Module-02-Model-Integration-Patterns.pdf) |

## Layout

- `modules/<nn>-<slug>/` holds each module's HTML source; `{{PLACEHOLDERS}}` are filled with SVG figures by `build/gen-module-NN-figures.py`.
- `assets/architect.css` imports the shared print style `../assets/course.css` and changes the cover colours.
- `projects/` holds the Spring AI projects of Part 2. Each one builds and tests with `mvn test` (no model or API key needed for the tests).
- `dist/` holds the built PDFs.

## Build a module PDF

```sh
python3 architect/build/gen-module-01-figures.py architect/modules/01-the-ai-architect/module-01.src.html architect/modules/01-the-ai-architect/module-01.html
node build/build-pdf.js architect/modules/01-the-ai-architect/module-01.html architect/dist/Architect-Module-01-The-AI-Architect.pdf
```
