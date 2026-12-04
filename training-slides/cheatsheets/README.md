# MISP 3.0 cheat sheets

The [English](misp-cheatsheet-en.pdf) and [French](misp-cheatsheet-fr.pdf) PDFs are five-page A4 landscape handouts. They cover daily work in MISP, distribution and synchronization, how to choose a data model for a particular task, and API and administration tasks. The French edition keeps the English interface labels so learners can find the controls shown in the MISP Book screenshots.

Build both PDFs with [the training build](../README.md#build-slides-and-cheat-sheets). The script puts `misp-cheatsheet-en.pdf` and `misp-cheatsheet-fr.pdf` in `training-slides/build/pdf/`. After visual review, copy the new PDFs into this directory to update the [Training Materials appendix](../../training-materials/index.qmd#training-cheatsheets).

```bash
cp training-slides/build/pdf/misp-cheatsheet-{en,fr}.pdf training-slides/cheatsheets/
```

These handouts adapt the MISP Project's [original training cheat sheets](https://github.com/MISP/misp-training/tree/b93884a7e2cefbeebdee0521e19638bca6962ed2/cheatsheets), including the concepts, data model, and user and administrator references. The example event and synchronization diagrams are redrawn for the print layout. Interface labels, shortcuts, and API and CLI guidance follow the MISP Book's MISP 3.0 reference at [core commit `99ebee729`](https://github.com/MISP/MISP/commit/99ebee729702c560528f9788953719bda68aa1c1).

The [upstream training license and attribution](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/README.md#license-attribution-and-funding) cover the original content. Use the book's AGPLv3 or CC-BY-SA 4.0 terms for these adaptations. The [MISP visual identity and logo attribution](https://github.com/MISP/misp-training/blob/b93884a7e2cefbeebdee0521e19638bca6962ed2/themes/README.md#assets-and-attribution) apply to the shared visual elements.
