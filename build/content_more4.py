"""Trust pages: editorial policy, author, terms."""

PAGES = []

PAGES.append(dict(
    slug="editorial-policy.html",
    title="Editorial policy and corrections | Ad Cost Index",
    desc="How the Ad Cost Index sources its figures, what we do with derived numbers, how corrections work, and who pays for the site.",
    body="""
<h1>Editorial policy</h1>
<p class="lede">What this site does with numbers, what it refuses to do, and how to get something corrected.</p>
<div class="meta"><span>Applies to every page</span><span>Last updated 21 December 2026</span></div>

<h2>What we publish</h2>
<p>The Ad Cost Index records what paid search and paid social cost in the UK, by industry, and what those clicks and impressions turn into. Every figure on the site is one of two things: a number published by someone else, attributed to them with the month it was published, or a number we calculated, labelled as ours with the assumption printed beside it.</p>

<h2>Sourcing standard</h2>
<ul>
<li><strong>Attribution, not aggregation.</strong> When we quote a click price, a cost per lead or a management fee, the page names the publisher and the month. If two sources disagree, the page says so rather than averaging them into a number nobody published.</li>
<li><strong>Primary sources first.</strong> Where a benchmark set states its own method, we reproduce that method in the note under the table, including its known distortions. The Upscale Lead Marketing lead costs, for example, are converted from US figures at 77p to the dollar, and we say so every time we use them.</li>
<li><strong>No invented numbers.</strong> We do not publish case studies, client results, testimonials or survey findings that we cannot point to. If a figure would make a page stronger and we cannot source it, the page is weaker, and it stays that way.</li>
<li><strong>Derived figures are marked.</strong> Anything we calculate &mdash; cost per enquiry, clicks per &pound;1,000, the conversion rate a price implies &mdash; is labelled "ours" in the note under the table, with the assumption and the input stated.</li>
<li><strong>Date stamping.</strong> Click prices move monthly. Every page carries the month of the data it uses and the date it was last updated. A page that has not been refreshed for a new month says which month it is still on.</li>
</ul>

<h2>How the index is compiled</h2>
<p>Each month we collect the published UK click-price and cost-per-lead benchmarks available for the industries covered, record the month-on-month and year-on-year movement where the publisher reports it, and translate the prices into the two figures a business owner can use: what an enquiry costs and what a booked job costs. The arithmetic is simple by design, so a reader can check it with a calculator.</p>

<h2>Corrections</h2>
<p>If a figure on this site is wrong, tell us and it will be checked against the original source and corrected. Corrections to numbers are noted on the page with the date, rather than quietly edited, because a benchmark site that changes numbers silently is worth nothing. Substantive corrections change the "last updated" date at the top of the page.</p>

<h2>Independence and funding</h2>
<p>No business pays to appear in the index, to be ranked, or to have a figure adjusted. The site carries advertising served by Google AdSense; the ads are sold by Google, not by us, and no advertiser sees a page before it is published or has any say in its content. If the site ever accepts sponsorship of a specific page, that page will say so at the top.</p>

<h2>Authorship</h2>
<p>Every page is compiled and checked by <a href="author.html">Raheim Younis</a>. Research and drafting are assisted by software tools; the figures are checked against the original published source before publication, and the named author is responsible for what appears here.</p>

<h2>What this site is not</h2>
<p>It is not advice on your account, your budget or your business. The benchmarks describe an average market; your auction is local and much smaller. <a href="terms.html">The terms</a> say the same thing in more formal language.</p>
""",
))

