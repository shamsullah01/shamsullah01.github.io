POST = {
    'slug': 'aeo-strategy-step-by-step',
    'title': 'AEO Strategy: A Step-by-Step 90-Day Plan',
    'desc': 'A practical AEO strategy in 7 steps: a 90-day plan with checklists, a timeline and best practices to get your business cited by ChatGPT and AI Overviews.',
    'h1': 'AEO Strategy: A Step-by-Step Plan to Get Cited by AI Search',
    'date': '2026-12-09',
    'updated': '2026-12-10',
    'tags': ['AEO', 'GEO', 'Content strategy'],
    'service': 'seo-aeo-services',
    'answer': 'An effective AEO strategy follows seven steps: benchmark which AI answers cite you today, unblock crawlers and confirm indexing, collect the real questions customers ask, give each question cluster one page, rewrite those pages answer-first, add structured data and llms.txt, then build consistent off-site mentions and re-check citations monthly. Most small sites can complete the groundwork in about 90 days.',
    'takeaways': [
        'Start with a benchmark: a fixed list of 15 to 25 customer prompts and a record of who AI tools cite for each.',
        'Technical access comes first, because a blocked or unindexed page cannot be cited however good it is.',
        'Map each question cluster to one strong page, then rewrite it answer-first with question headings and an FAQ.',
        'Structured data, llms.txt and consistent off-site mentions remove doubt about who you are and what you do.',
        'Re-run the same prompts monthly and improve the pages that are still being missed.',
    ],
    "body": """
<h2>What does an AEO strategy need to achieve?</h2>
<p>An AEO strategy turns your website into the clearest source for the questions your customers ask AI assistants. It has three outcomes: answer engines can reach your pages, they can extract a clean answer from them, and they trust that answer enough to cite it.</p>
<p>This article is the hands-on playbook. If you are new to the term, read <a href="/blog/what-is-aeo-answer-engine-optimization/">what AEO is and how answer engines pick sources</a> first, and if you are unsure whether you need AEO, GEO or SEO, see <a href="/blog/geo-vs-aeo-vs-seo/">GEO vs AEO vs SEO</a>. The plan below covers all three.</p>

<h3>What does a 90-day AEO plan look like?</h3>
<p>For a typical small business site of 10 to 50 pages, the groundwork fits into about 90 days, followed by monthly upkeep. Larger sites take longer mainly because of the rewriting in step 5.</p>
<table>
<thead><tr><th>Weeks</th><th>Step</th><th>Output</th></tr></thead>
<tbody>
<tr><td>1</td><td>1. Benchmark</td><td>Prompt list and citation baseline</td></tr>
<tr><td>1 to 2</td><td>2. Technical access</td><td>Crawlers allowed, pages indexed</td></tr>
<tr><td>2 to 3</td><td>3. Question research</td><td>Grouped question list</td></tr>
<tr><td>3</td><td>4. Page mapping</td><td>One page per question cluster</td></tr>
<tr><td>4 to 9</td><td>5. Answer-first rewrites</td><td>Updated money pages and FAQs</td></tr>
<tr><td>6 to 10</td><td>6. Schema and llms.txt</td><td>Validated JSON-LD, llms.txt</td></tr>
<tr><td>8 to 13</td><td>7. Mentions and review</td><td>Consistent profiles, first re-check</td></tr>
</tbody>
</table>

<h2>Step 1: How do you benchmark your current AI visibility?</h2>
<p>Write a fixed list of prompts and record who answer engines cite for each, before changing anything. Without a baseline you cannot tell whether the work helped.</p>
<ol>
<li>List 15 to 25 prompts in your customers' words: "best web developer in Islamabad", "how much does a POS system cost in Pakistan", "which operator runs Hunza tours from Islamabad".</li>
<li>Run each prompt in ChatGPT with search enabled, Perplexity, Microsoft Copilot and Google (noting any AI Overview).</li>
<li>Record in a spreadsheet: are you mentioned, are you linked, and which competitors or pages are cited.</li>
<li>Save the date. AI answers vary between runs, so repeat important prompts two or three times and note the pattern rather than a single result.</li>
</ol>

<h2>Step 2: How do you make sure AI crawlers can reach your site?</h2>
<p>Check robots.txt, your CDN bot settings and your search consoles. This is where I most often find the single biggest problem.</p>
<ul>
<li><strong>robots.txt:</strong> confirm you are not disallowing Googlebot, Bingbot, OAI-SearchBot, ChatGPT-User, ClaudeBot or PerplexityBot by accident. OpenAI's <a href="https://platform.openai.com/docs/bots" rel="noopener" target="_blank">crawler documentation</a> explains which bot does what: you can block GPTBot (training) while still allowing OAI-SearchBot (search).</li>
<li><strong>CDN and firewall:</strong> Cloudflare and similar services have bot-blocking settings that can stop AI crawlers without touching robots.txt. Check what is enabled.</li>
<li><strong>Indexing:</strong> verify the site in Google Search Console and Bing Webmaster Tools, submit an XML sitemap, and fix pages reported as excluded. <a href="https://www.indexnow.org/" rel="noopener" target="_blank">IndexNow</a> lets you notify Bing of changes immediately.</li>
<li><strong>Rendering:</strong> make sure the main content is in the HTML the server returns, not only injected by JavaScript later.</li>
</ul>
<p>If you see canonical or 404 errors in Search Console, my fix for <a href="/blog/fix-search-console-canonical-cloudflare-404/">canonical and Cloudflare 404 issues</a> covers the common causes.</p>

<h2>Step 3: How do you find the questions customers actually ask?</h2>
<p>Collect questions from your own conversations first, then confirm them with search data. Real wording beats invented keywords.</p>
<ul>
<li>Sales emails, WhatsApp chats, call notes and support tickets.</li>
<li>Google's "People also ask" boxes and autocomplete for your core services.</li>
<li>The questions filter in keyword tools, plus Reddit and Quora threads in your niche.</li>
<li>The prompts from step 1 where competitors were cited instead of you.</li>
</ul>
<p>Group the results into clusters, for example "cost", "timeline", "comparison" and "how it works". The full method is in <a href="/blog/keyword-research-for-aeo/">keyword research for AEO</a>.</p>

<h2>Step 4: How should you map questions to pages?</h2>
<p>Give each question cluster one home, so a single page becomes the obvious source. Several thin pages answering the same thing split your signals and none of them wins.</p>
<p>Service questions belong on service pages. Comparisons and how-to questions suit blog posts. Proof questions ("have you done this before?") belong on case studies. Where no page exists for an important cluster, that is your content gap list. A clear hierarchy also helps crawlers; see <a href="/blog/website-structure-for-aeo/">website structure for AEO</a>.</p>

<h2>Step 5: How do you rewrite pages answer-first?</h2>
<p>Put the question in a heading and answer it in the first one or two sentences, so the passage still makes sense when quoted alone. Then add detail, examples and proof. I use the same template for every page:</p>
<ol>
<li><strong>Opening answer</strong> of 40 to 70 words that defines or answers the page's main question.</li>
<li><strong>Question-shaped H2s</strong>, each starting with a direct reply.</li>
<li><strong>Specifics</strong>: names, locations, stack, price ranges, timeframes and steps you can state honestly.</li>
<li><strong>A table or list</strong> for comparisons and processes, because these are easy to extract.</li>
<li><strong>First-hand proof</strong>: what you did, for whom, with links to real case studies.</li>
<li><strong>An FAQ</strong> of 5 to 8 questions not already covered by the headings.</li>
</ol>
<p>Rewrite your highest-value pages first: homepage, main service pages and the pages behind your most commercial questions. Updating an existing page usually beats publishing a new one, because it already has history and links.</p>

<h2>Step 6: Which structured data and files should you add?</h2>
<p>Add JSON-LD that matches the visible content, plus an llms.txt summary. Neither guarantees a citation, but both make your facts unambiguous to machines.</p>
<ul>
<li><strong>Organization or Person</strong> on the homepage and about page, with the same name, logo and profile links you use everywhere.</li>
<li><strong>Service</strong> on each service page, <strong>FAQPage</strong> where you show an FAQ, and <strong>BreadcrumbList</strong> on inner pages. Google's <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data" rel="noopener" target="_blank">structured data introduction</a> covers the rules.</li>
<li><strong>LocalBusiness</strong> if customers visit you physically.</li>
<li><strong>llms.txt</strong> at the site root, listing who you are and your key pages. See <a href="/blog/what-is-llms-txt/">what llms.txt is</a>.</li>
</ul>
<p>Validate everything with Google's Rich Results Test and the Schema.org validator before moving on. My <a href="/blog/schema-markup-for-small-businesses/">schema guide for small businesses</a> has example markup.</p>

<h2>Step 7: How do you build mentions and keep improving?</h2>
<p>Make your business details identical across the web, earn mentions on sites your customers trust, then re-run your prompt list every month.</p>
<h3>Consistent entity details</h3>
<p>Use one business name, one short description, one location and one website URL on Google Business Profile, LinkedIn, Facebook, industry directories and partner sites. In Pakistan, many businesses have an outdated Facebook page or directory listing with an old phone number or address; cleaning these up is cheap and removes contradictions AI tools can trip on.</p>
<h3>Earning mentions</h3>
<p>Ask clients and partners for a credit link, contribute to industry associations and local directories, and answer questions in communities where your audience already reads. One genuine mention on a respected site is worth more than dozens of low-quality listings.</p>
<h3>Monthly review</h3>
<p>Re-run the step 1 prompts, compare with your baseline, and check AI referral visits in analytics. Pages that are still missed usually need a clearer opening answer, more specific facts or better internal links. The tracking setup is in <a href="/blog/how-to-measure-aeo-geo-success/">how to measure AEO and GEO success</a>.</p>

<h2>How I run this playbook on real projects</h2>
<p>I apply these steps to my own site and to client builds. This portfolio uses answer-first service pages, FAQPage, Service, BreadcrumbList and BlogPosting JSON-LD, llms.txt and llms-full.txt, an RSS feed, IndexNow pings to Bing and open access for AI crawlers, with Cloudflare in front of GitHub Pages. Step 2 is the one I double-check after every infrastructure change, because a single CDN setting can undo it.</p>
<p>On <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>, moving from WordPress to custom Next.js let me build steps 2, 5 and 6 into the site itself: server-rendered pages, answer-first tour content and an llms.txt guide. Doing it at build time is far cheaper than retrofitting a theme later, which is why I recommend planning AEO before a redesign, not after.</p>

<h2>What does an AEO strategy cost, and what mistakes should you avoid?</h2>
<p>Most of the cost is time spent rewriting content. A small site can do the groundwork in-house with a few hours a week; outsourcing typically means a one-off setup fee followed by a smaller monthly retainer, and prices vary widely by market and site size.</p>
<p>The mistakes that waste the most money:</p>
<ul>
<li>Writing new content before fixing crawl access and indexing.</li>
<li>Publishing many thin or AI-generated pages instead of improving a few strong ones.</li>
<li>Adding schema that does not match the visible page.</li>
<li>Judging results after two weeks. Technical fixes show up after re-crawling; competitive citations usually take months.</li>
<li>Buying from anyone who promises guaranteed ChatGPT rankings. Nobody controls those answers.</li>
</ul>
""",
    'sources': [
        ('OpenAI: Overview of OpenAI crawlers', 'https://platform.openai.com/docs/bots'),
        ('Google Search Central: Introduction to structured data markup', 'https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data'),
        ('Google Search Central: AI features and your website', 'https://developers.google.com/search/docs/fundamentals/ai-optimization-guide'),
        ('Google Search Central: Introduction to robots.txt', 'https://developers.google.com/search/docs/crawling-indexing/robots/intro'),
        ('IndexNow: Instantly index your web content', 'https://www.indexnow.org/'),
        ('llmstxt.org: The /llms.txt file proposal', 'https://llmstxt.org/'),
    ],
    'faq': [
        ('How many prompts should I track for AEO?', 'For a small business, 15 to 25 prompts is enough. Cover your main services, location, pricing and comparison questions, and keep the list fixed so month-to-month results are comparable.'),
        ('Should I update old pages or write new ones for AEO?', 'Update first. Restructuring existing service pages and FAQs answer-first is usually faster and more effective than new posts, which you should add only for important questions no page answers.'),
        ('Can I do an AEO strategy myself without a developer?', 'Partly. Question research, rewriting content and fixing profiles need no code. Robots.txt, CDN settings, rendering issues and structured data are easier with developer help.'),
        ('Does an AEO strategy work for local businesses?', 'Yes. Local businesses benefit from consistent Google Business Profile and directory details, LocalBusiness schema, and pages that clearly state the areas they serve.'),
        ('What tools do I need for AEO?', 'Google Search Console, Bing Webmaster Tools, an analytics tool that shows referral sources, a schema validator and a spreadsheet for prompt tracking cover most needs.'),
        ('How often should I review my AEO strategy?', 'Re-run your prompt list monthly and review the overall plan each quarter, adding new questions as your services or customers change.'),
        ('Can you build and run an AEO strategy for my business?', 'Yes. My <a href="/seo-aeo-services/">SEO and AEO services</a> cover the full playbook, from crawl access and rewrites to schema, llms.txt and monthly citation tracking.'),
    ],
}
