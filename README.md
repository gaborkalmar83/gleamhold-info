# Gleamhold info site

Static site for Gleamhold (Android, package `com.kalmarium.gleamhold`), served by GitHub Pages at https://gleamhold.kalmarium.com (public repo `gaborkalmar83/gleamhold-info`, branch `main`, root). App source is not in this repo.

## Rebuild

```
python -I build.py          # before launch: "Coming soon to Google Play" button
python -I build.py --live   # when the Play listing is live: official badge
```

`build.py` writes `index.html`, `privacy-policy.html`, `delete-data.html`, `404.html` and `sitemap.xml`. Edit copy in `build.py`, never in the generated HTML. `style.css` is hand-written (warm gold and teal, dark and light).

## Going live checklist

1. Copy the official badge from `C:\dev\kalmarium-factory\brand\google-play-badge-en.png` to `img/google-play-badge.png` (unchanged), then `python -I build.py --live`.
2. Add real screenshots to `img/screenshots/`, list them in `build.py`.
3. Keep `docs/DATA_SAFETY.md` in the app repo, the Play Data safety form and `build.py` (privacy text) in step.

## Other files

- `app-ads.txt`: exactly one line, the AdMob publisher (LF line ending pinned by `.gitattributes`).
- `version.json`: `{"android":{"latest":"x.y.z"}}`, bump with each release.
- `CNAME`: custom domain. `.nojekyll`: skip Jekyll.
- `og-image.jpg` (1200x630) and `img/hero-art.webp` are AI-generated key art, labelled as such on the site.
- Checks: `python -I C:\Users\gabor\.claude\skills\kalmarium-factory\scripts\seo\check_brand.py --sites <json> gleamhold`, and from `C:\dev\overwatch`: `npx tsx scripts/check-site.ts https://gleamhold.kalmarium.com com.kalmarium.gleamhold --ads`.
