"""Is there a season for UK click prices? Two years of monthly prices, compared."""

PAGES = []

PAGES.append(dict(
    slug="is-there-a-season-for-uk-click-prices.html",
    title="Is there a season for UK click prices? | Ad Cost Index",
    desc="Two years of monthly UK click prices, month by month: the median vertical's seasonal pattern agreed with itself at only +0.19. Five repeat clearly, four repeat in reverse.",
    body="""
<h1>Is there a season for UK click prices?</h1>
<p class="lede">If UK clicks had a season, the dearest month would fall in the same place each year. In most of the index it does not: the median vertical's month-by-month price pattern agreed with itself between the two years at only +0.19. Five verticals repeat clearly, four repeat in reverse, and the rest are noise.</p>
<div class="meta"><span>Data: November 2024 to October 2026</span><span>Updated 29 December 2026</span><span>5 min read</span></div>

<div class="keyfig">
<div><b>+0.19</b><small>Median agreement between the two years' monthly pattern</small></div>
<div><b>5 of 19</b><small>Verticals where the pattern clearly repeated</small></div>
<div><b>38%</b><small>Median spread between a vertical's cheapest and dearest month</small></div>
</div>

<p>"Wait for the cheap month" is advice that assumes a cheap month exists and comes back. The index now has 24 months of monthly click prices for each industry, which is exactly enough to test the assumption: two observations of every calendar month, one in each year, and a check on whether the two line up.</p>

<h2>How this is measured</h2>
<p>For each vertical, take the twelve calendar months and their click price in the first year (November 2024 to October 2025) and again in the second (November 2025 to October 2026). Rank the months by price within each year, then correlate the two rankings.</p>
<p>A result near +1.00 means the year repeats: the dearest month in year one is the dearest in year two, and the order holds all the way down. Near zero means the two years are unrelated. Below zero means the pattern inverts. The calculation is ours; the prices are the index's own published monthly series.</p>

<h2>The pattern, vertical by vertical</h2>
<div class="tablewrap">
<table>
<thead><tr><th>Industry</th><th>Year-on-year agreement</th><th>Dearest month, year one &rarr; year two</th><th class="sm-hide">Spread within each year</th></tr></thead>
<tbody>
<tr><td>Lettings agents</td><td>+0.82</td><td>Jul &rarr; Oct</td><td class="sm-hide">40% / 84%</td></tr>
<tr><td>Personal trainers</td><td>+0.81</td><td>Sep &rarr; Sep</td><td class="sm-hide">32% / 48%</td></tr>
<tr><td>Wedding venues</td><td>+0.63</td><td>Dec &rarr; Dec</td><td class="sm-hide">40% / 39%</td></tr>
<tr><td>Accountants</td><td>+0.57</td><td>Jun &rarr; Oct</td><td class="sm-hide">34% / 99%</td></tr>
<tr><td>Cosmetic dentistry</td><td>+0.52</td><td>Jul &rarr; Nov</td><td class="sm-hide">25% / 127%</td></tr>
<tr><td>Electricians</td><td>+0.40</td><td>Nov &rarr; Oct</td><td class="sm-hide">22% / 69%</td></tr>
<tr><td>Private dentists</td><td>+0.38</td><td>Jul &rarr; Jul</td><td class="sm-hide">15% / 36%</td></tr>
<tr><td>Mortgage brokers</td><td>+0.34</td><td>Oct &rarr; Jul</td><td class="sm-hide">86% / 113%</td></tr>
<tr><td>Private GP &amp; medical</td><td>+0.20</td><td>Jul &rarr; Jun</td><td class="sm-hide">48% / 71%</td></tr>
<tr><td>Recruitment agencies</td><td>+0.19</td><td>Nov &rarr; May</td><td class="sm-hide">37% / 26%</td></tr>
<tr><td>Estate agents</td><td>+0.16</td><td>Sep &rarr; Oct</td><td class="sm-hide">58% / 32%</td></tr>
<tr><td>Solicitors</td><td>+0.10</td><td>Sep &rarr; Jul</td><td class="sm-hide">38% / 13%</td></tr>
<tr><td>Plumbers</td><td>+0.05</td><td>Dec &rarr; Sep</td><td class="sm-hide">26% / 28%</td></tr>
<tr><td>Conveyancing</td><td>+0.03</td><td>Aug &rarr; Nov</td><td class="sm-hide">54% / 37%</td></tr>
<tr><td>Insurance brokers</td><td>+0.03</td><td>Sep &rarr; Nov</td><td class="sm-hide">40% / 12%</td></tr>
<tr><td>Roofers</td><td>&minus;0.32</td><td>May &rarr; Jan</td><td class="sm-hide">38% / 31%</td></tr>
<tr><td>Builders</td><td>&minus;0.36</td><td>Mar &rarr; May</td><td class="sm-hide">19% / 78%</td></tr>
<tr><td>Car dealers</td><td>&minus;0.49</td><td>Nov &rarr; Apr</td><td class="sm-hide">29% / 27%</td></tr>
<tr><td>B2B SaaS</td><td>&minus;0.64</td><td>Oct &rarr; Jan</td><td class="sm-hide">56% / 74%</td></tr>
</tbody>
</table>
</div>
<p class="note">Monthly volume-weighted click prices, November 2024 to October 2026: Peak Digital UK PPC Index, from each industry's published 24-month CSV, accessed 29 December 2026. The agreement column is ours: Spearman rank correlation between the twelve calendar months' click prices in the first year and the same months in the second. Dearest months are the highest published monthly price in each year, and the spread is the highest month against the lowest within that year. Twelve pairs is a small sample, so treat these coefficients as a description of two years rather than an estimate of a seasonal pattern.</p>

<p>Five verticals repeat clearly: lettings agents at +0.82, personal trainers at +0.81, wedding venues at +0.63, accountants at +0.57 and cosmetic dentistry at +0.52. Personal trainers put their dearest month in September both years; wedding venues in December both years.</p>
<p>Four verticals do the opposite. B2B SaaS at &minus;0.64 had its dearest month in October of the first year and January of the second. Car dealers (&minus;0.49), builders (&minus;0.36) and roofers (&minus;0.32) are the same shape: what was expensive became cheap, and the other way round.</p>
<p>The remaining ten sit between &minus;0.3 and +0.4, which is where a relationship has stopped being visible at this sample size.</p>

<h2>Why the spread matters more than the season</h2>
<p>Even the most seasonal vertical moves far more within a year than any month-to-month pattern could be worth to a budget. The median vertical's dearest month is 38% above its cheapest, and the range runs from 12% to 127%: cosmetic dentistry's second year went from &pound;1.91 in January to &pound;4.33 in November.</p>
<p>So the practical question is not "which month is cheap" but "how far can the price move before I need to re-run the arithmetic". A budget built on a 38% swing has to survive the top of it, which is the same point as the 24-month range page, compressed into one year.</p>

<h2>What to do with it</h2>
<p>Do not hold budget back for a cheap month unless your vertical is one of the five that repeat. In the rest, the month you are waiting for is as likely to be the dearest as the cheapest, and you have given up twelve months of trading to find out.</p>
<p>If your vertical is in the repeating group, the pattern is still only two years old. A seasonal plan needs three or four years before it is worth more than the cost of the clicks it defers.</p>
<p>Where the data is genuinely useful is in expectation setting: a 38% swing inside a year is normal in these baskets, so a cost per customer that moves by a third from one quarter to the next is not necessarily a failing account. It may be the month.</p>

<h2>What this does not tell you</h2>
<p>Two years and twelve month-pairs is a small sample. A rank correlation over twelve points can move a long way on one unusual month, and the baskets' keyword composition changes between months, so part of any month-to-month move is a different set of words being averaged.</p>
<p>This is also not a seasonal decomposition. It asks whether the order of the months repeats, not whether a month is expensive after adjusting for trend, and a vertical with a strong upward trend can produce a low coefficient for that reason alone.</p>

<div class="cta">
<h2>Want your account checked for season?</h2>
<p>Send two years of monthly spend, clicks and conversions. I will show you whether your cost per customer has a season of its own, or whether it is following the auction rather than the calendar.</p>
<p><a class="btn" href="contact.html">Get in touch</a></p>
</div>

<h2>Sources</h2>
<ul>
<li>Monthly volume-weighted click prices for 19 UK industries, November 2024 to October 2026: Peak Digital UK PPC Index, from each industry's published 24-month CSV, accessed 29 December 2026.</li>
<li>Year-on-year rank correlations, dearest months and within-year spreads: ours, calculated from the published monthly series and labelled as such beside the table.</li>
</ul>
<p class="note">Related: <a href="index.html">the monthly index</a>, <a href="uk-click-price-volatility-24-months.html">how far click prices move in two years</a>, <a href="uk-search-demand-and-click-prices.html">fewer searches, dearer clicks</a>.</p>
""",
))
