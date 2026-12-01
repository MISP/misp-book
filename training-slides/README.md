# MISP Book training slides

These short modules follow chapters in the MISP User Guide. Each topic has a
classroom deck and a trainer edition with presenter notes on the right.

| Topic | Lesson | Material |
|---|---|---|
| MISP community history | 20–25 minutes, including a pair discussion. Trace how MISP grew from a prototype into a community and standards ecosystem. No MISP instance is needed. | [Slides](history/misp-history.pdf) · [Trainer PDF](history/misp-history-trainer.pdf) · [LaTeX source](history/slide.tex) · [Book chapter](../history/index.qmd) |

## Build the history deck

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

If you already have `misp-training` checked out elsewhere, use its absolute
`themes/` path in `TEXINPUTS`. Run these commands from `misp-book`.

```bash
export TEXINPUTS="$PWD/../misp-training/themes:${TEXINPUTS:-}:"
cd training-slides/history
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=../build/history slide.tex trainer.tex
```

The compiled PDFs are in `training-slides/build/history/`. `slide.pdf` is for
projection. `trainer.pdf` includes the same slides with timings, questions,
and discussion cues. Use the trainer version as a private reference or in a
presenter display that understands Beamer's side-by-side pages.

After reviewing both PDFs, copy them into the topic directory with their
download filenames. Run these commands from `training-slides/history`.

```bash
cp ../build/history/slide.pdf misp-history.pdf
cp ../build/history/trainer.pdf misp-history-trainer.pdf
```

## Add a topic

Create a directory under `training-slides/` named after the corresponding book
chapter. Use `slide.tex` for the shared Beamer source, with `\note{}` entries
next to their frames, and `trainer.tex` to enable the note layout. Use the
history commands with the topic name in the output path. Update the two PDFs
in the topic directory and add a catalog entry with the duration, prerequisites,
and chapter link.

The decks adapt the [MISP Training Beamer template](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/themes/misp-template.tex).
The upstream [theme and attribution notes](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/themes/README.md#assets-and-attribution)
cover the GPL-3.0-or-later theme code and the MISP Project's CC-BY logo.
Deck content follows the book's dual license described in the [repository README](../README.md#contributing).
