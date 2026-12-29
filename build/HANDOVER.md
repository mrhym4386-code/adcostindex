# Ad Cost Index — how to publish a new page

This repository is the published site **and** its build. Everything needed to add a page is in `build/`.

## The two live targets

| Host | URL | How it is deployed |
| --- | --- | --- |
| Netlify (primary) | https://adcostindex.netlify.app/ | zip upload to the Netlify API, site ID `b3ee3d7b-4c3f-4d03-9bda-24016fb3e4a7` |
| GitHub Pages (mirror) | https://mrhym4386-code.github.io/adcostindex/ | `git push` to `main` of this repo; Pages serves from the root |

Both carry the same pages. The GitHub copy exists because netlify.app is not reachable on the owner's Egyptian connection; it is also on the public suffix list, so it is an eligible AdSense site in its own right.

## Which host is primary

Netlify is the primary host; GitHub Pages is the mirror. Netlify rewrites the HTML it serves (it injects a comment and a script, and answers both `/about.html` and `/about`), so the same page has two URLs across the two hosts. To stop them competing as duplicates, `build.py` writes a `rel="canonical"` into every page pointing at `https://adcostindex.netlify.app/` (`ACI_CANON` overrides it). Change the canonical only together with the host you actually want indexed.

## Build

`build/build.py` generates the whole site. Page content lives in `build/content_more1.py` through `content_more5.py` — one `PAGES.append(dict(slug=..., title=..., desc=..., body=...))` per page. Add a new file or append to the newest one, then import it in `build.py` (`import content_moreN` and the `for _p in ...` line).

`build.py` writes to `build/site` by default. `ACI_OUT` overrides the output directory and `ACI_BASE` overrides the absolute base used in `sitemap.xml` and `robots.txt` (internal links are relative, so nothing else depends on it).

## Deploy tokens

The GitHub token is reused, not minted per run. A fine-grained token named "adcostindex deploy (reusable v2)" (Contents: read and write, only this repository, expires 29 December 2027) is kept in two places:

- the agent's persistent workspace file `/workspace/.aci/github_token`, which is what the publish step reads;
- the vault entry "GitHub PAT — adcostindex deploy", as the durable record.

Minting a new GitHub token triggers an email verification code to the account owner, so do not create one unless the stored token actually fails with a 401. If it does fail, report that to main rather than minting silently. The Netlify personal access token is still minted per run and deleted afterwards; it sends no email.

## Publish

```bash
NETLIFY_TOKEN=... GITHUB_TOKEN=... ./build/publish.sh "page: <topic>"
```

It builds both variants, uploads the zip to Netlify, copies the mirror build into the repo root, commits and pushes, then checks both URLs return 200.

## Credentials

Deploy tokens are never committed to this repository and never written into the site. A new agent gets its own per-session tokens by signing in to the two accounts through the owner's Instinct vault; the exact account, vault item and token-creation steps are in the task handover message, not in this public file.

Tokens are per-session: create, use, delete.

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
