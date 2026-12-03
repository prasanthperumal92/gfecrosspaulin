#!/usr/bin/env bash
# Assemble the public website in _site/: home page, brochure page, PDF, blog and privacy policy only.
# kb/, docs/, review files and sources.md hold internal details and must never be published.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="$ROOT/_site"
python3 "$ROOT/brochure/tools/build.py"
# Clear the previous build but keep .vercel/ (the Vercel project link)
mkdir -p "$OUT"
find "$OUT" -mindepth 1 -maxdepth 1 ! -name .vercel -exec rm -rf {} +
mkdir -p "$OUT/brochure" "$OUT/output" "$OUT/privacy" "$OUT/blog"
cp "$ROOT/index.html" "$ROOT/site.css" "$OUT/"
cp "$ROOT/privacy/index.html" "$OUT/privacy/"
cp -r "$ROOT/blog/." "$OUT/blog/"
cp "$ROOT/brochure/index.html" "$ROOT/brochure/styles.css" "$OUT/brochure/"
cp -r "$ROOT/brochure/assets" "$OUT/brochure/"
rm -f "$OUT/brochure/assets/generated/prompts.md"
cp "$ROOT/output/crosspaulin-export-brochure.pdf" "$OUT/output/"

# sitemap.xml and robots.txt for search engines; lastmod comes from each page's last commit
SITE_URL="${SITE_URL:-https://www.crosspaulin.com/}"
lastmod() { local d; d="$(git -C "$ROOT" log -1 --format=%cs -- "$@" 2>/dev/null)"; echo "${d:-$(date -u +%F)}"; }
{
  echo '<?xml version="1.0" encoding="UTF-8"?>'
  echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
  printf '  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n' "$SITE_URL" "$(lastmod index.html site.css)"
  printf '  <url><loc>%sbrochure/</loc><lastmod>%s</lastmod></url>\n' "$SITE_URL" "$(lastmod brochure/index.html brochure/styles.css)"
  printf '  <url><loc>%sblog/</loc><lastmod>%s</lastmod></url>\n' "$SITE_URL" "$(lastmod blog/index.html)"
  for post in "$ROOT"/blog/*/index.html; do
    slug="$(basename "$(dirname "$post")")"
    printf '  <url><loc>%sblog/%s/</loc><lastmod>%s</lastmod></url>\n' "$SITE_URL" "$slug" "$(lastmod "blog/$slug")"
  done
  printf '  <url><loc>%sprivacy/</loc><lastmod>%s</lastmod></url>\n' "$SITE_URL" "$(lastmod privacy/index.html)"
  printf '  <url><loc>%soutput/crosspaulin-export-brochure.pdf</loc><lastmod>%s</lastmod></url>\n' "$SITE_URL" "$(lastmod brochure)"
  echo '</urlset>'
} > "$OUT/sitemap.xml"
printf 'User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n' "$SITE_URL" > "$OUT/robots.txt"
if grep -rniE "malson|CM/L|IN122639|₹|/kg" "$OUT" --include='*.html' --include='*.css' --include='*.svg'; then
  echo "Internal or manufacturer-only details found in _site/" >&2; exit 1
fi
echo "Website assembled in $OUT ($(du -sh "$OUT" | cut -f1))"
