#!/usr/bin/env python3
"""Build the static preview site: pillar page + two vertical pages."""
import os, html, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content_more1, content_more2, content_more3, content_more4, content_more5, content_more6, content_more7, content_more8, content_more9, content_more10, content_more11, content_more12, content_more13, content_more14, content_more15

OUT = os.environ.get("ACI_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
os.makedirs(OUT, exist_ok=True)

BASE = os.environ.get("ACI_BASE", "https://adcostindex.netlify.app/")
CANON = os.environ.get("ACI_CANON", "https://adcostindex.netlify.app/")

UPDATED = "2 January 2027"
DATA_MONTH = "November 2026"
OCT_MONTH = "October 2026"

# Peak Digital UK PPC Index, November 2026 (free to quote with attribution)
CPC = [
    ("Conveyancing", 17.26, 14.86, 9.9, -4.5),
    ("Accountants", 16.28, 16.72, 4.5, 91.5),
    ("Solicitors", 16.18, 22.44, 3.1, -1.9),
    ("Private GP & medical", 9.68, 11.72, 1.6, -16.1),
    ("Personal trainers", 7.28, 7.33, 11.7, -0.4),
    ("Insurance brokers", 7.23, 7.23, 3.9, -5.9),
    ("Roofers", 6.42, 6.85, 24.8, 39.0),
    ("B2B SaaS", 6.08, 14.81, -10.0, -20.1),
    ("Plumbers", 4.97, 5.35, -3.4, 9.9),
    ("Builders", 4.37, 7.84, -0.2, -10.7),
    ("Private dentists", 4.37, 4.77, 11.5, 22.9),
    ("Cosmetic dentistry", 3.68, 3.28, 7.6, -15.1),
    ("Lettings agents", 3.06, 2.96, 2.3, 82.7),
    ("Electricians", 2.54, 1.94, 1.5, 23.9),
    ("Wedding venues", 2.34, 2.23, 18.5, 11.9),
    ("Mortgage brokers", 1.96, 2.07, 37.4, 30.3),
    ("Car dealers", 1.75, 3.34, -47.9, -48.0),
    ("Recruitment agencies", 1.59, 1.71, -7.8, 0.8),
    ("Estate agents", 1.56, 1.80, 22.7, 15.8),
]

# Upscale Lead Marketing, UK cost per lead by sector, October 2026
# (market average = WordStream/LocaliQ converted at 77p; well built = their client campaigns)
CPL_MARKET = {
    "Solicitors": 101,
    "Accountants": 72,
    "Plumbers": 70,
    "Roofers": 70,
    "Private dentists": 56,
    "Car dealers": 34,
}

CSS = """
:root{--ink:#16202b;--muted:#5a6b7a;--line:#dfe5ea;--accent:#0f6b5c;--accent-soft:#eaf3f1;--bg:#fff;--strip:#f7f9fa}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--line);position:sticky;top:0;background:#fff;z-index:5}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:60px;flex-wrap:wrap}
.brand{font-weight:700;letter-spacing:-.01em;text-decoration:none;color:var(--ink);font-size:17px}
.brand span{color:var(--accent)}
nav{display:flex;gap:18px;flex-wrap:wrap}
nav a{color:var(--muted);text-decoration:none;font-size:14px}
nav a:hover{color:var(--ink)}
h1{font-size:31px;line-height:1.2;letter-spacing:-.02em;margin:36px 0 12px}
h2{font-size:22px;line-height:1.3;letter-spacing:-.01em;margin:38px 0 10px}
h3{font-size:17px;margin:24px 0 6px}
p{margin:0 0 16px}
.lede{font-size:19px;color:var(--muted);margin-bottom:26px}
.meta{font-size:13px;color:var(--muted);border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 0;margin:0 0 28px;display:flex;gap:16px;flex-wrap:wrap}
.keyfig{display:flex;gap:14px;flex-wrap:wrap;margin:24px 0 8px}
.keyfig div{flex:1 1 150px;background:var(--accent-soft);border-radius:10px;padding:14px 16px}
.keyfig b{display:block;font-size:24px;letter-spacing:-.02em}
.keyfig small{color:var(--muted);font-size:13px}
.tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:18px 0 8px;border:1px solid var(--line);border-radius:10px}
table{border-collapse:collapse;width:100%;font-size:14px;min-width:0}
th,td{padding:9px 10px;text-align:right;border-bottom:1px solid var(--line);white-space:normal}
thead th{white-space:normal;line-height:1.25}
th:first-child,td:first-child{text-align:left;white-space:normal;min-width:140px}
thead th{background:var(--strip);font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);font-weight:600}
tbody tr:last-child td{border-bottom:0}
tbody tr:nth-child(even) td{background:#fcfdfd}
.up{color:#0a7a4f}.down{color:#a33}
.note{font-size:13px;color:var(--muted);margin:8px 0 22px}
.box{background:var(--strip);border-left:3px solid var(--accent);padding:16px 18px;margin:24px 0;border-radius:0 8px 8px 0}
.box p:last-child{margin:0}
.cta{border:1px solid var(--line);border-radius:12px;padding:22px;margin:38px 0}
.cta h2{margin-top:0}
.cta a.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;padding:11px 18px;border-radius:8px;font-weight:600;font-size:15px}
ul,ol{margin:0 0 16px;padding-left:22px}
li{margin-bottom:8px}
footer{border-top:1px solid var(--line);margin-top:56px;padding:26px 0 30px;color:var(--muted);font-size:14px}
footer a{color:var(--muted);text-decoration:none}
footer a:hover{color:var(--ink)}
footer .wrap{display:flex;gap:28px;flex-wrap:wrap;justify-content:flex-start}
.footcol{display:flex;flex-direction:column;gap:6px;min-width:132px}
.footcol strong{color:var(--ink);font-size:12px;text-transform:uppercase;letter-spacing:.05em;margin-bottom:2px;font-weight:600}
.legal{margin-top:20px;padding-top:14px;border-top:1px solid var(--line);display:block;font-size:13px}
.cookie{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid var(--line);box-shadow:0 -4px 20px rgba(16,32,43,.08);z-index:50;padding:14px 20px}
.cookie-inner{max-width:760px;margin:0 auto;font-size:14px;color:var(--muted);line-height:1.5}
.cookie p{margin:0 0 10px}
.cookie-actions{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.cookie button{font:inherit;font-weight:600;padding:9px 16px;border-radius:8px;border:1px solid var(--accent);background:var(--accent);color:#fff;cursor:pointer}
.cookie button.ghost{background:#fff;color:var(--accent)}
.cookie a{font-size:13px}
a{color:var(--accent)}
@media(max-width:560px){
 h1{font-size:26px}body{font-size:16px}.lede{font-size:17px}
 th,td{padding:8px 7px;font-size:13px}
 th:first-child,td:first-child{min-width:104px}
 .sm-hide{display:none}
 .tablewrap{border-radius:8px}
}
@media(max-width:640px){
 .cookie{padding:14px 16px 68px}
 .cookie-actions{display:flex;flex-direction:column;align-items:stretch;gap:10px}
 .cookie-actions button{width:100%;padding:13px 16px;font-size:15px;border-radius:8px}
 .cookie-actions a{align-self:center;margin-top:2px}
}
"""

def money(v):
    return f"&pound;{v:,.2f}" if isinstance(v, float) else f"&pound;{v:,.0f}"

def pct(v, plus=True):
    sign = "+" if v > 0 else ("&minus;" if v < 0 else "")
    return f"{sign}{abs(v):.1f}%"

def header(prefix=""):
    return f"""<header><div class="wrap">
<a class="brand" href="{prefix}index.html">Ad Cost <span>Index</span></a>
<nav><a href="{prefix}index.html">Index</a><a href="{prefix}cost-per-lead-uk.html">Cost per lead</a><a href="{prefix}google-ads-management-fees-uk.html">Fees</a><a href="{prefix}about.html">About</a></nav>
</div></header>"""

def footer(prefix=""):
    return f"""<footer><div class="wrap">
<div class="footcol">
<strong>The index</strong>
<a href="{prefix}index.html">UK click costs</a>
<a href="{prefix}cost-per-lead-uk.html">Cost per lead</a>
<a href="{prefix}google-ads-management-fees-uk.html">Agency fees</a>
<a href="{prefix}google-ads-budget-uk-small-business.html">Budget guide</a>
<a href="{prefix}meta-ads-cost-uk.html">Meta ads costs</a>
</div>
<div class="footcol">
<strong>Verticals</strong>
<a href="{prefix}google-ads-for-plumbers-uk.html">Plumbers</a>
<a href="{prefix}google-ads-for-solicitors-uk.html">Solicitors</a>
<a href="{prefix}google-ads-for-dentists-uk.html">Dentists</a>
<a href="{prefix}google-ads-for-roofers-uk.html">Roofers</a>
<a href="{prefix}google-ads-for-electricians-uk.html">Electricians</a>
<a href="{prefix}google-ads-for-accountants-uk.html">Accountants</a>
</div>
<div class="footcol">
<strong>Site</strong>
<a href="{prefix}about.html">About</a>
<a href="{prefix}author.html">Author</a>
<a href="{prefix}editorial-policy.html">Editorial policy</a>
<a href="{prefix}contact.html">Contact</a>
<a href="{prefix}privacy.html">Privacy</a>
<a href="{prefix}terms.html">Terms</a>
<a href="#" id="cookie-settings">Cookie settings</a>
</div>
</div>
<div class="wrap legal">&copy; 2026 Ad Cost Index. Data updated monthly. Compiled by Raheim Younis.</div></footer>"""

BANNER = """
<div id="cookie-banner" class="cookie" role="dialog" aria-label="Cookie choice" hidden>
  <div class="cookie-inner">
    <p>This site uses cookies. Essential ones keep it working; analytics and advertising cookies only run if you accept. You can change your choice any time from the footer.</p>
    <div class="cookie-actions">
      <button id="cookie-accept" type="button">Accept</button>
      <button id="cookie-reject" type="button" class="ghost">Reject non-essential</button>
      <a href="privacy.html">Privacy policy</a>
    </div>
  </div>
</div>
<script src="consent.js" defer></script>"""

def page(title, description, body, prefix=""):
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{prefix}styles.css">
</head>
<body>
{header(prefix)}
<main class="wrap">
{body}
</main>
{footer(prefix)}
{BANNER}
</body>
</html>
"""

# ---------------------------------------------------------------- pillar
rows = []
for name, cpc, tail, mom, yoy in CPC:
    clicks = 1000 / cpc
    lead = cpc / 0.10
    rows.append(
        f"<tr><td>{name}</td><td>{money(cpc)}</td><td class=\"sm-hide\">{money(tail)}</td>"
        f"<td class=\"sm-hide\">{clicks:,.0f}</td><td>{money(lead)}</td>"
        f"<td class=\"sm-hide {'up' if yoy>0 else 'down'}\">{pct(yoy)}</td></tr>"
    )
cpc_rows = "\n".join(rows)

implied = []
for name, cpc, tail, mom, yoy in CPC:
    if name in CPL_MARKET:
        cpl = CPL_MARKET[name]
        conv = cpc / cpl * 100
        implied.append((name, cpc, cpl, conv))
implied.sort(key=lambda r: -r[3])
impl_rows = "\n".join(
    f"<tr><td>{n}</td><td>{money(c)}</td><td>{money(l)}</td><td>{v:.0f}%</td></tr>" for n, c, l, v in implied
)

pillar_body = f"""
<h1>What a Google Ads click costs in the UK, industry by industry</h1>
<p class="lede">The November 2026 index: average cost per click across 19 UK industries, what that works out to per enquiry, and the conversion rate you need to make the numbers stack up.</p>
<div class="meta"><span>Data: {DATA_MONTH}</span><span>Updated {UPDATED}</span><span>19 industries, 475 keywords</span></div>

<p>Across the 19 industries tracked, the average cost per click in November 2026 was <strong>&pound;4.76</strong>. The cheapest clicks were estate agents at &pound;1.56. The most expensive were conveyancing at &pound;17.26, ahead of accountants and solicitors for the first time. Where a basket's flat average runs above its volume-weighted price the gap is worth understanding: solicitors are &pound;16.18 on the volume-weighted measure and &pound;22.44 on the flat one. The two averages are explained on <a href="one-keyword-basket-two-click-prices.html">this page</a>.</p>

<p>A click price on its own tells a business owner very little. What matters is how many clicks &pound;1,000 buys, and how many of those turn into an enquiry you can answer. Both columns are in the table below.</p>

<div class="keyfig">
<div><b>&pound;4.76</b><small>Average click, 19 industries</small></div>
<div><b>&pound;17.26</b><small>Most expensive: conveyancing</small></div>
<div><b>&pound;1.56</b><small>Cheapest: estate agents</small></div>
</div>

<h2>The full index</h2>
<div class="tablewrap">
<table>
<thead><tr><th>Industry</th><th>Avg click</th><th class="sm-hide">Flat average</th><th class="sm-hide">Clicks per &pound;1,000</th><th>Cost per enquiry at 10%</th><th class="sm-hide">Change on year</th></tr></thead>
<tbody>
{cpc_rows}
</tbody>
</table>
</div>
<p class="note">Click prices: Peak Digital UK PPC Index, {DATA_MONTH}, volume-weighted across each industry's high-volume commercial keywords. The last two columns are ours: clicks per &pound;1,000 is &pound;1,000 divided by the average click; cost per enquiry assumes 10% of clicks become an enquiry. Change on year is the index's own figure.</p>

<h2>What &pound;1,000 a month actually buys</h2>
<p>At the UK average of &pound;4.76, &pound;1,000 buys about 210 clicks a month, or roughly seven a day. If one in ten of those clicks becomes an enquiry, that is 21 enquiries. If one in twenty does, it is 10. The click price is fixed by the auction; the conversion rate is the only part you control, and it moves the cost per enquiry more than any bidding tactic.</p>
<p>This is why two plumbers paying the same &pound;4.97 a click can end up with lead costs of &pound;25 and &pound;99. The difference is not the account. It is the landing page, the phone number being answered, and whether the ad promised something the page delivers.</p>

<h2>The conversion rate the market price implies</h2>
<p>Independent UK benchmark data puts the market average cost per lead on Google at about &pound;70 for plumbing, roofing and solar, &pound;56 for dentists, &pound;72 for accountants and &pound;101 for solicitors. Divide the click price by those lead costs and you get the conversion rate an average campaign is running at.</p>
<div class="tablewrap">
<table>
<thead><tr><th>Industry</th><th>Average click</th><th>Market cost per lead</th><th>Implied click-to-lead rate</th></tr></thead>
<tbody>
{impl_rows}
</tbody>
</table>
</div>
<p class="note">Market cost per lead: Upscale Lead Marketing's UK sector benchmarks (October 2026), which convert WordStream by LocaliQ's published US averages at 77p to the dollar. Implied rate is our division of click price by lead cost.</p>
<p>The pattern is worth sitting with. Plumbers and dentists only need about 7% to 8% of clicks to become enquiries for their lead cost to land on the market average, and roofers about 9%. Solicitors need around 16%, and accountants around 23%. Their clicks are so expensive that the published lead cost only works if a large share of clicks convert, which is why legal and accountancy campaigns live or die on landing pages and intake, not on keyword lists.</p>

<h2>Three things the index shows that most accounts ignore</h2>
<h3>1. Two averages of one basket, and they disagree</h3>
<p>Every industry here is tracked with a basket of 23 to 25 keywords, and the index reports two averages of that one basket: one weighted by search volume, one flat. In 13 of the 19 industries the flat average is the higher of the two. B2B SaaS is the extreme case, &pound;14.81 against &pound;6.08; builders are &pound;7.84 against &pound;4.37, and solicitors &pound;22.44 against &pound;16.18. The gap measures how the expensive keywords sit against search volume rather than a difference between two keyword sets, and <a href="one-keyword-basket-two-click-prices.html">this page works through what that does to a benchmark comparison</a>.</p>
<h3>2. The cheap-click industries are cheap for a reason</h3>
<p>Estate agents at &pound;1.56, recruitment agencies at &pound;1.59 and car dealers at &pound;1.75 look like bargains. The first and the third lean heaviest on portals and comparison sites, where a click is the start of a long, low-intent journey. A cheap click that never books anything is the most expensive thing in the account.</p>
<h3>3. Prices move fast, and one year is a long time</h3>
<p>Accountants' clicks went up 91.5% year on year and lettings agents' 82.7%. Car dealers' clicks fell 47.9% in a single month. Any budget set from last year's numbers is a guess, which is the reason this index is rebuilt every month. <a href="uk-click-price-volatility-24-months.html">The 24-month range in every vertical</a> shows how far each one has actually moved.</p>

<div class="cta">
<h2>Want your own numbers next to these?</h2>
<p>I am a Google Ads specialist. If you want your account benchmarked against this index, with the three changes that would cut your cost per enquiry, get in touch.</p>
<p><a class="btn" href="contact.html">Get in touch</a></p>
</div>

<h2>How this page is built</h2>
<p>Click prices come from the Peak Digital UK PPC Index, a monthly snapshot of 25 high-volume commercial keywords per industry, published with a methodology and free to quote with attribution. Lead costs come from Upscale Lead Marketing's UK sector benchmarks and Tradesmith's UK trades data, both published in 2026. Every derived figure on this page is labelled as ours, and the assumption behind it is stated next to the table.</p>
<p>Two limits worth knowing. The index measures the keywords an agency would bid on, not every keyword in the vertical, so a business bidding on unusual terms will see different prices. And the lead-cost benchmarks are market averages that include badly built campaigns, so a well-run account should beat them.</p>

<h2>More from the index</h2>
<ul>
<li><a href="cost-per-lead-uk.html">Cost per lead in the UK, sector by sector</a> &mdash; what an enquiry costs on Google and Meta, and why cost per booked job decides more.</li>
<li><a href="google-ads-management-fees-uk.html">What UK agencies charge to manage Google Ads</a> &mdash; the four fee models and the arithmetic behind them.</li>
<li><a href="google-ads-budget-uk-small-business.html">How much a UK small business should budget</a> &mdash; what &pound;500, &pound;1,000 and &pound;2,500 actually buy.</li>
<li><a href="meta-ads-cost-uk.html">What Meta ads cost in the UK</a> &mdash; CPC and CPM by sector, and the learning-phase floor.</li>
<li>Vertical guides: <a href="google-ads-for-plumbers-uk.html">plumbers</a>, <a href="google-ads-for-solicitors-uk.html">solicitors</a>, <a href="google-ads-for-dentists-uk.html">dentists</a>, <a href="google-ads-for-roofers-uk.html">roofers</a>, <a href="google-ads-for-electricians-uk.html">electricians</a>.</li>
</ul>
<p class="note">The vertical guides linked above still quote October 2026 figures and are being updated to November.</p>
"""

# ---------------------------------------------------------------- plumbers
plumb_body = f"""
<h1>Google Ads for plumbers in the UK: click, lead and booked job costs</h1>
<p class="lede">Plumbing clicks averaged &pound;4.87 in October 2026. Here is what that turns into at the enquiry and the booked job, and which services can carry it.</p>
<div class="meta"><span>Data: {OCT_MONTH}</span><span>Updated 23 December 2026</span><span>6 min read</span></div>

<div class="keyfig">
<div><b>&pound;4.87</b><small>Average click</small></div>
<div><b>205</b><small>Clicks per &pound;1,000</small></div>
<div><b>&pound;18&ndash;50</b><small>Published cost per lead</small></div>
</div>

<p>Plumbing sits in the middle of the UK click-price table: &pound;4.87 average, &pound;4.76 on the flat average of the same basket, up 4.3% on the year but down 12.7% in October alone. That volatility is normal in a vertical where heating-season demand and a handful of national brands set the pace.</p>

<h2>From clicks to enquiries</h2>
<p>The same &pound;4.87 buys you 205 clicks for &pound;1,000. What those clicks turn into depends entirely on the page and the phone.</p>
<div class="tablewrap">
<table>
<thead><tr><th>Clicks that become enquiries</th><th>Cost per enquiry</th><th>Cost per booked job, if half of enquiries book</th></tr></thead>
<tbody>
<tr><td>5%</td><td>&pound;97</td><td>&pound;195</td></tr>
<tr><td>10%</td><td>&pound;49</td><td>&pound;97</td></tr>
<tr><td>15%</td><td>&pound;32</td><td>&pound;65</td></tr>
<tr><td>20%</td><td>&pound;24</td><td>&pound;49</td></tr>
</tbody>
</table>
</div>
<p class="note">Ours, from the &pound;4.87 index average. The 50% close rate is an assumption for illustration; a plumbing enquiry that gets answered quickly closes higher than that.</p>

<p>Published UK benchmarks put Google Search ads for trades at &pound;18&ndash;&pound;50 per lead, and Google Local Services Ads at &pound;25&ndash;&pound;60 per lead with a &pound;45&ndash;&pound;120 cost per booked job. Read against the table above, the market is running at roughly 10&ndash;15% click-to-enquiry. Below that, you are paying above market for the same click.</p>

<h2>Not every plumbing service can carry a paid click</h2>
<p>The vertical average hides a wide spread, because a boiler service and a bathroom installation are not the same purchase. Published UK lead costs by service:</p>
<div class="tablewrap">
<table>
<thead><tr><th>Service</th><th>Lead cost</th><th class="sm-hide">Job value</th><th>Verdict at &pound;4.87</th></tr></thead>
<tbody>
<tr><td>Boiler service and gas safety</td><td>&pound;6&ndash;&pound;14</td><td class="sm-hide">&pound;120&ndash;&pound;600</td><td>Only on repeat and contract work</td></tr>
<tr><td>Emergency call-out</td><td>&pound;8&ndash;&pound;18</td><td class="sm-hide">&pound;120&ndash;&pound;450</td><td>Works, if someone answers the phone</td></tr>
<tr><td>Boiler installation</td><td>&pound;15&ndash;&pound;35</td><td class="sm-hide">&pound;2,000&ndash;&pound;4,500</td><td>The strongest use of the budget</td></tr>
<tr><td>Bathroom installation</td><td>&pound;20&ndash;&pound;40</td><td class="sm-hide">&pound;4,500&ndash;&pound;15,000</td><td>Strong, but slow to close</td></tr>
<tr><td>Air source heat pump</td><td>&pound;25&ndash;&pound;60</td><td class="sm-hide">&pound;8,000&ndash;&pound;15,000</td><td>Worth it with grant-literate follow-up</td></tr>
<tr><td>Landlord and commercial contracts</td><td>&pound;40&ndash;&pound;120</td><td class="sm-hide">&pound;2,000&ndash;&pound;50,000+</td><td>Best long-term return</td></tr>
</tbody>
</table>
</div>
<p class="note">Lead costs by service: Upscale Lead Marketing, UK cost per lead by sector, October 2026. Job values by service: Upscale Lead Marketing's plumbing and heating lead generation page, accessed 23 December 2026. Verdicts are ours.</p>
<p class="note">Correction, 23 December 2026: the job values in this table were replaced with the figures the source publishes. The earlier figures were lower than the published values, most of all for bathroom installations.</p>

<p>A &pound;10 lead for a &pound;120 boiler service sounds fine until you count the van, the gas certificate and the hour of driving. A &pound;40 lead for a &pound;9,000 bathroom is a rounding error. If the budget is &pound;500 a month, it belongs on installations and contracts, not on servicing.</p>

<h2>The three things that decide whether this works</h2>
<h3>Answer the phone</h3>
<p>Emergency plumbing is the highest-intent search in the country and the shortest window. A missed call at 7pm is a job for the competitor who picked up. Call tracking with a recorded line tells you what share of your paid enquiries were actually answered, which most plumbers have never measured.</p>
<h3>Separate emergency from planned work</h3>
<p>Emergency campaigns should run all day and bid hardest in the evening and at weekends. Planned installations should run on a landing page that asks for a survey, not a phone call. One campaign doing both is the most common way a plumbing account wastes half its budget.</p>
<h3>Use Local Services Ads where they exist</h3>
<p>In the trades, Local Services Ads are pay-per-lead rather than pay-per-click, and they sit above the standard ads. At &pound;25&ndash;&pound;60 a lead they are not cheaper than a well-run search campaign, but they are more predictable, and they carry the Google Guaranteed badge that some homeowners trust more than an ad.</p>

<div class="cta">
<h2>Running Google Ads for a plumbing business?</h2>
<p>I can benchmark your account against this index and tell you which of your services can actually carry a paid click. No pitch, just the numbers.</p>
<p><a class="btn" href="contact.html">Get in touch</a></p>
</div>

<h2>Sources</h2>
<ul>
<li>Click prices: Peak Digital UK PPC Index, {OCT_MONTH}.</li>
<li>Lead costs by service: Upscale Lead Marketing, UK cost per lead by sector, October 2026. Job values by service: Upscale Lead Marketing, plumbing and heating lead generation page, accessed 23 December 2026.</li>
<li>Channel lead costs and cost per booked job: Tradesmith, cost per lead for UK tradespeople, June 2026.</li>
</ul>
"""

# ---------------------------------------------------------------- solicitors
sol_body = f"""
<h1>Google Ads for solicitors: what a case costs to win</h1>
<p class="lede">Solicitors pay more per click than any other UK industry: &pound;16.70 on average, &pound;20.17 on the flat average of the same keywords. At those prices the arithmetic of a case changes completely.</p>
<div class="meta"><span>Data: {OCT_MONTH}</span><span>Updated {UPDATED}</span><span>6 min read</span></div>

<div class="keyfig">
<div><b>&pound;16.70</b><small>Average click, highest of 19</small></div>
<div><b>60</b><small>Clicks per &pound;1,000</small></div>
<div><b>&pound;101</b><small>Market cost per lead</small></div>
</div>

<p>Solicitors top the UK click-price table by a wide margin. The next most expensive industry, accountancy, pays &pound;15.44; conveyancing pays &pound;15.22. All three sit in the same band because they are bidding for the same thing: a person with a legal problem and a fee worth several hundred to several thousand pounds.</p>

<p>The spread inside the basket is the detail most solicitors miss. The flat average of the same keywords is &pound;20.17 against a volume-weighted &pound;16.70, so the typical keyword in the basket is dearer than the headline figure suggests: the searches solicitors bid hardest on are not the ones with the search volume. There is no cheap corner of this auction to hide in.</p>

<h2>&pound;1,000 of budget, in clicks and cases</h2>
<div class="tablewrap">
<table>
<thead><tr><th>Clicks that become enquiries</th><th>Cost per enquiry</th><th>Cost per case, if one in three enquiries instructs</th></tr></thead>
<tbody>
<tr><td>5%</td><td>&pound;334</td><td>&pound;1,002</td></tr>
<tr><td>10%</td><td>&pound;167</td><td>&pound;501</td></tr>
<tr><td>15%</td><td>&pound;111</td><td>&pound;333</td></tr>
<tr><td>20%</td><td>&pound;84</td><td>&pound;252</td></tr>
</tbody>
</table>
</div>
<p class="note">Ours, from the &pound;16.70 index average. The one-in-three instruction rate is an assumption for illustration; measure your own before spending.</p>

<p>Now put a fee against it. A matter worth &pound;1,500 that costs &pound;333 to win is 22% of the fee. If the matter runs at a 30% margin, that is &pound;450 of gross profit, so &pound;333 of acquisition cost leaves &pound;117. At 5% conversion the same case costs &pound;1,002 and loses money on every instruction.</p>

<p>That is the whole game in legal PPC: not the click price, but whether enough clicks become enquiries to keep acquisition under roughly a fifth of the fee.</p>

<h2>What the market price tells you about conversion</h2>
<p>Independent UK benchmarks put the market average cost per lead for solicitors at about &pound;101 on Google. Divide &pound;16.70 by &pound;101 and the implied click-to-enquiry rate is 16.5%: the average legal campaign converts one click in six into a contactable enquiry. For comparison, plumbing implies about 7% and car dealers 4.5%.</p>
<p>Legal campaigns convert at twice the rate of trades campaigns for a simple reason. People searching for a solicitor have usually already decided they need one. The competition is not for attention, it is for the first reply.</p>

<h2>Where the money actually goes wrong</h2>
<h3>Broad practice areas, narrow pockets</h3>
<p>A firm bidding on "solicitors near me" competes with every practice in the city at &pound;16.70 a click. A firm bidding on "contested probate solicitor" competes with fewer, but at &pound;20.17. The question is not which is cheaper per click. It is which produces enquiries worth more than the click plus the intake time.</p>
<h3>Intake is the campaign</h3>
<p>At &pound;167 per enquiry, a slow callback is expensive. Firms that ring back within five minutes convert several times better than firms that reply the next morning, and the difference shows up directly in cost per case. If nobody owns intake, do not buy clicks.</p>
<h3>The fee earner's time is a cost</h3>
<p>Free consultations feel generous until you count them: 20 enquiries a month at &pound;167 each is &pound;3,340 of spend, and if half the consultations never instruct, the fee earners have spent 10 hours on nothing. Charge for the first meeting, or qualify hard on the phone before booking it.</p>

<div class="cta">
<h2>Running Google Ads for a law firm?</h2>
<p>I can put your account against this index, work out what a case is costing you now, and say plainly whether paid search is the right channel for your practice areas.</p>
<p><a class="btn" href="contact.html">Get in touch</a></p>
</div>

<h2>Sources</h2>
<ul>
<li>Click prices: Peak Digital UK PPC Index, {OCT_MONTH}.</li>
<li>Market cost per lead for solicitors: Upscale Lead Marketing, UK cost per lead by sector, October 2026.</li>
</ul>
"""

# ---------------------------------------------------------------- about / contact / privacy
about_body = f"""
<h1>About this index</h1>
<p class="lede">A monthly record of what paid search costs in the UK, industry by industry, and what those clicks turn into.</p>
<p>Most UK businesses set a Google Ads budget from a number someone remembered two years ago. Click prices move faster than that: in October 2026 alone, plumbers' clicks fell 12.7% while builders' rose 30.4%, and over the year accountants' clicks nearly doubled. This index tracks the movement and translates it into the two numbers a business owner can act on: cost per enquiry and cost per booked job.</p>
<p>It is compiled by <a href="author.html">Raheim Younis</a>, a Google Ads specialist who manages Google Ads accounts for service businesses. He writes from Egypt, for readers in the UK and Ireland. The click prices are drawn from the Peak Digital UK PPC Index and other published benchmark sets, always attributed. The derived figures, the cost per enquiry and cost per booked job calculations, are ours, and every assumption behind them is printed next to the table it appears in.</p>
<p>The index is rebuilt every month. If a number here is wrong, it will be corrected and the correction noted on the page; the standard we hold ourselves to is in the <a href="editorial-policy.html">editorial policy</a>. No business pays to appear here, and no advertiser has any say in what is published.</p>
<p>Written and edited in Egypt. Readers in the UK and Ireland.</p>
"""

contact_body = """
<h1>Contact</h1>
<p class="lede">Questions about the index, or about your own account.</p>
<p>Email: <strong>hello@adcostindex.co.uk</strong> (to be set up with the domain).</p>
<p>If you want your account benchmarked against the index, send the industry you are in, your monthly budget, and what you count as a good lead. I will come back with the three changes that would move your cost per enquiry most.</p>
<p>For corrections to any figure on the site, include the page and the number you believe is wrong.</p>
"""

privacy_body = f"""
<h1>Privacy policy</h1>
<p class="lede">Last updated {UPDATED}.</p>
<h2>Who we are</h2>
<p>Ad Cost Index publishes benchmark data about paid search costs in the UK. Contact: hello@adcostindex.co.uk.</p>
<h2>What we collect</h2>
<p>We do not ask you to create an account. If you email us, we hold your email address and message so we can reply. Our hosting provider keeps standard server logs, including IP addresses, for security and to measure traffic.</p>
<h2>Cookies and advertising</h2>
<p>The first time you visit, a banner asks whether you accept analytics and advertising cookies. Nothing beyond the essential cookies runs until you accept, and you can change your answer at any time through the Cookie settings link in the footer.</p>
<p>This site may show advertising served by Google AdSense. Google and its partners use cookies to serve ads based on your prior visits to this and other websites. For readers in the UK, the EEA and Switzerland, personalised advertising is served only with consent collected through Google's certified consent message, as Google's EU user consent policy requires. You can also opt out of personalised advertising in <a href="https://adssettings.google.com" rel="nofollow">Google Ads Settings</a>, or opt out of third-party vendor cookies at <a href="https://www.aboutads.info" rel="nofollow">aboutads.info</a>.</p>
<h2>Analytics</h2>
<p>We use privacy-respecting traffic measurement to count visits and see which pages are read. We do not sell personal data.</p>
<h2>Your rights</h2>
<p>If you are in the UK or the EU, you can ask us for a copy of the personal data we hold about you, ask us to correct or delete it, or object to how we use it. Email us and we will respond within one month.</p>
<h2>Changes</h2>
<p>If this policy changes, the date at the top of the page changes with it.</p>
"""

pages = {
    "index.html": page(
        "UK Google Ads costs by industry, November 2026 | Ad Cost Index",
        "Average Google Ads cost per click across 19 UK industries in November 2026, with cost per enquiry and the conversion rate the market price implies.",
        pillar_body),
    "google-ads-for-plumbers-uk.html": page(
        "Google Ads for plumbers UK: click, lead and booked job costs | Ad Cost Index",
        "UK plumbing clicks averaged GBP 4.87 in October 2026. What that means per enquiry, per booked job, and which plumbing services can carry a paid click.",
        plumb_body),
    "google-ads-for-solicitors-uk.html": page(
        "Google Ads for solicitors: what a case costs to win | Ad Cost Index",
        "UK solicitors pay GBP 16.70 a click, the highest of any industry. What a case costs to win, and why intake decides the return.",
        sol_body),
    "about.html": page("About | Ad Cost Index", "What the Ad Cost Index is, who compiles it, and how the figures are sourced.", about_body),
    "contact.html": page("Contact | Ad Cost Index", "Contact the Ad Cost Index.", contact_body),
    "privacy.html": page("Privacy policy | Ad Cost Index", "How Ad Cost Index handles personal data and advertising cookies.", privacy_body),
}

for _p in content_more1.PAGES + content_more2.PAGES + content_more3.PAGES + content_more4.PAGES + content_more5.PAGES + content_more6.PAGES + content_more7.PAGES + content_more8.PAGES + content_more9.PAGES + content_more10.PAGES + content_more11.PAGES + content_more12.PAGES + content_more13.PAGES + content_more14.PAGES + content_more15.PAGES:
    pages[_p["slug"]] = page(_p["title"], _p["desc"], _p["body"])

for name, content in pages.items():
    # Both hosts serve the same pages. Netlify is the primary, so every copy
    # carries a canonical pointing there; otherwise the mirror competes with it.
    cpath = "" if name == "index.html" else name
    content = content.replace(
        "</head>", f'<link rel="canonical" href="{CANON}{cpath}">\n</head>', 1)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)

with open(os.path.join(OUT, "styles.css"), "w", encoding="utf-8") as f:
    f.write(CSS)

with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")

urls = list(pages.keys())
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"  <url><loc>{BASE}{u}</loc><lastmod>2026-12-21</lastmod></url>")
sm.append("</urlset>")
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sm) + "\n")

with open(os.path.join(OUT, "consent.js"), "w", encoding="utf-8") as f:
    f.write('''(function () {
  var KEY = "aci-consent";
  var banner = document.getElementById("cookie-banner");
  var accept = document.getElementById("cookie-accept");
  var reject = document.getElementById("cookie-reject");
  var settings = document.getElementById("cookie-settings");
  if (!banner) return;

  function stored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }

  function apply(choice) {
    try { localStorage.setItem(KEY, choice); } catch (e) {}
    banner.hidden = true;
    // Advertising and analytics scripts are only allowed here.
    // Nothing loads on "rejected"; the AdSense GDPR message handles ad consent once approved.
    if (choice === "accepted" && typeof window.__aciLoadAds === "function") {
      window.__aciLoadAds();
    }
  }

  if (!stored()) banner.hidden = false;
  if (accept) accept.addEventListener("click", function () { apply("accepted"); });
  if (reject) reject.addEventListener("click", function () { apply("rejected"); });
  if (settings) settings.addEventListener("click", function (e) {
    e.preventDefault();
    banner.hidden = false;
  });
})();
''')

print("built", OUT)
for name in sorted(os.listdir(OUT)):
    print(" ", name, os.path.getsize(os.path.join(OUT, name)))
print("\nimplied conversion check:")
for n, c, l, v in implied:
    print(f"  {n}: {c} / {l} = {v:.1f}%")
