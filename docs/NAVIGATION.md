# How pages link together

[All screenshots](../previews/README.md) · [Every page and destination](LINKS.md) · [Paths and redirects](../route-map.json)

## Shared navigation

The [site generator](../build.py) defines the domain list in `DOMAIN` and the four main destinations in `MAIN`. The `header()` function uses the same lists for the desktop dropdown and the mobile menu. The logo returns to the homepage. The `footer()` function adds company pages, research pages and site information.

| Entry point | Destination | What happens next |
| --- | --- | --- |
| Explore our domains | `/#domains` | Scrolls to the three rows. Each row links to a domain page. |
| Domains | `/land/`, `/air/`, `/sea/` | Each page links to related work and the other two domains. |
| Research | `/research/` | Research fields expand to show descriptions and relevant papers or engineering work. |
| Engineering | `/defence-technologies/` | Engineering disciplines link into manufacturing and research. Services and indigenisation are sections of this page. |
| Manufacturing | `/manufacturing/` | Eight expandable specialities link to the companies that make the parts. |
| Company | `/about-us/` | The company overview links to the industrial network, domains, leadership, Vision 2029 and newsroom. |

## Walk through the interactions

Start the [local server](DEVELOPMENT.md) before using the links below.

1. **Aviation to company.** Open [Air](http://127.0.0.1:4271/air/) and choose **Power electronics**. The URL ends in `/manufacturing/#power-electronics`. The matching details element opens. Select **AuxiPower Dynamics** to reach `/industrial-network/#auxi`. Its speciality link takes the reader back to the same manufacturing section.
2. **Companies by location.** Open the [industrial network](http://127.0.0.1:4271/industrial-network/) and choose **Sonipat**. Auto Leaf India appears. The filter becomes `#sonipat` in the URL. **All locations** restores all eight companies. Auto Leaf India belongs to both Baddi and Sonipat. ILS Additive Technologies appears only under all locations because its site has yet to be confirmed.
3. **Research to a paper.** Open [Energy and sustainability](http://127.0.0.1:4271/research/#domain-3). Select **Energy publications** to see three papers at `/publications/#energy`. Select **All areas** for the full list of six. Each paper opens its journal via a DOI link.
4. **Mobile and keyboard.** At 820 px and below the menu opens as a dialog. Escape closes it and returns focus to the menu button. On desktop, Escape closes the Domains dropdown. Tab moves through links and controls. Reduced motion disables smooth scrolling and transitions.

## Change a link safely

- Keep paths root-relative and use a trailing slash for page directories. For example, `/air/` serves [dist/air/index.html](../dist/air/index.html).
- Change page templates in [build.py](../build.py). The `page()` function writes each HTML file and records its path. The route map is generated on every build.
- For directory links, use a stable company key in `COMPANIES` and refer to that key in `SPECIALITIES`. This generates links in both directions. Keep existing IDs when changing a display label.
- In [site.js](../dist/assets/site.js), `showAnchor()` opens a targeted disclosure. The directory and paper filters compare the URL fragment with button keys and row tags. All records are in the HTML, and a filter selection updates the URL without submitting data.
- After edits, run `python3 build.py` and `python3 check_site.py`. Update the screenshot index and link inventory when page content or navigation changes.

## Old paths

The exported pages below use an immediate HTML redirect. A production host can redirect directly to these same destinations.

| Old URL | Destination |
| --- | --- |
| `/engineering-services/` | `/defence-technologies/#services` |
| `/indigenisation/` | `/defence-technologies/#indigenisation` |
| `/cookies/` | `/privacy/` |

The reference excludes contact and partnership request pages, form submissions, phone links and email links. Keep these out of the site when migrating the design.
