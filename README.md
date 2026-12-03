# Crosspaulin Website and Export Brochure

A product website and an 8-page A4 export brochure for **Crosspaulin™**, a cross-laminated multilayer tarpaulin (a product of PANKAJ®). The publisher is **Grace Ferro Exports Pvt Ltd**, the product's distributor and exporter.
Both are static HTML/CSS. The brochure is printed to PDF with headless Chrome.

**Website:** `index.html` (home page), `brochure/` (the brochure page, with a PDF download) and `privacy/` (the privacy policy). Open `index.html` in a browser to preview.
**PDF:** `output/crosspaulin-export-brochure.pdf`

## Layout

| Path | What it is |
|---|---|
| `index.html`, `site.css` | Website home page. Shares fonts, images and SVGs with the brochure via `brochure/assets/` |
| `privacy/index.html` | Website privacy policy. Uses `site.css`. If the site adds a form, analytics or cookies, or moves host, update this page and its date |
| `brochure/index.html`, `brochure/styles.css` | Brochure source and the website's brochure page, one `<section class="page">` per A4 page. The site bar at the top is screen-only |
| `brochure/assets/` | Images, logos, fonts and generated SVGs used by the brochure |
| `brochure/tools/` | `build.py` (sizes table + SVG inlining, for both pages), `render.sh` (PDF + page PNGs for any brochure folder), `package-site.sh` (assembles the public website in `_site/`), `gen_image.py` (Gemini images) |
| `brochure/sources.md` | Where every number and claim in the brochure comes from |
| `brochure/review/` | Design review reports and page snapshots |
| `kb/` | Knowledge base: specs, standards, terms, brand, open questions. Purity pages are `kb/purity-*.md`, Micropaulin pages `kb/micropaulin-*.md`. Start at `kb/INDEX.md` |
| `docs/` | Source documents: manufacturer information sheet, ISO certificate, old brochure, packing list |
| `images/` | Original owner-supplied photos |
| `purity/` | Purity PVC tarpaulin brochure (6 pages): `index.html`, `styles.css`, `assets/`, `tools/build.py`, `sources.md`, `review/` |
| `micropaulin/` | Micropaulin™ multilayer tarpaulin brochure (5 pages), same structure as `purity/`. Originals are in `docs/micropaulin/` and `images/micropaulin/` |
| `output/` | The rendered PDFs |

## Generating the PDF (instructions for an agent)

### 1. Prerequisites
- `python3`
- `pdfinfo` and `pdftoppm` (poppler-utils: `sudo apt install poppler-utils`)
- Chromium. `render.sh` uses Playwright's cached build at `~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome`. If that is missing, run `npx playwright install chromium`, or set `CHROME=/path/to/chrome`.

### 2. Make the content changes
- Edit text and layout in `brochure/index.html` and `brochure/styles.css`.
- Edit cut sizes and pack quantities in `docs/packinglist.html`. Do not edit the table between `<!--SIZES:start-->` and `<!--SIZES:end-->`; it is regenerated.
- Do not edit inlined SVG between `<!--SVG:path-->` and `<!--/SVG-->`. Edit the SVG file under `brochure/assets/` instead.
- When a fact changes, update the matching `kb/` page and `brochure/sources.md` too. Then run `python3 kb/build_index.py`.

### 3. Render
```bash
brochure/tools/render.sh
```
This runs `build.py` and prints the PDF to `output/crosspaulin-export-brochure.pdf`. It also writes 60 dpi page PNGs to `brochure/review/pages/`.

### 4. Verify (do not skip)
1. The `pdfinfo` output printed by `render.sh` shows **8 pages**, **A4 (≈595 × 842 pt)**, and a file size under **10 MB**.
2. Render each page large enough to read, then look at every page:
   ```bash
   pdftoppm -r 80 -png output/crosspaulin-export-brochure.pdf /tmp/page
   ```
   Check that no text is clipped or hidden under the contact band on page 8, and that no table runs into a page footer. Also check that no page spills onto an extra page.
3. Check that the brochure contains no `[TBC]` marker unless one is intended: `grep -n TBC brochure/index.html`.
4. Check for leaks. This must return nothing: `grep -niE "malson|CM/L|IN122639|₹|/kg" brochure/index.html index.html`.

### 5. Report
Report the PDF path, the page count and file size, and what changed. Do not publish, upload or send the PDF anywhere unless the owner asks.

