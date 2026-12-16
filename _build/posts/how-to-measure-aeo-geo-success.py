POST = {
    'slug': 'how-to-measure-aeo-geo-success',
    'title': 'How to Measure AEO & GEO Success: KPIs, Tools and ROI',
    'desc': 'How to measure AEO success: the 6 KPIs for AEO and GEO with formulas, free and paid AEO trackers, how long results take, and how to work out ROI.',
    'h1': 'How to Measure AEO and GEO Success: KPIs, Tools and ROI',
    'date': '2026-12-09',
    'updated': '2026-12-16',
    'tags': ['AEO', 'GEO', 'Analytics', 'Search Console'],
    'service': 'seo-aeo-services',
    'answer': "Measure AEO and GEO success with six signals tracked monthly: AI referral traffic in GA4 (chatgpt.com, perplexity.ai and similar), Google AI Overview and AI Mode data in Search Console, Copilot citations in Bing Webmaster Tools' AI Performance report, your citation rate for a fixed list of target questions, share of voice against competitors, and leads that say they found you through AI.",
    'takeaways': [
        'No single number measures AEO, so track a small set of signals monthly and judge the trend rather than any one day.',
        'A GA4 custom channel group turns scattered visits from chatgpt.com, perplexity.ai, gemini.google.com and similar sources into one AI assistants channel.',
        "Search Console's Generative AI performance report and Bing Webmaster Tools' AI Performance report are the only first-party data on AI visibility, so check both.",
        'A fixed list of 20 to 50 questions, tested the same way each month, gives you a citation rate and share of voice you can compare over time.',
        'Ask every new lead how they found you, because enquiries that came through AI assistants are the metric that pays the bills.',
    ],
    "body": """
<h2>What are the KPIs for AEO and GEO?</h2>
<p>The six KPIs for AEO and GEO are AI referral traffic, Google AI visibility, Bing and Copilot citations, citation rate, share of voice, and AI-sourced leads. The first three come from free tools, the next two from a monthly question test and the last from your sales process.</p>
<table>
<thead><tr><th>KPI</th><th>How to calculate it</th><th>Where to find it</th><th>Good sign</th></tr></thead>
<tbody>
<tr><td>1. AI referral traffic</td><td>Sessions from AI assistants</td><td>GA4 traffic acquisition</td><td>Rising month on month</td></tr>
<tr><td>2. Google AI visibility</td><td>Impressions and clicks from AI features</td><td>Search Console AI report</td><td>More pages shown</td></tr>
<tr><td>3. Bing and Copilot citations</td><td>Total citations, cited pages</td><td>Bing Webmaster Tools</td><td>More pages cited</td></tr>
<tr><td>4. Citation rate</td><td>Questions citing you ÷ questions asked</td><td>Monthly question test</td><td>Above your baseline</td></tr>
<tr><td>5. Share of voice</td><td>Your mentions ÷ all business mentions</td><td>Same test, or a paid tracker</td><td>Closing on competitors</td></tr>
<tr><td>6. AI-sourced leads</td><td>Leads who name an AI assistant</td><td>Contact form, sales calls</td><td>Any, then growing</td></tr>
</tbody>
</table>
<p>If you only have time for two, track citation rate and AI-sourced leads: one shows whether the work is landing, the other whether it pays.</p>
<p>Branded search is a useful supporting signal too. When AI assistants recommend a business, people often search its name next, so rising branded impressions in Search Console usually move with rising AI visibility.</p>

<h2>Why is AEO and GEO success harder to measure than SEO?</h2>
<p>AEO and GEO are harder to measure because there is no stable ranking to check. AI answers vary by person, wording, location and conversation history, and many people read the answer without clicking. So you measure a set of signals and watch the trend, not a single position. If the terms are new to you, start with <a href="/blog/geo-vs-aeo-vs-seo/">GEO vs AEO vs SEO</a>.</p>
<p>The good news is that first-party data has improved a lot. Google now reports AI Overview and AI Mode performance in Search Console, Bing reports citations in Copilot, and analytics tools can isolate visits from AI assistants. Combined with a simple monthly test, that is enough to know whether your <a href="/blog/aeo-strategy-step-by-step/">AEO strategy</a> is working.</p>

<h2>How do you track AI referral traffic in Google Analytics 4?</h2>
<p>In GA4, open Reports, then Acquisition, then Traffic acquisition, and set the dimension to <strong>Session source</strong>. Visits from AI assistants appear as sources such as chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai, usually with the medium "referral". ChatGPT also adds <code>utm_source=chatgpt.com</code> to many of the links it shows, which GA4 picks up as the source.</p>
<p>To follow them as one line, create a custom channel group:</p>
<ol>
<li>Go to Admin, then Data display, then Channel groups, and create a new group (copying the default group is easiest).</li>
<li>Add a channel called "AI assistants" with the condition Source matches regex: <code>.*(chatgpt|perplexity|gemini\\.google|copilot|claude\\.ai).*</code></li>
<li>Move the new channel above Referral, because GA4 assigns each session to the first channel whose rules it matches.</li>
<li>Save, then select the new group as the primary dimension in the Traffic acquisition report.</li>
</ol>
<p>Custom channel groups can be applied to reports retroactively, so you see past data straight away. Then look beyond sessions: which landing pages AI visitors arrive on, how engaged they are, and whether they trigger key events such as form submissions.</p>
<p>One limitation: some AI visits arrive with no referrer at all, for example from mobile apps or copied links, and GA4 counts those as Direct. Your AI channel is therefore a floor, not the full number.</p>

<h2>What does Search Console show about AI Overviews and AI Mode?</h2>
<p>Search Console has a <strong>Generative AI performance report</strong>, rolled out to all properties worldwide by August 2026, that shows clicks, impressions and CTR from AI Overviews and AI Mode. You can break the data down by page, country, device and date, and compare periods. It does not include the Gemini app or other non-Search Google products.</p>
<p>The <strong>Insights report</strong> adds query groups: clusters of searches that led to your site appearing in AI Overviews and AI Mode, marked as top, trending up or trending down. For groups with at least 100 impressions it shows your <strong>impression share</strong>, the percentage of AI responses for that group that linked to your site, as a range such as 20 to 40 percent. That is the closest thing Google offers to an AI share-of-voice metric.</p>
<p>If you do not see the AI report, your property may not have enough AI impressions yet, or it may be excluded from Search generative AI features in its settings. Google's <a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" rel="noopener" target="_blank">guide to generative AI features</a> covers eligibility and how to read this data, and my checklist for <a href="/blog/how-to-show-up-in-google-ai-overviews/">showing up in Google AI Overviews</a> covers what to change on the page.</p>

<h2>How do you see if Copilot and Bing cite your site?</h2>
<p>Bing Webmaster Tools has an <strong>AI Performance</strong> report, launched in public preview in February 2026. It shows total citations in Microsoft Copilot, Bing's AI-generated summaries and some partner integrations, the average number of your pages cited per day, the grounding queries the AI used to retrieve your content, and citation counts per URL over time.</p>
<p>Bing citations matter beyond Bing itself, because Bing's index also feeds other AI experiences beyond Bing.com. If you have not verified your site in Bing Webmaster Tools, do it now: you can import a verified site from Google Search Console in a few clicks.</p>

<h2>How do you run a manual AI citation test?</h2>
<p>A manual test fills the gap for ChatGPT, Perplexity and Gemini, which do not give site owners citation reports. Keep it consistent so month-to-month numbers are comparable.</p>
<ol>
<li>Write 20 to 50 questions your buyers actually ask, from your <a href="/blog/keyword-research-for-aeo/">AEO keyword research</a>.</li>
<li>Each month, ask every question in ChatGPT, Perplexity, Gemini and Copilot, using a fresh chat, the same wording and, ideally, a logged-out or clean session.</li>
<li>In a spreadsheet, record whether your site is cited as a source, whether your business is named, and which competitors appear.</li>
<li>Calculate your <strong>citation rate</strong>: questions where you were cited, divided by questions asked, per assistant.</li>
<li>Calculate <strong>share of voice</strong>: your mentions divided by all business mentions across the answers.</li>
</ol>
<p>For a small business this takes an hour or two a month. Paid tools such as Semrush's AI visibility features automate the same idea across hundreds of prompts, which helps once you track many products or markets.</p>

<h2>Which AEO tracker should you use?</h2>
<p>Start with the free trackers, because they hold the only first-party data, and pay for an AEO tracker only when testing questions by hand stops being practical.</p>
<table>
<thead><tr><th>Tracker</th><th>Cost</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Search Console</td><td>Free</td><td>AI Overviews and AI Mode</td></tr>
<tr><td>Bing Webmaster Tools</td><td>Free</td><td>Copilot and Bing AI citations</td></tr>
<tr><td>GA4</td><td>Free</td><td>Visits and key events from assistants</td></tr>
<tr><td>Spreadsheet test</td><td>Free, plus your time</td><td>20 to 50 fixed questions</td></tr>
<tr><td>Semrush, Ahrefs Brand Radar, Peec AI, Profound</td><td>Paid</td><td>Many prompts, brands or markets</td></tr>
</tbody>
</table>
<p>Paid trackers differ in which assistants they cover, and coverage can depend on the plan, so check the vendor's current list before you buy. Their numbers are samples of prompts, not a count of what real people asked.</p>

<h2>How do you connect AI visibility to leads?</h2>
<p>Ask every lead how they found you. Add a "How did you hear about us?" field to your contact form with an option like "AI assistant (ChatGPT, Perplexity, Gemini...)", and ask the same question on first calls.</p>
<p>In GA4, mark form submissions or WhatsApp clicks as key events, then filter by your AI assistants channel to see which AI visits convert. Visitors from AI answers can arrive further along in their decision, because the assistant may already have compared options for them. Leads are the metric that justifies the work; the other five explain why they are rising or falling.</p>

<h2>How do you measure the ROI of AEO and GEO work?</h2>
<p>AEO ROI is the profit from customers who found you through AI assistants, minus what the work cost, divided by that cost. You need three numbers: AI-sourced leads, your normal close rate and your average profit per customer.</p>
<ol>
<li><strong>Count AI-sourced leads</strong> from the "How did you hear about us?" field and GA4 key events.</li>
<li><strong>Multiply by close rate and profit per customer</strong> to estimate the return.</li>
<li><strong>Subtract the cost</strong> of content, development and tools, then divide by that cost.</li>
</ol>
<p>An invented example to show the arithmetic: 10 AI-sourced leads, a 20% close rate and $500 profit per customer give $1,000. If the work cost $600, ROI is (1,000 − 600) ÷ 600, or about 67%. Judge it over six to twelve months, because pages keep working after you have paid for them, and treat it as a minimum, since many people who saw you in an AI answer arrive later by searching your name.</p>

<h2>How I track AEO and GEO on this site</h2>
<p>I use this site as a working example of the setup I recommend. Every page answers first, carries FAQPage, Service, BreadcrumbList or BlogPosting JSON-LD as appropriate, and the site publishes <a href="/blog/what-is-llms-txt/">llms.txt</a> and llms-full.txt, allows AI crawlers and pings Bing through IndexNow when content changes. Measurement then follows the six metrics above: an AI assistants channel in GA4, the Search Console and Bing AI reports, and a fixed question list tested monthly.</p>
<p>The same approach applies to client builds. <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>, a Pakistan tour operator I moved from WordPress to custom Next.js, ships with llms.txt, and for a site like that the questions travellers ask about tours become the monthly test list. I do not report results I cannot verify, and neither should anyone selling you AEO.</p>

<h2>How long does AEO/GEO take to see results?</h2>
<p>AEO and GEO usually take one to three months to show early signals and three to six months to show a clear trend. Pages need to be crawled and indexed first, and AI systems refresh their sources at different speeds. A site with existing authority moves faster than a new one.</p>
<table>
<thead><tr><th>Period</th><th>What to expect</th><th>What to check</th></tr></thead>
<tbody>
<tr><td>Weeks 1 to 4</td><td>Pages crawled and indexed</td><td>URL Inspection, sitemap status</td></tr>
<tr><td>Months 1 to 3</td><td>First AI impressions and citations</td><td>Search Console and Bing AI reports</td></tr>
<tr><td>Months 3 to 6</td><td>A readable trend</td><td>Citation rate, share of voice</td></tr>
<tr><td>Month 6 onward</td><td>Enough leads to judge ROI</td><td>AI-sourced leads and their value</td></tr>
</tbody>
</table>
<p>Healthy progress looks like this: more target questions where you are cited, a growing AI assistants channel in GA4, rising AI impressions and impression share in Search Console, more branded searches, and enquiries that mention AI. If citations stay flat after three months, the usual causes are pages that do not answer the question directly enough, weak <a href="/blog/website-structure-for-aeo/">site structure</a>, missing <a href="/blog/schema-markup-for-small-businesses/">schema markup</a>, or too few other sites mentioning you. That diagnosis is part of my <a href="/seo-aeo-services/">SEO and AEO services</a>.</p>
""",
    'sources': [
        ('Search Console Help: Generative AI performance report (Search)', 'https://support.google.com/webmasters/answer/16984139'),
        ('Search Console Help: Insights report', 'https://support.google.com/webmasters/answer/16308503'),
        ('Google Search Central: Optimizing for generative AI features on Google Search', 'https://developers.google.com/search/docs/fundamentals/ai-optimization-guide'),
        ('Analytics Help: Custom channel groups', 'https://support.google.com/analytics/answer/13051316'),
        ('Bing Webmaster Blog: Introducing AI Performance in Bing Webmaster Tools', 'https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview'),
    ],
    'faq': [
        ('How can I measure AEO success?', 'Track six KPIs each month: AI referral traffic in GA4, Google AI impressions in Search Console, Copilot citations in Bing Webmaster Tools, citation rate, share of voice and AI-sourced leads. Compare each with your own baseline.'),
        ('How long does AEO or GEO take to see results?', 'Usually one to three months for early signals such as first citations, and three to six months for a clear trend. New sites with little authority take longer.'),
        ('How do you measure the ROI of AEO and GEO?', 'Estimate the profit from customers who found you through AI assistants, subtract the cost of the work and divide by that cost. Ask every lead how they found you, because analytics alone misses many of them.'),
        ('How do I track traffic from ChatGPT in Google Analytics?', 'In GA4, open the Traffic acquisition report and look for chatgpt.com in Session source. Group it with perplexity.ai, gemini.google.com and other assistants in a custom channel group to follow the trend.'),
        ('Does Google Search Console show AI Overview traffic?', 'Yes. The Generative AI performance report shows clicks, impressions and CTR from AI Overviews and AI Mode, broken down by page, country, device and date.'),
        ('What is share of voice in AI search?', 'It is the share of all business mentions in AI answers, for your target questions, that name you rather than a competitor.'),
        ('Why does GA4 show so little AI traffic?', 'Many people read AI answers without clicking, and some AI visits arrive without a referrer and are counted as Direct, so GA4 understates AI influence.'),
        ('Are there paid tools to measure AI visibility?', "Yes, for example Semrush's AI visibility features, which run large prompt sets automatically. For a small business, a monthly manual test with a fixed question list is usually enough."),
        ('What is a good citation rate for AEO?', 'There is no universal benchmark, because it depends on the questions and competition. Compare against your own baseline and your direct competitors month by month.'),
        ('Can you set up AEO and GEO tracking for my site?', 'Yes. GA4 channel setup, Search Console and Bing reporting and a monthly citation test are part of my <a href="/seo-aeo-services/">SEO and AEO services</a>.'),
    ],
}
