const { readFile } = require('node:fs/promises');
const { join } = require('node:path');
const { chromium } = require('playwright');

const source = join(__dirname, '../../sharing/figures');
const destination = join(__dirname, 'figures');
const topologies = ['direct', 'hub', 'distributed', 'federated', 'exchange'];

async function exportTopologies() {
    const browser = await chromium.launch();
    try {
        const page = await browser.newPage();
        for (const topology of topologies) {
            const filename = `sync-topology-${topology}`;
            const svg = await readFile(join(source, `${filename}.svg`), 'utf8');
            await page.setContent(`<!doctype html>
                <meta charset="utf-8">
                <style>
                    @page { margin: 0; }
                    body { margin: 0; print-color-adjust: exact; }
                    svg { display: block; }
                </style>
                ${svg}`);
            const { width, height } = await page.locator('svg').first().boundingBox();
            await page.pdf({
                path: join(destination, `${filename}.pdf`),
                width: `${Math.ceil(width)}px`,
                height: `${Math.ceil(height)}px`,
                printBackground: true,
            });
        }
    } finally {
        await browser.close();
    }
}

exportTopologies().catch((error) => {
    console.error(error);
    process.exitCode = 1;
});
