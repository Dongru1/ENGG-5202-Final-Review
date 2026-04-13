# ENGG 5202 Final Review

This repository contains study material, cleaned lecture notes, extracted lecture text, and final-exam preparation deliverables for ENGG 5202 Pattern Recognition.

The project is organized around two main outputs:

- comprehensive review notes in LaTeX
- compact final-exam cheatsheets and question banks under `final/`

## Repository Overview

This repo currently includes:

- a comprehensive final review document in `main.tex`
- a midterm cheatsheet and midterm reference material in `midterm/`
- cleaned lecture notes in `reformated_lecture/`
- final-exam cheatsheets and question banks in `final/`

## Directory Structure

```text
.
├── main.tex
├── bullet.tex
├── lectures/
├── reformated_lecture/
├── midterm/
│   ├── midterm_cheatsheet.tex
│   └── midterm_solution.md
├── final/
│   ├── final_cheatsheet_L2-L13.tex
│   ├── final_cheatsheet_L7-L13.tex
│   ├── final_question_bank_L2-L13.tex
│   ├── final_question_bank_L7-L13.tex
│   ├── modules/
│   └── question_modules/
```

## Main Deliverables

### Comprehensive Review

- `main.tex`: full review notes covering the course material in a conventional document format
- `bullet.tex`: additional compact notes / bullet-style material

### Midterm Material

- `midterm/midterm_cheatsheet.tex`: midterm cheatsheet
- `midterm/midterm_solution.md`: reference for question style and worked solutions

### Final Material

- `final/final_cheatsheet_L2-L13.tex`: final cheatsheet covering Lectures 2-13
- `final/final_cheatsheet_L7-L13.tex`: calculation-focused cheatsheet for Lectures 7-13
- `final/final_question_bank_L2-L13.tex`: full final question bank
- `final/final_question_bank_L7-L13.tex`: calculation-focused question bank

Compiled PDFs are written alongside their `.tex` sources in `final/`.

## How Content Is Managed

### Cheatsheets

The cheatsheets use the same modular structure throughout:

- master files live in `final/`
- lecture content lives in `final/modules/*.tex`
- each master cheatsheet uses `\input{modules/...}` to assemble the final document

Edit these files when you want to change cheatsheet content:

- `final/modules/cheat_L2.tex`
- `final/modules/cheat_L3.tex`
- `final/modules/cheat_L4.tex`
- `final/modules/cheat_L5.tex`
- `final/modules/cheat_L7.tex`
- `final/modules/cheat_L8.tex`
- `final/modules/cheat_L9.tex`
- `final/modules/cheat_L10.tex`
- `final/modules/cheat_L11.tex`
- `final/modules/cheat_L13.tex`

### Question Banks

The question banks now follow the same modular idea as the cheatsheets:

- master files live in `final/`
- lecture-level TeX modules live in `final/question_modules/*.tex`
- each master question bank uses `\input{question_modules/...}`

Current question-bank workflow:

- `final/question_modules/*.tex` is the authoritative question-bank content
- `final/final_question_bank_*.tex` assembles those lecture modules via `\input`
- `final/question_modules/*.md` may still exist as drafting material, but the TeX modules are the maintained build source

## Requirements

### LaTeX

You need a LaTeX environment with at least:

- `pdflatex`
- `latexmk`
- standard packages used by the documents

TeX Live is the expected setup in this repo.

## Common Commands

### Build the Main Review

```bash
latexmk -pdf -interaction=nonstopmode main.tex
```

### Build Final Cheatsheets

```bash
cd final
latexmk -pdf -interaction=nonstopmode final_cheatsheet_L7-L13.tex
latexmk -pdf -interaction=nonstopmode final_cheatsheet_L2-L13.tex
```

### Build Final Question Banks

```bash
cd final
latexmk -pdf -interaction=nonstopmode final_question_bank_L7-L13.tex
latexmk -pdf -interaction=nonstopmode final_question_bank_L2-L13.tex
```

## Notes

- The repository contains generated LaTeX build artifacts such as `.aux`, `.log`, `.fdb_latexmk`, and compiled PDFs.
- Edit `final/question_modules/*.tex` directly when maintaining the question banks.
