# Adding a Shelf or Project

> **TL;DR:** New function → new shelf. New build → new project. Copy the template, keep the headings, link it from the index.

## 📚 New shelf

1. Pick the layer: `shelves/fabric/` or `shelves/estate/`.
2. Take the next number: `NN-short-function-name/`.
3. Copy any existing shelf `README.md`; keep the section headings.
4. Add one row to the root [README](../../README.md) index.
5. Run the scanner before publishing (see export workflow).

## 🗂️ New project

1. Copy `projects/_template/` to `projects/<slug>/`.
2. Name the shelves it sits on; link, do not duplicate shelf literature.
3. State status, audience, and what "done" means on the first screen.

## 🛑 Anti-patterns

- A folder per host, vendor, or incident.
- Real names, addresses, or account detail "just as an example" — invent synthetic ones.
- A shelf with one paragraph and no failure modes. Merge it into its neighbor instead.
