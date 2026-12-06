# Synchronization and Sharing

This deck begins with a 20-minute exercise you can teach on its own. The full workshop takes 90–95 minutes. Allow 18 minutes for the topology diagrams and the exercises on onward distribution and delivery. A closing 10-minute section compares basic and advanced deployment architectures.

The deck uses vector PDF copies of the [book's topology diagrams](../../sharing/index.qmd#sync-topologies). When a topology changes, update the corresponding Mermaid source and SVG in [`sharing/figures`](../../sharing/figures/). Use Playwright's Chromium to export the SVGs with their styles and labels intact. Run these commands from the repository root.

```sh
export_dir=$(mktemp -d)
npm install --prefix "$export_dir" playwright
"$export_dir/node_modules/.bin/playwright" install chromium
NODE_PATH="$export_dir/node_modules" node training-slides/synchronization-sharing/export-topologies.cjs
```

The regular slide build uses these PDFs directly. Follow the [shared build instructions](../README.md) to rebuild the classroom and trainer editions.

The deployment architecture diagrams are TikZ sources in [`figures/deployment-basic.tex`](figures/deployment-basic.tex) and [`figures/deployment-advanced.tex`](figures/deployment-advanced.tex). Edit them directly; they have no book counterpart to export.
