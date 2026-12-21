# INDSRO website

This repository shows the intended design and behaviour of the INDSRO Defence and Aerospace Technologies website. It includes the editable source, the complete static site, the brand materials and desktop and phone screenshots of all 19 pages.

[Browse all page previews](previews/README.md) · [Follow the navigation](docs/NAVIGATION.md) · [Read the INDSRO guidelines](brand/INDSRO_Brand_Guidelines.md) · [Download the project ZIP](https://github.com/ahaanagarwal/indsro-website/archive/refs/heads/main.zip)

## Start with the design

The homepage leads with a single monochrome image. Visitors can explore Land, Air and Sea, then move between research, engineering, manufacturing and the group companies. Keep the existing logo shape, restrained motion and clear type. Leave out contact and enquiry features throughout the site.

| Desktop | Mobile |
| --- | --- |
| [![INDSRO desktop homepage](previews/home-desktop.jpg)](previews/home-desktop.jpg) | [![INDSRO mobile homepage](previews/home-mobile.jpg)](previews/home-mobile.jpg) |

## Try the working site

Run these commands with Python 3 installed. On Windows, use `py -3` in place of `python3` if needed.

```sh
git clone https://github.com/ahaanagarwal/indsro-website.git
cd indsro-website
python3 -m http.server 4271 --directory dist --bind 127.0.0.1
```

Open [the local homepage](http://127.0.0.1:4271/). Use the server so links beginning with a slash resolve correctly. The files in [dist](dist/) run without a build step, API keys or third-party packages. Stop the server with Ctrl+C.

Try **Air → Power electronics → AuxiPower Dynamics** to see how a domain links to an expanded manufacturing section and then to a specific company. The [navigation guide](docs/NAVIGATION.md) also explains the publication filters and three legacy redirects.

## Find the right files

| Task | Files |
| --- | --- |
| Compare desktop and mobile pages | [Screenshot index and corresponding HTML](previews/README.md) |
| Understand internal links | [Navigation guide](docs/NAVIGATION.md), [link inventory](docs/LINKS.md) and [route map](route-map.json) |
| Match the INDSRO identity | [Brand guidelines](brand/INDSRO_Brand_Guidelines.md) and [design tokens](brand/INDSRO_Design_Tokens.json) |
| Use the artwork | [Original logo](brand/indsro-logo.png), [white logo](dist/assets/logo-white.svg), [black logo](brand/logo-black.svg), [favicon](dist/assets/favicon.svg) and [site imagery](dist/assets/) |
| Review the broader design reference | [24-page master PDF](brand/reference/Master_Brand_Identity_Anduril_Reference.pdf) and [editable Word document](brand/reference/Master_Brand_Identity_Anduril_Reference.docx) |
| Edit copy, links or shared templates | [Site generator](build.py) and [logo preparation](prepare_marks.py) |
| Adjust typography, layout or behaviour | [Stylesheet](dist/assets/site.css) and [JavaScript](dist/assets/site.js) |
| Rebuild, check and prepare for launch | [Development and launch guide](docs/DEVELOPMENT.md) and [site checks](check_site.py) |

The master document is an independent study of Anduril’s public website. The INDSRO guidelines take precedence. The design uses system font fallbacks where Helvetica Now Display is unavailable. Commercial font files are excluded.

The site is a reference for review. Search indexing is disabled in this version. Only the contents of `dist/` belong on the web server.
