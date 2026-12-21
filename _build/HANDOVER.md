# Ad Cost Index — how to publish a new page

This repository is the published site **and** its build. Everything needed to add a page is in `_build/`.

## The two live targets

| Host | URL | How it is deployed |
| --- | --- | --- |
| Netlify (primary) | https://adcostindex.netlify.app/ | zip upload to the Netlify API, site ID `b3ee3d7b-4c3f-4d03-9bda-24016fb3e4a7` |
| GitHub Pages (mirror) | https://mrhym4386-code.github.io/adcostindex/ | `git push` to `main` of this repo; Pages serves from the root |

Both carry the same pages. The GitHub copy exists because netlify.app is not reachable on the owner's Egyptian connection; it is also on the public suffix list, so it is an eligible AdSense site in its own right.

## Build

`_build/build.py` generates the whole site. Page content lives in `_build/content_more1.py`, `content_more2.py`, `content_more3.py` — one `PAGES.append(dict(slug=..., title=..., desc=..., body=...))` per page. Add a new file or append to the newest one, then import it in `build.py` (`import content_moreN` and the `for _p in ...` line).

`build.py` writes to `_build/site` by default. `ACI_OUT` overrides the output directory and `ACI_BASE` overrides the absolute base used in `sitemap.xml` and `robots.txt` (internal links are relative, so nothing else depends on it).

## Publish

```bash
NETLIFY_TOKEN=... GITHUB_TOKEN=... ./_build/publish.sh "page: <topic>"
```

It builds both variants, uploads the zip to Netlify, copies the mirror build into the repo root, commits and pushes, then checks both URLs return 200.

## Credentials — never committed, never printed

- **Netlify**: account `mrhym4386@gmail.com` (free plan, team "mrhym4386's team"). Password is in the owner's Instinct vault as **"Netlify — mrhym4386@gmail.com"**. Sign in at app.netlify.com, then User settings → Applications → Personal access tokens → New access token. Use it as `NETLIFY_TOKEN` for the session, then delete it.
- **GitHub**: account `mrhym4386-code`. Password in the vault as **"GitHub — mrhym4386-code"**. Sign in, then Settings → Developer settings → Fine-grained tokens → Generate new token: repository access "Only select repositories → mrhym4386-code/adcostindex", permission Contents = Read and write (Metadata is automatic). Use as `GITHUB_TOKEN`, delete when done.
- Sudo mode on GitHub asks for an email code; it arrives at the owner's Gmail and can be read from his connected inbox.

Tokens are per-session. Do not store them in the repo, in the site, or in chat.

## Quality bar for a page

1. Every number has a publisher and a month, stated in the page and in the Sources block.
2. Any figure we derive is labelled as ours, with the assumption printed next to the table.
3. No invented statistics, case studies, client names or testimonials.
4. No page repeats the argument of an existing page. Check the footer list first.
5. One `h1`, a lede, a `keyfig` row of three numbers, tables in `div.tablewrap`, wide columns marked `sm-hide` so phones do not scroll sideways.
6. A call to action and a Sources block at the end.

## Topics with real sourcing still unused

- Conveyancing and estate agents: both in the Peak Digital October 2026 index with falling click prices, a counterpoint to the accountancy page.
- Local Services Ads versus Google Search for trades: Tradesmith, June 2026, channel costs and cost per booked job.
- Meta versus Google for a UK local business: Peak Digital Facebook ads cost UK (December 2026) against the PPC index.
- The conversion rate you need to break even, by industry: derived from the index, labelled as ours.
