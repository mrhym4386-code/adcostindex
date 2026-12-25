"""How much UK click prices move: the 24-month range in every vertical."""

PAGES = []

PAGES.append(dict(
    slug="uk-click-price-volatility-24-months.html",
    title="How much UK click prices move in two years | Ad Cost Index",
    desc="Every UK industry in the PPC Index swung by at least a third between its 24-month low and high. Mortgage brokers moved 145.7%; four verticals sit at their high in October 2026.",
    body="""
<h1>How much UK click prices move in two years</h1>
<p class="lede">Every industry in the UK PPC Index has swung by at least a third between its own 24-month low and high, and four of the nineteen are sitting at their high in October 2026. A click-price benchmark without a date on it is not a benchmark.</p>
<div class="meta"><span>Data: November 2024 to October 2026</span><span>Updated 25 December 2026</span><span>6 min read</span></div>

<div class="keyfig">
<div><b>35.5%</b><small>Smallest 24-month swing: private dentists</small></div>
<div><b>145.7%</b><small>Largest: mortgage brokers, &pound;0.92 to &pound;2.26</small></div>
<div><b>4 of 19</b><small>At their 24-month high in October 2026</small></div>
</div>

<p>The rest of this site quotes one month: October 2026. That is the right way to compare industries against each other, and the wrong way to set a budget, because a click price that is quiet this month was somewhere else entirely a year ago. The index publishes a 24-month monthly series for each industry, so the size of those moves can be measured instead of guessed at.</p>

<h2>What the series contains</h2>
<p>Each industry page links a CSV with one row per month since November 2024: the volume-weighted click price, the flat average of the same basket, the basket's total monthly search volume and the number of keywords in the basket. That is 24 monthly observations per industry, and 456 in total.</p>
<p>For this page we took the volume-weighted click price for each industry, found its lowest and highest month across the 24, and placed October 2026 between them. Nothing is modelled: the low and high are months that were published, and the swing is one minus the other.</p>

<h2>The range in every vertical</h2>
<div class="tablewrap">
<table>
<thead><tr><th>Industry</th><th>24-month low</th><th>24-month high</th><th>Swing</th><th class="sm-hide">October 2026 in range</th><th>October 2026</th></tr></thead>
<tbody>
<tr><td>Mortgage brokers</td><td>&pound;0.92</td><td>&pound;2.26</td><td>145.7%</td><td class="sm-hide">36%</td><td>&pound;1.40</td></tr>
<tr><td>Cosmetic dentistry</td><td>&pound;1.91</td><td>&pound;4.33</td><td>126.7%</td><td class="sm-hide">62%</td><td>&pound;3.42</td></tr>
<tr><td>Accountants</td><td>&pound;7.18</td><td>&pound;15.44</td><td>115.0%</td><td class="sm-hide">100%</td><td>&pound;15.44</td></tr>
<tr><td>Lettings agents</td><td>&pound;1.33</td><td>&pound;2.80</td><td>110.5%</td><td class="sm-hide">100%</td><td>&pound;2.80</td></tr>
<tr><td>Private GP &amp; medical</td><td>&pound;8.55</td><td>&pound;15.29</td><td>78.8%</td><td class="sm-hide">6%</td><td>&pound;8.96</td></tr>
<tr><td>B2B SaaS</td><td>&pound;5.04</td><td>&pound;9.00</td><td>78.6%</td><td class="sm-hide">11%</td><td>&pound;5.46</td></tr>
<tr><td>Builders</td><td>&pound;3.40</td><td>&pound;6.07</td><td>78.5%</td><td class="sm-hide">39%</td><td>&pound;4.44</td></tr>
<tr><td>Electricians</td><td>&pound;1.53</td><td>&pound;2.59</td><td>69.3%</td><td class="sm-hide">100%</td><td>&pound;2.59</td></tr>
<tr><td>Estate agents</td><td>&pound;0.94</td><td>&pound;1.58</td><td>68.1%</td><td class="sm-hide">100%</td><td>&pound;1.58</td></tr>
<tr><td>Conveyancing</td><td>&pound;11.29</td><td>&pound;17.77</td><td>57.4%</td><td class="sm-hide">61%</td><td>&pound;15.22</td></tr>
<tr><td>Personal trainers</td><td>&pound;5.46</td><td>&pound;8.22</td><td>50.5%</td><td class="sm-hide">74%</td><td>&pound;7.49</td></tr>
<tr><td>Roofers</td><td>&pound;3.84</td><td>&pound;5.55</td><td>44.5%</td><td class="sm-hide">77%</td><td>&pound;5.15</td></tr>
<tr><td>Wedding venues</td><td>&pound;1.61</td><td>&pound;2.30</td><td>42.9%</td><td class="sm-hide">54%</td><td>&pound;1.98</td></tr>
<tr><td>Insurance brokers</td><td>&pound;6.18</td><td>&pound;8.62</td><td>39.5%</td><td class="sm-hide">32%</td><td>&pound;6.96</td></tr>
<tr><td>Car dealers</td><td>&pound;1.24</td><td>&pound;1.72</td><td>38.7%</td><td class="sm-hide">63%</td><td>&pound;1.54</td></tr>
<tr><td>Solicitors</td><td>&pound;13.30</td><td>&pound;18.41</td><td>38.4%</td><td class="sm-hide">67%</td><td>&pound;16.70</td></tr>
<tr><td>Recruitment agencies</td><td>&pound;1.24</td><td>&pound;1.70</td><td>37.1%</td><td class="sm-hide">91%</td><td>&pound;1.66</td></tr>
<tr><td>Plumbers</td><td>&pound;4.08</td><td>&pound;5.58</td><td>36.8%</td><td class="sm-hide">53%</td><td>&pound;4.87</td></tr>
<tr><td>Private dentists</td><td>&pound;3.07</td><td>&pound;4.16</td><td>35.5%</td><td class="sm-hide">76%</td><td>&pound;3.90</td></tr>
</tbody>
</table>
</div>
<p class="note">Monthly volume-weighted click prices for 19 UK industries, November 2024 to October 2026: Peak Digital UK PPC Index, from each industry's published 24-month CSV. Low, high, swing and position in range are ours: the lowest and highest of the 24 published monthly values, the difference as a share of the low, and where October 2026 sits between them. The index's own sample size varies month to month, from 8 to 25 keywords depending on the vertical and the month, so part of any move is a change in the basket rather than the price of the same keywords.</p>

<p>Read the swing column first. The calmest vertical in the index, private dentistry, moved 35.5% between its low and high: &pound;3.07 in January 2026 against &pound;4.16 in July 2026. The wildest, mortgage broking, went from &pound;0.92 in February 2025 to &pound;2.26 in July 2026, a swing of 145.7%. The median vertical moved 57.4%.</p>
<p>That is not noise around a stable level. It is the ordinary behaviour of a small auction measured with a fixed keyword basket: a competitor enters or leaves, a lender or a manufacturer runs a promotion, a season turns over, and the clearing price moves.</p>

<h2>Where each vertical sits right now</h2>
<p>Four industries are at their 24-month high in October 2026: accountants at &pound;15.44, lettings agents at &pound;2.80, electricians at &pound;2.59 and estate agents at &pound;1.58. Recruitment agencies are at 91% of their range. At the other end, private GP and medical sits at 6% of its range, &pound;8.96 against a low of &pound;8.55 and a high of &pound;15.29, and B2B SaaS at 11%.</p>
<p>For a buyer this changes what a click is worth. An electrician paying &pound;2.59 today is paying the most their auction has ever charged, up from &pound;1.53 in August 2026. The same click in the same vertical cost 41% less ten weeks earlier. Nothing about the job changed; the auction did.</p>

<h2>Why the year-on-year figure can hide the move</h2>
<p>The index publishes a year-on-year change for every vertical, and it is easy to read that as stability. It is not the same measurement. Solicitors are down 3.2% on the year, which sounds like a flat market, yet their click price has been as low as &pound;13.30 and as high as &pound;18.41 inside the same two years, a 38.4% swing. Private GP and medical is down 19.8% on the year and still 78.8% above its own 24-month low.</p>
<p>A year-on-year comparison takes two points out of 24. The range uses all of them, which is what a budget has to survive.</p>

<h2>What to do with this</h2>
<p>Set the budget from the range, not the snapshot. If a click can cost 40% more than it does today without anything changing in your business, the conversion rate that makes the channel work has to hold at the top of that range, not the middle. That is the same arithmetic as the break-even page, run on the worst month rather than this one.</p>
<p>Re-run it quarterly. Every vertical here moved by at least a third within two years, which is faster than most annual planning cycles; a click price copied into a spreadsheet last January is a guess about a market that has since moved.</p>
<p>And check where in the range you are buying. Buying at the bottom of a range is not a strategy, but knowing you are at the top of one is a reason to look at the conversion rate before the budget.</p>

<h2>What this does not tell you</h2>
<p>The basket is not fixed. Sample sizes in the published series run from 8 to 25 keywords, so some of every move is a different set of keywords being averaged, and the index does not publish a like-for-like series that removes that effect. Treat the swing as the size of the movement a buyer faces, not as a clean measurement of one keyword's price history.</p>
<p>It is also one index, one country and 24 months. A longer window would show larger ranges; a shorter one would show smaller. And a range is a description of the past, not a forecast: nothing here says a vertical at its high will fall back.</p>

<div class="cta">
<h2>Want your own account put against the range?</h2>
<p>Send your vertical, your spend and your click-to-customer rate. I will tell you what your cost per customer looks like at the low, the middle and the high of your industry's range, and whether the account still works at the top.</p>
<p><a class="btn" href="contact.html">Get in touch</a></p>
</div>

<h2>Sources</h2>
<ul>
<li>Monthly volume-weighted click prices, flat-average click prices, basket search volumes and sample sizes for 19 UK industries, November 2024 to October 2026: Peak Digital UK PPC Index, from each industry's published 24-month CSV, accessed 25 December 2026.</li>
<li>Year-on-year changes quoted for solicitors and private GP and medical: Peak Digital UK PPC Index, October 2026, each industry's index page.</li>
<li>24-month low, high, swing, median swing and position in range: ours, calculated from the published monthly series and labelled as such beside the table.</li>
</ul>
<p class="note">Related: <a href="index.html">the monthly index</a>, <a href="one-keyword-basket-two-click-prices.html">the two averages of one keyword basket</a>, <a href="break-even-conversion-rate-by-industry.html">the conversion rate you need to break even</a>.</p>
""",
))
