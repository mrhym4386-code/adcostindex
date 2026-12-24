"""One keyword basket, two click prices: what averaging does to a UK click benchmark."""

PAGES = []

PAGES.append(dict(
    slug="one-keyword-basket-two-click-prices.html",
    title="One keyword basket, two click prices | Ad Cost Index",
    desc="The UK PPC Index publishes two click prices per industry from the same 23 to 25 keywords. In October 2026 the flat average was higher in 12 of 19 industries, by up to 2.7 times.",
    body="""
<h1>One keyword basket, two click prices</h1>
<p class="lede">The UK PPC Index publishes two click prices for each industry from the same small basket of keywords: one weighted by search volume, one a flat average of the same terms. In October 2026 the flat average was the higher of the two in 12 of 19 industries, and in B2B SaaS it was 2.7 times the weighted figure. Which one your account is measured against decides whether your click price looks ordinary or expensive.</p>
<div class="meta"><span>Data: October 2026</span><span>Updated 24 December 2026</span><span>7 min read</span></div>

<div class="keyfig">
<div><b>12 of 19</b><small>Industries where the flat average is higher</small></div>
<div><b>2.7&times;</b><small>B2B SaaS: &pound;14.93 against &pound;5.46</small></div>
<div><b>&minus;&pound;2.25</b><small>Conveyancing, the widest gap the other way</small></div>
</div>

<p>Every table on this site quotes one number per industry, and that number is a choice. The index behind it reports two averages of the same keywords, and the two disagree in most industries. That matters when you hold your own click price against a published benchmark: a gap that looks like overspending can be nothing more than the difference between averaging by search volume and averaging every keyword equally.</p>

<h2>What the two numbers are</h2>
<div class="box">
<p><strong>Volume-weighted click price</strong> = each keyword's price multiplied by its monthly searches, summed, divided by the total searches.</p>
<p><strong>Flat-average click price</strong> = the keyword prices summed and divided by the number of keywords.</p>
</div>
<p>The first is what an advertiser's spend actually looks like: a term with 165,000 searches a month carries far more weight than one with 2,400. The second is the price of the typical keyword in the basket, with every keyword counting once.</p>
<p>The index publishes the volume-weighted figure as its head-CPC and the flat average as its tail-CPC, described on its methodology page as what advertisers competing further into the long tail pay. The same methodology page defines the tail figure as the arithmetic mean across the same sample, and each industry's published keyword table reproduces both figures exactly from that one basket. Read that way, the gap between the two is not a comparison of two keyword sets. It is the weight that search volume carries in one of them and not the other.</p>
<p>Every other table on this site uses the volume-weighted figure, because that is the one that matches what a budget buys. This page is about what changes when you use the other.</p>

<h2>The whole index, both ways</h2>
<div class="tablewrap">
<table>
<thead><tr><th>Industry</th><th>Volume-weighted</th><th>Flat average</th><th>Difference</th><th class="sm-hide">Flat &divide; weighted</th><th>Keywords</th></tr></thead>
<tbody>
<tr><td>B2B SaaS</td><td>&pound;5.46</td><td>&pound;14.93</td><td>+&pound;9.47</td><td class="sm-hide">2.73&times;</td><td>23</td></tr>
<tr><td>Solicitors</td><td>&pound;16.70</td><td>&pound;20.17</td><td>+&pound;3.47</td><td class="sm-hide">1.21&times;</td><td>25</td></tr>
<tr><td>Builders</td><td>&pound;4.44</td><td>&pound;7.81</td><td>+&pound;3.37</td><td class="sm-hide">1.76&times;</td><td>24</td></tr>
<tr><td>Private GP &amp; medical</td><td>&pound;8.96</td><td>&pound;11.05</td><td>+&pound;2.09</td><td class="sm-hide">1.23&times;</td><td>24</td></tr>
<tr><td>Car dealers</td><td>&pound;1.54</td><td>&pound;3.27</td><td>+&pound;1.74</td><td class="sm-hide">2.12&times;</td><td>24</td></tr>
<tr><td>Accountants</td><td>&pound;15.44</td><td>&pound;16.26</td><td>+&pound;0.82</td><td class="sm-hide">1.05&times;</td><td>23</td></tr>
<tr><td>Roofers</td><td>&pound;5.15</td><td>&pound;5.66</td><td>+&pound;0.51</td><td class="sm-hide">1.10&times;</td><td>25</td></tr>
<tr><td>Private dentists</td><td>&pound;3.90</td><td>&pound;4.30</td><td>+&pound;0.40</td><td class="sm-hide">1.10&times;</td><td>24</td></tr>
<tr><td>Estate agents</td><td>&pound;1.58</td><td>&pound;1.77</td><td>+&pound;0.20</td><td class="sm-hide">1.12&times;</td><td>25</td></tr>
<tr><td>Recruitment agencies</td><td>&pound;1.66</td><td>&pound;1.79</td><td>+&pound;0.12</td><td class="sm-hide">1.08&times;</td><td>24</td></tr>
<tr><td>Mortgage brokers</td><td>&pound;1.40</td><td>&pound;1.49</td><td>+&pound;0.08</td><td class="sm-hide">1.06&times;</td><td>25</td></tr>
<tr><td>Lettings agents</td><td>&pound;2.80</td><td>&pound;2.87</td><td>+&pound;0.07</td><td class="sm-hide">1.03&times;</td><td>24</td></tr>
<tr><td>Insurance brokers</td><td>&pound;6.96</td><td>&pound;6.96</td><td>&pound;0.00</td><td class="sm-hide">1.00&times;</td><td>24</td></tr>
<tr><td>Wedding venues</td><td>&pound;1.98</td><td>&pound;1.89</td><td>&minus;&pound;0.08</td><td class="sm-hide">0.95&times;</td><td>25</td></tr>
<tr><td>Plumbers</td><td>&pound;4.87</td><td>&pound;4.76</td><td>&minus;&pound;0.11</td><td class="sm-hide">0.98&times;</td><td>24</td></tr>
<tr><td>Cosmetic dentistry</td><td>&pound;3.42</td><td>&pound;3.06</td><td>&minus;&pound;0.36</td><td class="sm-hide">0.89&times;</td><td>25</td></tr>
<tr><td>Electricians</td><td>&pound;2.59</td><td>&pound;2.00</td><td>&minus;&pound;0.59</td><td class="sm-hide">0.77&times;</td><td>24</td></tr>
<tr><td>Personal trainers</td><td>&pound;7.49</td><td>&pound;6.89</td><td>&minus;&pound;0.60</td><td class="sm-hide">0.92&times;</td><td>25</td></tr>
<tr><td>Conveyancing</td><td>&pound;15.22</td><td>&pound;12.98</td><td>&minus;&pound;2.25</td><td class="sm-hide">0.85&times;</td><td>25</td></tr>
</tbody>
</table>
</div>
<p class="note">Both click prices: Peak Digital UK PPC Index, October 2026, taken from each industry's own index page. Difference, ratio and keyword count are ours: the flat average minus the volume-weighted average, the flat average divided by it, and the size of that industry's published basket. Both averages cover the same keywords, so the difference measures weighting rather than a different keyword selection.</p>

<p>Twelve industries sit on one side of the line and six on the other, with insurance brokers identical at &pound;6.96 whichever way you average. Most of the gaps are small enough to ignore: lettings agents differ by seven pence, mortgage brokers by eight. Three are not small. In B2B SaaS the flat average is 2.73 times the weighted one, in car dealers 2.12 times and in builders 1.76 times. Those are the industries where the expensive keywords in the basket are also the quiet ones.</p>

<h2>Why B2B SaaS splits widest</h2>
<p>Here is the same basket, keyword by keyword, as the index publishes it. Five of the 23 terms, with their monthly UK searches and click prices:</p>
<div class="tablewrap">
<table>
<thead><tr><th>Keyword</th><th>Monthly searches</th><th>Click price</th></tr></thead>
<tbody>
<tr><td>accounting software quickbooks</td><td>165,000</td><td>&pound;1.85</td></tr>
<tr><td>crm software zoho</td><td>14,800</td><td>&pound;3.83</td></tr>
<tr><td>accounting xero software</td><td>8,100</td><td>&pound;4.15</td></tr>
<tr><td>crm management software</td><td>8,100</td><td>&pound;22.70</td></tr>
<tr><td>management software project</td><td>6,600</td><td>&pound;23.46</td></tr>
</tbody>
</table>
</div>
<p class="note">Keywords, monthly searches and click prices: Peak Digital UK PPC Index, B2B SaaS page, October 2026, five of the 23 tracked keywords.</p>
<p>One term holds most of the demand and is the cheapest thing in the basket: &pound;1.85 on 165,000 searches. The CRM terms, which are where the money is, sit on 8,100 searches at &pound;22.70. Weight by volume and the &pound;1.85 term drags the average down to &pound;5.46. Average flat and the &pound;22.70 terms count exactly as much as the &pound;1.85 one, which lifts the figure to &pound;14.93. Same keywords, same month, same market. The only thing that changed is what the word "average" is doing.</p>

<h2>Where the flat average runs lower</h2>
<p>Conveyancing is the mirror image, and it holds the widest gap in the other direction, &pound;2.25. There the highest-volume terms are the dear ones: "conveyancing solicitors" and its ten near-identical variants at 9,900 searches and &pound;18.05 each, against "get conveyancing quotes" at 2,400 searches and &pound;26.91, the dearest single keyword in that basket. Because the volume sits on the &pound;18.05 terms, weighting by search volume lifts the average to &pound;15.22, while the flat mean is pulled down by the cheaper middle of the list, the &pound;6.82 to &pound;9.80 terms that make up most of the keyword count.</p>
<p>The lesson generalises: a wide gap between the two figures says the basket's prices and its search volumes are pointing in different directions. It says nothing about whether the market is expensive.</p>

<h2>Using this when you compare your account to a benchmark</h2>
<p>Three checks, in order.</p>
<p><strong>Match the method before you compare.</strong> Your account's real click price is spend divided by clicks, which is volume-weighted, because the clicks you paid for are the weights. Hold that against a flat-average benchmark and you will usually look cheaper than you are, since the flat average is the higher of the two in 12 of these 19 industries. In B2B SaaS the same keywords give &pound;5.46 and &pound;14.93. An account at &pound;9 would look 65% above the weighted benchmark and 40% below the flat one, without a single thing about it changing.</p>
<p><strong>Check the basket, not just the number.</strong> These baskets run 23 to 25 keywords, selected by monthly search volume, with brand terms excluded because they would dominate a volume-weighted mean. A benchmark built on a different selection is a different measurement, however similar the headline looks.</p>
<p><strong>Use the keyword table for a single term.</strong> If you want to know whether &pound;22 for a CRM search is reasonable, an industry average will not tell you. The per-keyword prices with their search volumes will, and they are published alongside both averages.</p>

<h2>What this does not tell you</h2>
<p>Neither figure is a price you can buy at. Both are averages of a fixed basket of high-volume commercial keywords, and your account's keyword mix is not that basket. The auction price for your own term is set by who else is bidding on it, and no index can see that.</p>
<p>It is also one index and one month. The aggregate volume-weighted click across the 19 industries was &pound;4.53 in October 2026, down 1.2% on September, and both averages move month to month: the flat average is not a stable multiplier of the weighted one. Treat the ratio in the table as a description of October 2026, not as a conversion factor you can apply to next month's figures.</p>
<p>What the table does show is that a benchmark without its method attached is only half a benchmark. When you see a UK click price quoted somewhere, the first question is which average it is.</p>

<div class="cta">
<h2>Want your account measured both ways?</h2>
<p>Send your last three months of spend, clicks and your top keywords. I will show the volume-weighted and flat averages for your own account, and where the benchmark you are using actually sits.</p>
<p><a class="btn" href="contact.html">Get in touch</a></p>
</div>

<h2>Sources</h2>
<ul>
<li>Volume-weighted and flat-average click prices for 19 UK industries, and the keyword samples behind them: Peak Digital UK PPC Index, October 2026, from each industry's index page, accessed 24 December 2026.</li>
<li>Definitions of head-CPC and tail-CPC, basket selection and the brand-term exclusion: Peak Digital UK PPC Index methodology page, October 2026, accessed 24 December 2026.</li>
<li>B2B SaaS and conveyancing keyword rows, monthly searches and click prices: Peak Digital UK PPC Index, B2B SaaS and conveyancing pages, October 2026, accessed 24 December 2026.</li>
<li>Aggregate UK click of &pound;4.53 and the 1.2% month-on-month change: Peak Digital UK PPC Index, October 2026.</li>
<li>Difference, ratio, keyword counts and the 65%/40% illustration: ours, calculated from the figures above and labelled as such beside the table.</li>
</ul>
<p class="note">Related: <a href="index.html">the monthly index</a>, <a href="break-even-conversion-rate-by-industry.html">the conversion rate you need to break even</a>, <a href="cost-per-lead-uk.html">cost per lead by sector</a>.</p>
""",
))
