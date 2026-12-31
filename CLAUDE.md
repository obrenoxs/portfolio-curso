# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Unofficial study project: a single-page portfolio of Rodrigo Macedo's Udemy courses. Page content, code comments, script output and docs are in Brazilian Portuguese.

Plain HTML, CSS and JavaScript with no dependencies, linter or tests. Not a Git repository.

## Commands

```powershell
python gerar_pagina.py     # rebuild index.html from cursos.json and professor.json
start index.html           # open the page in the browser
python baixar_imagens.py   # download images from both JSON files into imagens/
```

Both scripts use only the standard library.

## Architecture

- `cursos.json` is the source of truth for the courses and `professor.json` for the instructor (profile, stats, links, photo and banner). The `instrutor` block in `cursos.json` is not used by the page. `*_arquivo` fields are relative image paths.
- `baixar_imagens.py` skips course covers already on disk but downloads the instructor images on every run.
- `gerar_pagina.py` holds the HTML template and writes `index.html`. **Never edit `index.html` by hand**: change the template or the data and regenerate.
- The JSON has no category field: `CATEGORIAS` in `gerar_pagina.py` maps categories to each course's `ordem`. Generation fails if a course is unmapped; if `ordem` values are renumbered, review the mapping, since that would not fail.
- All cards are static HTML, so the page works from `file://`. `script.js` only shows and hides them (search and category filter), reading `data-categoria` and `data-termos` from each card. The controls stay hidden without JavaScript.

`layouts/` holds the design mockups and screenshots; the site does not use it. The chosen design is layout A.

## Working agreements (from PLANEJAMENTO.md)

- Advance one phase at a time and update `PLANEJAMENTO.md` at the end of each.
- Ratings, student counts and testimonials go on the page only if they are real.
- Using the instructor's name, photo or course covers requires authorization before the site is published.
