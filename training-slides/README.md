# MISP Book training slides

These short modules accompany the MISP User Guide for the **MISP 3.0 series**.
Slides use a **16:9** aspect ratio. Each topic has a classroom deck and a
trainer edition with presenter notes to the right of each slide.

| Topic | Lesson | Material |
|---|---|---|
| MISP community history | 20–25 minutes. Trace MISP's origins in the response to targeted attacks and see how community input, project governance, and open standards shape it. No MISP instance is needed. | [Slides](history/misp-history.pdf) · [Trainer PDF](history/misp-history-trainer.pdf) · [LaTeX source](history/slide.tex) · [Book chapter](../history/index.qmd) |
| MISP data model | 40–45 minutes. Follow a fictional phishing report from its first observations through assessment, publication, and synchronization. No MISP instance is needed. | [Slides](data-model/misp-data-model.pdf) · [Trainer PDF](data-model/misp-data-model-trainer.pdf) · [LaTeX source](data-model/slide.tex) · [Data Model Overview](../data-model/index.qmd) · [General Concepts](../general-concepts/index.qmd) |
| Using the System | 40–45 minutes. Create, populate, review, and publish an event using the book's fictional sign-in report. Present from the screenshots or demonstrate on a training instance. | [Slides](using-the-system/misp-using-the-system.pdf) · [Trainer PDF](using-the-system/misp-using-the-system-trainer.pdf) · [LaTeX source](using-the-system/slide.tex) · [Book chapter](../using-the-system/index.qmd) |

The data model and Using the System decks adapt the book's diagrams and reuse
screenshots of its MISP 3.0 training fixtures. Slide footnotes identify the
original chapters, where you can see full screenshots and capture details.

## Build all decks

Install TeX Live with `latexmk`, pdfLaTeX, Beamer, TikZ, `adjustbox`, Fira Sans,
and Fira Mono. On Debian, the relevant packages are `latexmk`,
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

All decks go into `training-slides/build/pdf/`. Each topic directory supplies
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
directory and add a catalog entry with the duration, prerequisites, and chapter
link.

The decks adapt the [MISP Training Beamer template](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/themes/misp-template.tex).
The upstream [theme and attribution notes](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/themes/README.md#assets-and-attribution)
cover the GPL-3.0-or-later theme code and the MISP Project's CC-BY logo.
Deck content follows the book's dual license described in the [repository README](../README.md#contributing).