PAGES.append(dict(
    slug="author.html",
    title="Raheim Younis, author of the Ad Cost Index | Ad Cost Index",
    desc="Who compiles the Ad Cost Index, what he does for a living, and how the figures on this site are checked.",
    body="""
<h1>Raheim Younis</h1>
<p class="lede">I compile the Ad Cost Index. I also run Google Ads accounts for service businesses, which is how I know what these numbers do to a real budget.</p>
<div class="meta"><span>Compiles the index</span><span>Based in Egypt</span><span>Writing for UK readers</span></div>

<h2>What I do</h2>
<p>I am a Google Ads specialist. Paid search is the core of my work: campaign structure, bidding, search terms, conversion tracking, and the unglamorous part most accounts skip, which is deciding which searches are worth buying at all. I also work in Meta, TikTok and Snapchat ads, and in search engine optimisation, including Search Console and Google Business Profile.</p>
<p>I am the marketing manager of a home-services company in Saudi Arabia, working remotely from Egypt: real budgets, real lead prices, and the same problem every business on this site has, which is that a click costs money before it earns any.</p>
<p>Before that I spent about two years at a digital marketing agency as marketing team leader, and also as account manager and sales manager. I have built and run my own projects too, an e-learning platform and a clinic-management system, so I have been on the paying side of an ad account as well as the managing side.</p>

<h2>Why this index exists</h2>
<p>Because the numbers are scattered and mostly out of date. A plumber in the UK looking for "how much should I spend on Google Ads" finds agency blog posts quoting figures from three years ago with no source, or a US benchmark converted badly. The published UK benchmark sets that do exist are written for agencies, not for the business owner paying the bill.</p>
<p>This site collects those published numbers, attributes them, and translates them into the two figures that decide whether a campaign is worth running: what an enquiry costs and what a booked job costs. When I calculate something, it is labelled as my calculation, with the assumption printed next to it so you can disagree with the assumption.</p>

<h2>What I do not claim</h2>
<p>I do not publish client results, testimonials or case studies here, because a benchmark site that also sells its own success stories stops being a benchmark. I do not claim to have managed every industry on this site. And I do not present an average as your number: your auction is local, your competitors are specific, and your cost per lead will differ from the market average in both directions.</p>

<h2>How the pages are checked</h2>
<p>Every figure is traced to the publisher's own page before it goes up, and the publisher and month are named on the page. Where a source states its method, the method is repeated in the note under the table, including its weaknesses. The full standard is in the <a href="editorial-policy.html">editorial policy</a>.</p>

<h2>Contact</h2>
<p>Corrections, questions about a figure, or a request to benchmark your own account: use the <a href="contact.html">contact page</a>. Corrections are always welcome and are answered.</p>
""",
))

PAGES.append(dict(
    slug="terms.html",
    title="Terms of use | Ad Cost Index",
    desc="The terms on which the Ad Cost Index is published and may be used, including limits on liability and the use of its figures.",
    body="""
<h1>Terms of use</h1>
<p class="lede">The short version: the figures are published to be useful and to be quoted, they are not advice about your business, and we cannot guarantee that a market average applies to your account.</p>
<div class="meta"><span>Last updated 21 December 2026</span></div>

<h2>1. Who we are</h2>
<p>The Ad Cost Index is an independent reference site compiled by Raheim Younis and published at adcostindex.netlify.app and its mirrors. Contact details are on the <a href="contact.html">contact page</a>.</p>

<h2>2. What this site is</h2>
<p>The site publishes benchmarks and commentary on the cost of paid advertising in the UK. It is general information. It is not professional, legal, financial or tax advice, and it is not a recommendation to spend money on advertising, on any particular platform, or with any particular supplier.</p>

<h2>3. Accuracy and no warranty</h2>
<p>We take care to attribute every figure and to date it. We do not warrant that any figure is accurate, complete or current at the moment you read it. Click prices change monthly; a benchmark published in October describes October. Third-party figures are reproduced as their publishers reported them, and any error in a third-party source is reproduced with it. The site is provided "as is".</p>

<h2>4. Your results will differ</h2>
<p>Benchmarks are averages across many advertisers. Your auction, your competitors, your landing pages, your prices and your capacity to answer an enquiry all change the outcome. A cost per lead on this site is not a prediction of your cost per lead.</p>

<h2>5. Quoting our figures</h2>
<p>You may quote or reproduce figures from this site, including in commercial work, provided you attribute them to "Ad Cost Index" and link to the page they came from. You may not reproduce whole pages, republish the site as your own, or present our derived figures as an independent source. Figures we have quoted from a third party remain that party's, and should be attributed to them.</p>

<h2>6. Intellectual property</h2>
<p>The text, layout, tables and design of this site belong to their author. The underlying third-party data belongs to its publishers and is used with attribution.</p>

<h2>7. Links and third-party sites</h2>
<p>We link to the sources we use. We do not control those sites and are not responsible for their content, their accuracy or their privacy practices.</p>

<h2>8. Advertising</h2>
<p>The site carries advertising served by Google AdSense and may carry advertising from other networks. Ads are selected by those systems, not by us. The presence of an ad is not an endorsement, and no advertiser has any influence over what we publish. See the <a href="editorial-policy.html">editorial policy</a> and the <a href="privacy.html">privacy policy</a>.</p>

<h2>9. Limits of liability</h2>
<p>To the extent permitted by law, we are not liable for any loss, including lost revenue, lost profit or wasted advertising spend, arising from reliance on anything published here. If you are considering a significant advertising budget, test it at a scale you can afford to lose before committing to it.</p>

<h2>10. Changes</h2>
<p>These terms may change. The date at the top of the page changes when they do, and continued use of the site after a change means the new terms apply.</p>

<h2>11. Governing law</h2>
<p>These terms are governed by the laws of the Arab Republic of Egypt, where the site's author is resident. Nothing in them removes any right you have under the mandatory consumer law of the country you live in.</p>
""",
))
