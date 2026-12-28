"""Does a bigger keyword cost less? The volume-price relationship by vertical."""

PAGES = []

PAGES.append(dict(
    slug="bigger-keywords-cheaper-or-dearer.html",
    title="Does a bigger keyword cost less? UK keyword prices by vertical | Ad Cost Index",
    desc="In car dealing and recruitment the most-searched keyword is the cheapest; in wedding venues it is the dearest. Rank correlations across 461 published UK keyword prices, by industry.",
    body="""
<h1>Does a bigger keyword cost less?</h1>
<p class="lede">In car dealing and in recruitment, the most-searched keyword in the basket is also the cheapest, and the order runs perfectly from one end to the other. In wedding venues the same measurement comes out exactly the other way round. Across 461 published keyword prices, which way it runs is a property of the vertical, not a rule of the market.</p>
<div class="meta"><span>Data: October 2026</span><span>Updated 28 December 2026</span><span>5 min read</span></div>

<div class="keyfig">
<div><b>6 of 19</b><small>Verticals where bigger keywords are cheaper</small></div>
<div><b>4 of 19</b><small>Where bigger keywords are dearer</small></div>
<div><b>9 of 19</b><small>With no clear link either way</small></div>
</div>

<p>"Go after the long tail, it is cheaper" and "the head terms are where the volume is" are both common advice, and the published data says neither travels. Each industry in the index prints every keyword in its basket with its monthly searches and its click price. Rank the keywords by searches, rank them by price, and the two rankings line up in opposite directions depending on which industry you are in.</p>

<h2>How the measurement works</h2>
<div class="box">
<p><strong>Rank correlation</strong> = how closely the order of a basket's keywords by search volume matches their order by click price.</p>
<p>&minus;1.00 means the most-searched keyword is the cheapest and the order is perfectly reversed. +1.00 means the most-searched keyword is the dearest. 0.00 means the two orders are unrelated.</p>
</div>
<p>This is our calculation, not the index's: for each of the 19 baskets we ranked the published keywords by monthly searches and by click price, and took the Spearman rank correlation between the two rankings. Every price and every search volume in it is the index's own October 2026 figure. Baskets run 23 to 25 keywords, so a coefficient here is indicative rather than precise.</p>

<h2>The 19 baskets, ordered by the relationship</h2>
<div class="tablewrap">
<table>
<thead><tr><th>Industry</th><th class="sm-hide">Keywords</th><th>Volume against price</th><th>Reading</th></tr></thead>
<tbody>
<tr><td>Car dealers</td><td class="sm-hide">23</td><td>-1.00</td><td>Bigger is cheaper</td></tr>
<tr><td>Recruitment agencies</td><td class="sm-hide">24</td><td>-1.00</td><td>Bigger is cheaper</td></tr>
<tr><td>Mortgage brokers</td><td class="sm-hide">25</td><td>-0.88</td><td>Bigger is cheaper</td></tr>
<tr><td>B2B SaaS</td><td class="sm-hide">23</td><td>-0.80</td><td>Bigger is cheaper</td></tr>
<tr><td>Lettings agents</td><td class="sm-hide">24</td><td>-0.54</td><td>Bigger is cheaper</td></tr>
<tr><td>Accountants</td><td class="sm-hide">23</td><td>-0.48</td><td>Bigger is cheaper</td></tr>
<tr><td>Builders</td><td class="sm-hide">24</td><td>-0.31</td><td>No clear link</td></tr>
<tr><td>Private GP &amp; medical</td><td class="sm-hide">24</td><td>-0.24</td><td>No clear link</td></tr>
<tr><td>Estate agents</td><td class="sm-hide">25</td><td>-0.14</td><td>No clear link</td></tr>
<tr><td>Insurance brokers</td><td class="sm-hide">24</td><td>+0.00</td><td>No clear link</td></tr>
<tr><td>Solicitors</td><td class="sm-hide">25</td><td>0.00</td><td>No clear link</td></tr>
<tr><td>Roofers</td><td class="sm-hide">25</td><td>+0.02</td><td>No clear link</td></tr>
<tr><td>Private dentists</td><td class="sm-hide">24</td><td>+0.09</td><td>No clear link</td></tr>
<tr><td>Electricians</td><td class="sm-hide">24</td><td>+0.21</td><td>No clear link</td></tr>
<tr><td>Plumbers</td><td class="sm-hide">24</td><td>+0.27</td><td>No clear link</td></tr>
<tr><td>Cosmetic dentistry</td><td class="sm-hide">25</td><td>+0.52</td><td>Bigger is dearer</td></tr>
<tr><td>Conveyancing</td><td class="sm-hide">25</td><td>+0.64</td><td>Bigger is dearer</td></tr>
<tr><td>Personal trainers</td><td class="sm-hide">25</td><td>+0.91</td><td>Bigger is dearer</td></tr>
<tr><td>Wedding venues</td><td class="sm-hide">25</td><td>+1.00</td><td>Bigger is dearer</td></tr>
</tbody>
</table>
</div>
<p class="note">Keyword counts, monthly searches and click prices: Peak Digital UK PPC Index, October 2026, from each industry's published keyword table, accessed 28 December 2026. Rank correlations and the three reading bands are ours: Spearman rank correlation between monthly searches and click price across each basket's published keywords, with &minus;0.40 or lower read as bigger-is-cheaper, +0.40 or higher as bigger-is-dearer, and everything between as no clear link. The bands are our thresholds, not the source's.</p>

<p>Six verticals sit clearly on the bigger-is-cheaper side, four clearly on the bigger-is-dearer side, and nine in between. The median basket is exactly flat at 0.00. Whatever governs the price of a keyword in these baskets, it is not size on its own.</p>

<h2>Where bigger is cheaper</h2>
<p>Car dealing is the cleanest case: 23 keywords, a rank correlation of &minus;1.00. The biggest term in the basket is "cars ni used", 368,000 searches a month at &pound;0.52. The smallest is "finance on a car", 90,500 searches at &pound;13.48, twenty-six times the price for a quarter of the volume.</p>
<p>Recruitment agencies match it at &minus;1.00: "agencies recruitment near me" at 40,500 searches and &pound;1.15 against "recruitment agency london" at 22,200 and &pound;2.05. Mortgage brokers run &minus;0.88, from "mortgage lenders rates" at 135,000 searches and &pound;1.13 to "top uk mortgage rates" at 33,100 and &pound;1.71. B2B SaaS (&minus;0.80), lettings agents (&minus;0.54) and accountants (&minus;0.48) are the same shape.</p>
<p>Our reading of those baskets: the high-volume terms are broad price-checking and comparison queries, and the narrow terms name a product, a place or a transaction with money in it. The market prices the second group, and the first group's volume is not something advertisers are fighting over.</p>

<h2>Where bigger is dearer</h2>
<p>Wedding venues is the mirror image, at +1.00 across 25 keywords. The most-searched term, "venue for a wedding" at 60,500 searches, is the dearest in the basket at &pound;2.08; the least-searched, "wedding venue london city" at 6,600, is the cheapest at &pound;1.54. Personal trainers (+0.91), conveyancing (+0.64) and cosmetic dentistry (+0.52) follow the same direction.</p>
<p>Here the high-volume term is the buying term. Somebody searching for a venue for a wedding is the customer, and there are enough advertisers chasing that one phrase to make it the most expensive thing in a cheap basket.</p>

<h2>Where there is no link at all</h2>
<p>Nine baskets show no clear relationship. Insurance broking is the extreme and the easiest to explain: all 24 of its keywords cost &pound;6.96, so there is no order to correlate and the coefficient is 0.00 by construction. Plumbers (+0.27), electricians (+0.21) and private dentists (+0.09) are genuinely mixed: in those baskets a cheap term and an expensive term sit at similar volumes, and something other than size decides the price.</p>

<h2>What to do with it</h2>
<p>Do not carry the rule across verticals. In car dealing, recruitment and mortgage broking the cheap clicks are on the biggest terms, so a budget that chases volume gets more clicks for the money and fewer of the ones that carry intent. In wedding venues and personal training the buying terms are the big ones, so chasing volume means paying the highest price in the basket.</p>
<p>The published keyword tables tell you which case you are in before you spend anything. Read the three or four dearest keywords in your vertical, and the three or four most-searched, and see whether they are the same words.</p>

<h2>What this does not tell you</h2>
<p>Baskets run 23 to 25 keywords and often contain near-identical variants at identical prices, as the insurance and car-dealer baskets do. A coefficient of &plusmn;1.00 in a list like that means the ordering is monotonic, which is a weaker statement than it sounds.</p>
<p>It is one month of data, October 2026, and the baskets are the top keywords by volume, so the volume range inside each basket is narrow. A correlation says nothing about cause: it describes how the market has priced two properties of a set of words, not what would happen if you bid on one of them.</p>

<div class="cta">
<h2>Want your keywords ordered this way?</h2>
<p>Send your keyword list with its search volumes and click prices. I will show you whether your vertical rewards volume or specificity, and which of your keywords are carrying the price without carrying the intent.</p>
<p><a class="btn" href="contact.html">Get in touch</a></p>
</div>

<h2>Sources</h2>
<ul>
<li>Keyword lists, monthly searches and click prices for 461 keywords across 19 UK industries: Peak Digital UK PPC Index, October 2026, from each industry's published keyword table, accessed 28 December 2026.</li>
<li>Rank correlations, the three reading bands and the counts of verticals in each: ours, calculated from the published lists and labelled as such beside the table.</li>
<li>Basket selection rule and keyword counts: Peak Digital UK PPC Index methodology page, October 2026.</li>
</ul>
<p class="note">Related: <a href="index.html">the monthly index</a>, <a href="what-is-in-a-uk-ad-cost-basket.html">what is actually in the basket</a>, <a href="one-keyword-basket-two-click-prices.html">the two averages of one basket</a>.</p>
""",
))