## Content rules
- **Never invent** specs, certifications, MOQ, prices or lead times. Every value must be traceable in `brochure/sources.md`. Mark unknown values `[TBC]`.
- **Manufacturer disclosure:** in the brochure, say "Crosspaulin™ by PANKAJ®", "BIS-licensed under IS 14611:2024" and "ISO 9001:2015 certified plant". Do not name the manufacturer's legal entity or print the licence or certificate numbers (see `kb/manufacturer.md`).
- **Internal terms** in `kb/export-terms.md` (manufacturer prices, the 30-day factory lead time, payment terms) never appear in buyer-facing material.
- Keep ™ on Crosspaulin and ® on PANKAJ. Never redraw or recolour logos. Grace Ferro is the exporter, not the manufacturer.
- Use international English, with metric units first and imperial in brackets.
- `images/` and `docs/` are originals: never modify them. Copy what you need into `brochure/assets/`.
- Open questions for the owner are in `kb/open-questions.md`.

## Publishing the website

The website copy matches the brochure. When you change a fact, change it in both `index.html` and `brochure/index.html`. The sizes table and inlined SVGs are filled in both by `build.py`.

```bash
brochure/tools/render.sh          # rebuild the PDF first, so the download is current
brochure/tools/package-site.sh    # writes _site/ and fails if internal details leak
```

Deploy **only `_site/`** to a static host. Never serve the repository root: `kb/`, `docs/` and `brochure/sources.md` contain manufacturer details and internal prices.

## Purity PVC tarpaulin brochure

A second, 6-page A4 brochure for **Purity PVC Tarpaulin** (double-side PVC-coated, 400–760 GSM, rolls and sheets). Grace Ferro is the exporter. The spec is in `TODO.html`.

```bash
brochure/tools/render.sh purity purity-pvc-tarpaulin-brochure.pdf   # -> output/purity-pvc-tarpaulin-brochure.pdf
```
- Grades, roll size and sheet sizes live in `purity/tools/build.py`. It generates the grade cards, the roll table and the sheet table (with calculated weights) between `<!--GRADES-->`, `<!--ROLL-->` and `<!--SHEETS-->` markers. Do not edit those blocks by hand.
- **`docs/purity/price-list-internal.png` is internal.** No price, rate, GST or ₹ may appear in `purity/`. CI (`.github/workflows/purity.yml`) fails if one does, and also if Crosspaulin's terms (24 MT, 35–40 days, IS 14611, its HS code) appear.
- Every claim is listed in `purity/sources.md`; unknowns are in `kb/purity-open-questions.md`. The design is deliberately distinct from Crosspaulin (graphite and yellow, Barlow Condensed headings; see `kb/purity-brand.md`). The palette is a placeholder until the Purity logo arrives.
- The Purity brochure is not part of the crosspaulin.com website or `package-site.sh`.

## Micropaulin brochure

A third, 5-page A4 brochure for **Micropaulin™**, a multilayer laminated polyethylene tarpaulin, also "a product of PANKAJ®". Grace Ferro is the exporter.

```bash
brochure/tools/render.sh micropaulin micropaulin-multilayer-tarpaulin-brochure.pdf   # -> output/micropaulin-multilayer-tarpaulin-brochure.pdf
```
- The test data on pages 1 and 3 comes from the manufacturer's Certificate of Analysis for 200 GSM (`docs/micropaulin/`). That file is on the manufacturer's letterhead: never publish it.
- The same disclosure rule as Crosspaulin applies: never name the manufacturer. The source listing photos in `images/micropaulin/` have the manufacturer's website and phone number baked in, so use only crops without them. CI (`.github/workflows/micropaulin.yml`) fails on those, and on Crosspaulin-only terms or an IS 14611/BIS claim (Micropaulin's MD tensile is below the IS 14611 minimum).
- Grades and the 25 sheet sizes live in `micropaulin/tools/build.py`, which generates the grade cards and the size table (with calculated weights) between `<!--GRADES-->` and `<!--SIZES-->` markers. Do not edit those blocks by hand.
- **`docs/micropaulin/price-list-internal.png` is internal.** No price, rate or ₹ may appear in `micropaulin/`; CI fails if one does.
- MOQ, lead time and roll dimensions are unknown and are not printed; see `kb/micropaulin-open-questions.md`. Every claim is listed in `micropaulin/sources.md`. Design notes are in `kb/micropaulin-brand.md`.
- The Micropaulin brochure is not part of the crosspaulin.com website or `package-site.sh`.

## Ponni rice price list

Two 1-page A4 price lists in `nonbasmatirice/`, sharing `styles.css`: `index.html` (five Ponni varieties) and `rawrice.html` (Raw Sona Masoori and white raw rice). Grace Ferro is the supplier.

- Printed prices are the mill's price + ₹1/kg (owner's rule, 2026-11-27). `nonbasmatirice/supplierprice.jpeg` and `rawrice.jpeg` are the mill's internal cost sheets: never publish them, and never name the mill in the price lists.
- Render with Chrome to `output/ponni-rice-price-list.pdf` and `output/raw-rice-price-list.pdf` (there is no `tools/build.py`, so `render.sh` does not apply). Sources are in `nonbasmatirice/sources.md`.
