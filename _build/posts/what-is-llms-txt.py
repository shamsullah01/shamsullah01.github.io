POST = {
    'slug': 'what-is-llms-txt',
    'title': 'What Is llms.txt? Format, Example and Does Google Use It',
    'desc': 'What is llms.txt? The Markdown file that guides AI agents to your best pages: who proposed it, the format, an example, what Google says, and how to add one.',
    'h1': 'What Is llms.txt, and Does Your Website Need One?',
    'date': '2026-12-09',
    'updated': '2026-12-10',
    'tags': ['llms.txt', 'AEO', 'AI search'],
    'service': 'seo-aeo-services',
    'answer': 'llms.txt is a Markdown file, usually at yoursite.com/llms.txt, that gives AI agents a short summary of a website and a curated list of links to its most useful pages. Jeremy Howard of Answer.AI proposed it in September 2024 at llmstxt.org. It is a community proposal, not an official web standard, and Google Search ignores it, so it helps AI tools rather than Google rankings.',
    'takeaways': [
        'llms.txt is a plain Markdown file that summarizes a site and links to its most useful pages for AI agents.',
        'It was proposed by Jeremy Howard of Answer.AI in September 2024 and is a community convention, not an official standard.',
        'Google says Google Search, including AI Overviews and AI Mode, ignores llms.txt, so it neither helps nor harms Google rankings.',
        'Its real audience is agents and AI tools that fetch your site on demand, especially coding agents reading documentation.',
        'Adding one takes about an hour; keep it factual, consistent with your visible pages, and make sure AI crawlers are not blocked.',
    ],
    "body": """
<h2>What is llms.txt?</h2>
<p><strong>llms.txt</strong> is a Markdown file that tells AI agents what a website is about and where its most useful content lives. It sits at a predictable address, normally <code>/llms.txt</code> at the root of the domain, so an agent can fetch one small file instead of crawling dozens of HTML pages.</p>
<p>The idea was published by Jeremy Howard of Answer.AI on September 3, 2024, at <a href="https://llmstxt.org/" rel="noopener" target="_blank">llmstxt.org</a>. It has since been revised: version 2 (August 2026) added discovery links and clarified how agents should use the file, and version 2.1 (November 2026) allowed relative links. It is still a proposal maintained by its author, not a standard from the W3C, the IETF or any search engine.</p>

<h2>What problem does llms.txt solve?</h2>
<p>llms.txt solves a reading problem: web pages are built for people, and agents waste effort getting through them. A typical page wraps a few hundred words of useful text in navigation, scripts, cookie banners and sliders, and converting that back into clean text is slow and error-prone.</p>
<p>Language models also have limited context windows, and every wasted token costs time and money. A short Markdown file with the key facts and a hand-picked list of links lets an agent find the right page quickly, then read only what it needs. The proposal says agents are expected to view or search the file, then follow the relevant links.</p>

<h2>What goes in an llms.txt file?</h2>
<p>An llms.txt file follows a fixed Markdown structure so both language models and ordinary parsers can read it. Only the title is required; everything else is recommended. In order, the specification lists:</p>
<ol>
<li><strong>An H1</strong> with the name of the site, business or project. This is the only required part.</li>
<li><strong>A blockquote summary</strong> with the key facts needed to understand the rest of the file.</li>
<li><strong>An optional <code>Base URL:</code> line</strong> (added in v2.1) so links can be written as relative paths.</li>
<li><strong>Optional detail blocks</strong>: paragraphs, lists or H3 subheadings with notes on how to interpret the site.</li>
<li><strong>H2 sections with file lists</strong>: each a Markdown list of <code>[name](url)</code> links, optionally followed by a colon and a short note.</li>
</ol>
<p>Here is how the top of the file on this site breaks down, line by line:</p>
<table>
<thead>
<tr><th>Line in the file</th><th>What it does</th></tr>
</thead>
<tbody>
<tr><td><code># Shams Ullah Baig: Full-Stack Developer &amp; AI Engineer</code></td><td>Required H1: who the site belongs to</td></tr>
<tr><td><code>&gt; Shams Ullah Baig is a Full-Stack Developer and AI Engineer based in Islamabad...</code></td><td>Blockquote summary an agent can quote</td></tr>
<tr><td><code>- Location: Islamabad, Pakistan (remote-ready)</code></td><td>Key facts as a plain list</td></tr>
<tr><td><code>## Services</code></td><td>H2 section grouping related links</td></tr>
<tr><td><code>- [SEO &amp; AEO](https://shamsullahbaig.valour.ai/seo-aeo-services/): ...</code></td><td>Link plus a one-line note</td></tr>
</tbody>
</table>
<p>You can read the full file at <a href="/llms.txt">/llms.txt</a>. The proposal also suggests publishing clean Markdown copies of important pages (for example <code>page.md</code> next to <code>page.html</code>) and pointing your llms.txt links at them.</p>

<h3>What is llms-full.txt?</h3>
<p><code>llms-full.txt</code> is a companion convention, not part of the core specification: a single longer file containing the full text of a site's key pages. Many documentation platforms generate one automatically. This site publishes both: a short <a href="/llms.txt">llms.txt</a> as the map and a longer <a href="/llms-full.txt">llms-full.txt</a> with the complete content.</p>

<h2>llms.txt vs robots.txt vs sitemap.xml: what is the difference?</h2>
<p>robots.txt controls access, sitemap.xml lists every indexable page, and llms.txt is a curated, readable guide for AI agents. They work together, and one cannot replace another.</p>
<table>
<thead>
<tr><th>File</th><th>Main job</th><th>Read by</th></tr>
</thead>
<tbody>
<tr><td>robots.txt</td><td>Allows or blocks crawling</td><td>Search and AI crawlers</td></tr>
<tr><td>sitemap.xml</td><td>Lists all indexable URLs</td><td>Search engines</td></tr>
<tr><td>llms.txt</td><td>Summary plus hand-picked links</td><td>AI agents, on demand</td></tr>
</tbody>
</table>
<p>The most common mistake I see is publishing a careful llms.txt while robots.txt, a firewall or a CDN bot setting blocks the AI crawlers that would read it. Check access first, then write the summary.</p>

<h2>Does Google use llms.txt?</h2>
<p>No. Google's <a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" rel="noopener" target="_blank">guide to optimizing for generative AI features</a> lists llms.txt under things you can ignore: Google Search, including AI Overviews and AI Mode, does not use llms.txt files or other special AI markup, and creating one will neither help nor harm your visibility or rankings.</p>
<p>The same guide says it is completely fine to maintain llms.txt for other services that do use it. So the honest framing is simple: llms.txt is not a Google SEO tactic. If your goal is Google, focus on indexing, helpful content and the steps in <a href="/blog/how-to-show-up-in-google-ai-overviews/">how to show up in Google AI Overviews</a>.</p>

<h2>Who actually reads llms.txt?</h2>
<p>llms.txt is read mainly by AI agents that fetch websites on demand while helping a user, rather than by search engine ranking systems. The heaviest use so far is software documentation, where coding agents follow llms.txt links to find API references and tutorials.</p>
<ul>
<li><strong>AI labs publish their own.</strong> According to llmstxt.org, OpenAI, Anthropic and Google's Gemini publish llms.txt files for their developer docs; Anthropic's is at <a href="https://docs.claude.com/llms.txt" rel="noopener" target="_blank">docs.claude.com/llms.txt</a>.</li>
<li><strong>Documentation platforms generate them</strong> automatically, which is why adoption among developer tools is high.</li>
<li><strong>Agents with browsing</strong> can use the file when a user asks about your business, but no major assistant has published a commitment to read it every time.</li>
</ul>
<p>That last point matters for small businesses. llms.txt improves the odds that an agent gets your facts right when it does look; it does not make assistants recommend you. Recommendations still depend on the content and reputation covered in <a href="/blog/what-is-aeo-answer-engine-optimization/">what AEO is</a>.</p>

<h2>How do you create an llms.txt file?</h2>
<p>Creating an llms.txt file takes about an hour for a typical business site. The steps:</p>
<ol>
<li><strong>Write the H1 and summary.</strong> Name, what you do, who for, where. Use the same wording as your homepage and about page.</li>
<li><strong>List key facts.</strong> Location, services, contact details, official profiles. Only facts that also appear on visible pages.</li>
<li><strong>Group your best pages under H2s.</strong> Services, case studies, articles, policies. One line of description per link.</li>
<li><strong>Save it as UTF-8 plain text</strong> and upload it to your site root (or <code>/docs/llms.txt</code> if it only covers docs).</li>
<li><strong>Make it discoverable.</strong> Version 2 of the proposal recommends a <code>rel="describedby"</code> link pointing to the file, as an HTML <code>&lt;link&gt;</code> or an HTTP <code>Link</code> header.</li>
<li><strong>Check access.</strong> Confirm robots.txt and your CDN or firewall do not block AI crawlers such as GPTBot, OAI-SearchBot and ClaudeBot.</li>
<li><strong>Test it.</strong> The proposal suggests giving an agent only your llms.txt and asking it questions about your business.</li>
<li><strong>Update it</strong> whenever services, prices or projects change.</li>
</ol>
<p>On WordPress, a plugin or a manual upload to the site root works. On a custom Next.js or static site it is just a file in the public folder, which is one small reason I cover it in <a href="/blog/wordpress-vs-custom-website-tour-operators/">WordPress vs a custom website for tour operators</a>.</p>

<h2>How I use llms.txt on real sites</h2>
<p>I add llms.txt to every site I build, because it costs little and keeps the facts in one place. Two examples:</p>
<ul>
<li><strong>This site.</strong> It publishes an llms.txt of roughly 120 lines and a much longer llms-full.txt, linked from the head of every page. robots.txt explicitly allows GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot and Google-Extended, and because Cloudflare sits in front of GitHub Pages, its bot settings have to allow them too. It sits alongside FAQPage, Service and BlogPosting structured data and an RSS feed.</li>
<li><strong><a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a></strong>, a Pakistan tour operator I moved from WordPress to a custom Next.js site, ships with llms.txt describing its tours, regions and contact details.</li>
</ul>
<p>The lesson from both: the file is the easy part. Writing a summary forces you to decide how you want to be described, and that wording should then be consistent across your homepage, about page, Google Business Profile and social profiles.</p>

<h2>Should your website have an llms.txt file?</h2>
<p>Most business, freelancer and product websites should add one, as long as expectations are realistic. It is cheap, harmless for Google, and useful to agents that read it.</p>
<ul>
<li><strong>Add one if</strong> you have documentation, an API, a product, or services you want AI tools to describe accurately.</li>
<li><strong>Do not expect</strong> a ranking boost on Google or guaranteed mentions in ChatGPT.</li>
<li><strong>Keep it honest.</strong> Facts in llms.txt that contradict your pages make you look less reliable, not more.</li>
<li><strong>Put the effort into pages first.</strong> Answer-first pages, clear structure and <a href="/blog/schema-markup-for-small-businesses/">schema markup</a> do more for AI visibility. See <a href="/blog/website-structure-for-aeo/">how to structure a website for AEO</a>.</li>
</ul>
""",
    'sources': [
        ('llmstxt.org: The /llms.txt file proposal', 'https://llmstxt.org/'),
        ('llmstxt.org: Changes (v2 and v2.1)', 'https://llmstxt.org/changes.html'),
        ('Google Search Central: Optimizing for generative AI features (AI features and your website)', 'https://developers.google.com/search/docs/fundamentals/ai-optimization-guide'),
        ('Google Search Central: Introduction to robots.txt', 'https://developers.google.com/search/docs/crawling-indexing/robots/intro'),
        ('OpenAI: Overview of OpenAI crawlers', 'https://platform.openai.com/docs/bots'),
        ('Anthropic: llms.txt for Claude documentation', 'https://docs.claude.com/llms.txt'),
    ],
    'faq': [
        ('Who created llms.txt?', 'Jeremy Howard, co-founder of Answer.AI, proposed llms.txt on September 3, 2024, and maintains the specification at llmstxt.org.'),
        ('Is llms.txt an official web standard?', 'No. It is a community proposal, not a W3C or IETF standard, and no search engine is required to support it. Adoption is strongest among developer documentation sites.'),
        ('Where should I put my llms.txt file?', 'Put it at the root of your domain so it loads at https://yourdomain.com/llms.txt as plain text. Version 2 of the proposal also allows files in subfolders, such as /docs/llms.txt, covering the pages under that path.'),
        ('Can llms.txt hurt my SEO?', 'No. Google says Google Search ignores llms.txt, so having one neither helps nor harms your rankings. Just keep its facts consistent with your visible pages.'),
        ('Does ChatGPT read llms.txt?', 'OpenAI has not documented llms.txt as a signal for ChatGPT search. An agent browsing your site may read it, but being crawlable by OAI-SearchBot and having clear pages matters more.'),
        ("How long should an llms.txt file be?", "Short enough to fit comfortably in an AI model's context: for most business sites, a summary plus 10 to 50 well-described links. Put full page text in llms-full.txt or Markdown copies instead."),
        ('Can llms.txt be added to a WordPress site?', 'Yes. Upload the file to the site root or use a plugin that generates one, then check that security plugins or your host do not block AI crawlers.'),
        ('Can you set up llms.txt for my website?', 'Yes. I write and publish llms.txt, check AI crawler access and add matching schema as part of my <a href="/seo-aeo-services/">SEO and AEO services</a>.'),
    ],
}
