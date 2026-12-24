# tschirh.art

Source for https://tschirh.art, Zachary Tschirhart's personal site. GitHub Pages builds it with Jekyll from the `master` branch, so a push to `master` is live a minute or two later.

The site has no JavaScript and no theme gem. Each page is one HTML file with its CSS inlined, plus two font files and the headshot.

## Where things live

| To change | Edit |
| --- | --- |
| Name, bios, links, credentials, and what search engines and AI assistants read about me | `_data/profile.yml` |
| Jobs, education, licenses, honors, and service | `_data/cv.yml` |
| Talks and press | `_data/talks.yml` |
| A paper or report | one file per item in `_publications/` |
| Home page text | `index.html` |
| Bio page layout and quick facts | `bio.html` |
| Colors, type, and layout | `_includes/style.css` |
| Search and social tags, structured data | `_includes/head.html`, `_includes/schema.html` |

The home page's career list and the CV both read `_data/cv.yml`, so a new job goes in one place. The bio page, `llms.txt`, and the structured data read the bios in `_data/profile.yml`.

## Search engines and AI assistants

- When a page or its data changes, set the page's `last_modified_at` to that date. The sitemap repeats it, and search engines use it to decide what to read again. The build check fails when a date is stale.
- After each deploy, `.github/workflows/indexnow.yml` tells Bing and the other IndexNow search engines which pages changed. The 32-character `.txt` file at the root is the IndexNow key, which is public by design. Google doesn't use IndexNow, so request a recrawl in Search Console when a change is urgent.
- `robots.txt` lets every crawler in, including the ones for ChatGPT, Claude, and Gemini.
- `llms.txt` is optional. Google says Search ignores it, and AI crawlers rarely ask for it.

## Adding a paper

Copy a file in `_publications/`, rename it, and change the front matter. Use `type: paper` for peer-reviewed work, which also adds the tags Google Scholar reads, or `type: report`. PDFs go in `files/`. Keep the `permalink` of existing papers as it is, because other sites link to those addresses.

## Old addresses

`/about/`, `/resume`, `/talks/`, `/sitemap/`, and the old UT News publication page redirect to their new homes through `redirect_from` in the page front matter.

## Preview

```
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4000. Pushing a branch other than `master` also runs the GitHub Pages build and a set of page checks (`.github/workflows/build-check.yml`).

## Images and fonts

- `assets/img/` holds the headshot in two sizes and three formats, the social card (`og-card.jpg`, 1200 x 630), and the icons. `tools/make_images.py` rebuilds them from `images/20250114_zach_0024_web.jpg` (headshot by Steven Noreyko, January 2025). The social card has my title in it, so rebuild it when the title changes.
- Headings and labels use B612, the typeface Airbus commissioned for cockpit displays, self-hosted under the SIL Open Font License (`assets/fonts/OFL.txt`). Body text uses the reader's own serif: Charter on Apple devices, Sitka Text or Cambria on Windows.
- Light mode is a whiteprint and dark mode is a blueprint. Both follow the reader's system setting.
