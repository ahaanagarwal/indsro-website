# Development and launch guide

The website contains 19 pages and three legacy redirects. The complete deployable site lives in `dist/`. It runs as static HTML, CSS and JavaScript. There is no build service, form handler, database or analytics integration.

## Preview and edit

From the repository root, use Python 3.9 or newer.

```sh
python3 -m http.server 4271 --directory dist --bind 127.0.0.1
```

Open [the local homepage](http://127.0.0.1:4271/). Serve the site at the root of a host, since links start with a slash.

- Edit page content, shared navigation and templates in `build.py`. The company directory and manufacturing pages share their records.
- Edit responsive layout and interactions directly in `dist/assets/site.css` and `dist/assets/site.js`. Keep the assets directory in place when rebuilding.
- [INDSRO brand guidelines](../brand/INDSRO_Brand_Guidelines.md) and [design tokens](../brand/INDSRO_Design_Tokens.json) cover the shared identity. The site uses the original INDSRO logo. The script `prepare_marks.py` wraps that raster artwork in a monochrome mask.
- Run these checks from the project root after changes.

```sh
python3 build.py
python3 check_site.py
node --check dist/assets/site.js
```

Python uses the standard library. The final command uses Node only for optional JavaScript syntax verification. The checker verifies internal paths, fragment IDs, declared assets, duplicate IDs, and absence of outreach features. It checks DOI link format without evaluating articles or guaranteeing publisher access.

## Navigation

[Route map](../route-map.json) lists all pages and legacy destinations. The three domains have their own pages. Engineering services and indigenisation are sections of Engineering. Privacy includes cookie information. Use the directory and publications filters to narrow lists. Linked manufacturing specialities open on arrival.

Content and artwork originate from [INDSRO’s existing website](https://indsro.dexceldigitalhub.in/) as reviewed on 15 December 2026. The commissioning brief calls for an informational website without contact or enquiry features, including pop-ups, direct email and telephone links, mailing lists, partnership prompts and application forms. Do not restore these through a shared footer or an older template.

## Production checklist

1. Confirm the company copy, team, planned facilities, roadmap dates, publication records, image permissions and legal copy with INDSRO. ILS Additive Technologies has no confirmed location on the source page. Confirm before assigning it to a region.
2. Confirm the production domain. Use a static host with directory indexes and trailing-slash handling. Publish only the contents of `dist/` at the domain root. Keep the source, brand references and checks off the web root. No external scripts or font files are needed.
3. Map the three legacy redirects in the route map to permanent redirects if supported. Retire the old outreach pages and any obsolete form handlers on the original host when replacing it. Do not overlay these files on a directory that still serves old forms.
4. The preview intentionally blocks indexing. At public launch update the robots meta in `build.py` and the generated `robots.txt` policy. Rebuild, verify and add production URLs to a sitemap after the host is final.
5. Test keyboard and mobile navigation, filters, deep links, all six journal links, and site information pages on the final domain. Check the privacy text against the host’s actual logging and cookie behaviour.
