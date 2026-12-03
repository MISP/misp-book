#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob

slides_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
theme_dir=${MISP_TRAINING_THEMES:-"$slides_dir/../../misp-training/themes"}
if [[ ! -f "$theme_dir/beamerthememisp.sty" ]]; then
    printf 'MISP Training theme missing at %s. See training-slides/README.md.\n' "$theme_dir" >&2
    exit 1
fi
theme_dir=$(cd -- "$theme_dir" && pwd -P)
export TEXINPUTS="$slides_dir:$theme_dir:${TEXINPUTS:-}:"

decks=("$slides_dir"/*/slide.tex)
if ((${#decks[@]} == 0)); then
    printf 'No topic decks found in %s.\n' "$slides_dir" >&2
    exit 1
fi

build_dir="$slides_dir/build"
pdf_dir="$build_dir/pdf"
staging_dir="$build_dir/.building"
mkdir -p -- "$build_dir"
# Reserve the shared build directory and stage PDFs before publishing them.
if ! mkdir -- "$staging_dir"; then
    printf 'Could not reserve %s for this build.\n' "$staging_dir" >&2
    exit 1
fi
trap 'rm -rf -- "$staging_dir"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

for deck in "${decks[@]}"; do
    topic_dir=${deck%/*}
    topic=${topic_dir##*/}
    latex_dir="$build_dir/latex/$topic"
    slide_name="misp-$topic.pdf"
    trainer_name="misp-$topic-trainer.pdf"
    if [[ -e "$staging_dir/$slide_name" || -e "$staging_dir/$trainer_name" ]]; then
        printf 'The PDF names for topic %s overlap with another topic.\n' "$topic" >&2
        exit 1
    fi

    printf 'Building %s\n' "$topic"
    (
        cd -- "$topic_dir"
        latexmk -pdf -interaction=nonstopmode -halt-on-error \
            -outdir="$latex_dir" slide.tex trainer.tex
    )
    cp -- "$latex_dir/slide.pdf" "$staging_dir/$slide_name"
    cp -- "$latex_dir/trainer.pdf" "$staging_dir/$trainer_name"
done

cheatsheets_dir="$slides_dir/cheatsheets"
cheatsheets=("$cheatsheets_dir"/misp-cheatsheet-*.tex)
if ((${#cheatsheets[@]})); then
    latex_dir="$build_dir/latex/cheatsheets"
    (
        cd -- "$cheatsheets_dir"
        latexmk -pdf -interaction=nonstopmode -halt-on-error \
            -outdir="$latex_dir" "${cheatsheets[@]##*/}"
    )
    for sheet in "${cheatsheets[@]##*/}"; do
        sheet_name="${sheet%.tex}.pdf"
        if [[ -e "$staging_dir/$sheet_name" ]]; then
            printf 'The cheat sheet %s overlaps with another training PDF.\n' "$sheet_name" >&2
            exit 1
        fi
        cp -- "$latex_dir/$sheet_name" "$staging_dir/$sheet_name"
    done
fi

mkdir -p -- "$pdf_dir"
# Retire old exports only after the current collection has compiled.
for previous in "$pdf_dir"/misp-*.pdf; do
    if [[ ! -e "$staging_dir/${previous##*/}" ]]; then
        rm -- "$previous"
    fi
done
mv -f -- "$staging_dir"/*.pdf "$pdf_dir/"
printf 'Slides, trainer editions, and cheat sheets are in %s\n' "$pdf_dir"
