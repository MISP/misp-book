# MISP Book training slides

These short modules accompany the MISP User Guide for the **MISP 3.0 series**.
For live exercises, use an isolated instance running the [stable MISP `3.0` branch](https://github.com/MISP/MISP/tree/3.0).
Slides use a **16:9** aspect ratio. Each topic has a classroom deck and a
trainer edition with presenter notes to the right of each slide.

Browse the [Training Materials appendix](https://www.circl.lu/doc/misp/training-materials/) for classroom and trainer PDFs by topic. The [English and French cheat sheets](cheatsheets/README.md) are A4 landscape handouts that use the same MISP visual identity.

The data model and Using the System decks adapt the book's diagrams and reuse
screenshots of its MISP 3.0 training fixtures. Slide footnotes identify the
original chapters, where you can see full screenshots and capture details.

## Build slides and cheat sheets

Install TeX Live with `latexmk`, pdfLaTeX, Beamer, TikZ, `adjustbox`, Fira Sans,
Fira Mono, and Font Awesome 5. On Debian, the relevant packages are `latexmk`,
`texlive-latex-recommended`, `texlive-latex-extra`, `texlive-pictures`, and
`texlive-fonts-extra`.

From the root of your `misp-book` checkout, place a copy of the MISP Training
theme next to the repository. The commit below is the version used for the
included PDFs.

```bash
git clone --filter=blob:none --sparse https://github.com/MISP/misp-training.git ../misp-training
git -C ../misp-training sparse-checkout set themes
git -C ../misp-training checkout --detach b93884a7e2cefbeebdee0521e19638bca6962ed2
```

Run the build from the root of `misp-book`.

```bash
./training-slides/build.sh
```

If `misp-training` is checked out elsewhere, set `MISP_TRAINING_THEMES` to its
`themes/` directory when running the script.

```bash
MISP_TRAINING_THEMES=/path/to/misp-training/themes ./training-slides/build.sh
```

All decks and cheat sheets go into `training-slides/build/pdf/`. Each topic directory supplies
the name. For `history`, `misp-history.pdf` is for projection and
`misp-history-trainer.pdf` adds timings, questions, and discussion cues. Use
the trainer edition as a reference or on a presenter display that understands
Beamer's side-by-side pages. The script refreshes the generated PDF collection
after every successful build.

To update the catalog's downloadable history PDFs after reviewing the build,
run these commands from the root of `misp-book`.

```bash
cp training-slides/build/pdf/misp-history{,-trainer}.pdf training-slides/history/
```

## Add a topic

Create a directory under `training-slides/` named after the corresponding book
chapter. Start `slide.tex` with `\documentclass{misp-book-slides}` to inherit
the 16:9 default. Add `\note{}` entries next to their frames and use
`trainer.tex` to enable the note layout. The build script picks up the new
directory automatically. Update the two downloadable PDFs in the topic
directory and add an entry to the [Training Materials appendix](../training-materials/index.qmd)
with the duration, prerequisites, chapter links, and both PDFs.

The decks adapt the [MISP Training Beamer template](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/themes/misp-template.tex).
The upstream [theme and attribution notes](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/themes/README.md#assets-and-attribution)
cover the GPL-3.0-or-later theme code and the MISP Project's CC-BY logo.
Deck content follows the book's dual license described in the [repository README](../README.md#contributing).
