POST = {
    'slug': 'what-is-an-seo-audit',
    'title': 'What Is an SEO Audit? Free 25-Point Checklist (2026)',
    'desc': "What an SEO audit is, what it checks, how long it takes and what drives the cost, plus a free 25-point SEO audit checklist you can run with free tools.",
    'h1': 'What Is an SEO Audit? A Practical Guide and Free 25-Point Checklist',
    'date': '2026-12-09',
    'updated': '2026-12-10',
    'tags': ['SEO audit', 'Technical SEO', 'Search Console'],
    'service': 'seo-aeo-services',
    'answer': "An SEO audit is a structured review of a website that finds what stops it from being crawled, indexed, ranked and quoted by search engines and AI answer tools. It checks indexing, technical health and speed, on-page content, structured data, internal links, authority and local signals, then ends with a prioritized list of fixes, each tied to the affected URLs.",
    'takeaways': [
        "An SEO audit is a diagnosis: it lists what blocks crawling, indexing, ranking and AI citation, with the affected URLs and a fix for each.",
        "Start with indexing in Google Search Console, because no amount of content or schema helps a page Google has not indexed.",
        "Free tools (Search Console, Bing Webmaster Tools, PageSpeed Insights, the Rich Results Test and Screaming Frog's free tier) cover most small-site audits.",
        "A useful audit report ranks issues by impact and effort instead of dumping hundreds of warnings from a crawler.",
        "Run a full audit once or twice a year and a quick check after every redesign, migration or domain change.",
    ],
    "body": """
<h2>What is an SEO audit, in plain terms?</h2>
<p>An <strong>SEO audit</strong> is a health check for a website's visibility in search. It answers four questions: can search engines find your pages, can they index them, do the pages deserve to rank for what customers search, and is anything technical holding them back.</p>
<p>A good audit is not a score out of 100 from an automated tool. It is a short list of real problems, the exact URLs affected, why each one matters and how to fix it. In 2026 it should also check whether AI answer engines such as Google's AI Overviews, ChatGPT search and Perplexity can read and quote your pages, which is the focus of <a href="/blog/what-is-aeo-answer-engine-optimization/">answer engine optimization (AEO)</a>.</p>

<h2>What does an SEO audit check?</h2>
<p>A complete SEO audit covers seven areas, from basic indexing to AI readiness. The table shows what each area checks and the free tool I use for it.</p>
<table>
<thead><tr><th>Area</th><th>What it checks</th><th>Free tool</th></tr></thead>
<tbody>
<tr><td>Indexing</td><td>Pages found, indexed or excluded</td><td>Search Console</td></tr>
<tr><td>Technical</td><td>Status codes, redirects, canonicals, HTTPS</td><td>Screaming Frog</td></tr>
<tr><td>Speed and UX</td><td>Core Web Vitals on mobile</td><td>PageSpeed Insights</td></tr>
<tr><td>On-page</td><td>Titles, descriptions, headings, answers</td><td>Screaming Frog</td></tr>
<tr><td>Structured data</td><td>Valid schema matching visible content</td><td>Rich Results Test</td></tr>
<tr><td>Links</td><td>Internal links, orphan pages, backlinks</td><td>Search Console Links</td></tr>
<tr><td>Local and AI</td><td>Business profile, crawler access, llms.txt</td><td>Manual review</td></tr>
</tbody>
</table>

<h2>Free 25-point SEO audit checklist</h2>
<p>This is the checklist I run on small business sites. Work through it in order, because indexing problems make everything after them irrelevant.</p>
<h3>Indexing (1 to 5)</h3>
<ol>
<li>The site is verified in Google Search Console and Bing Webmaster Tools.</li>
<li>An XML sitemap is submitted and lists only live, indexable, canonical URLs that return status 200.</li>
<li>robots.txt does not block important pages, CSS or JavaScript.</li>
<li>The Page indexing report shows no important URLs under "Crawled, currently not indexed" or "Excluded by noindex tag".</li>
<li>Each page has one canonical URL, and the http, www and trailing-slash variants 301-redirect to it.</li>
</ol>
<h3>Technical health (6 to 11)</h3>
<ol start="6">
<li>No internal links point to 404 pages.</li>
<li>No redirect chains: old URLs go to the final URL in a single 301.</li>
<li>HTTPS everywhere, with no mixed-content warnings.</li>
<li>Core Web Vitals pass on mobile: LCP within 2.5 seconds, INP within 200 milliseconds, CLS below 0.1.</li>
<li>Images are compressed, served at the size they display, and have descriptive alt text.</li>
<li>The main content is in the HTML the server returns, not only injected later by JavaScript.</li>
</ol>
<h3>On-page (12 to 17)</h3>
<ol start="12">
<li>Every page has a unique title, roughly 50 to 60 characters, with the main topic near the start.</li>
<li>Every page has a unique meta description that gives a reason to click.</li>
<li>One H1 per page, with H2 and H3 headings that follow a logical outline.</li>
<li>The first paragraph answers the page's main question directly.</li>
<li>Key pages answer the real questions customers ask, in visible text.</li>
<li>No two pages target the same query with near-identical content.</li>
</ol>
<h3>Structured data (18 to 21)</h3>
<ol start="18">
<li>Organization, LocalBusiness or Person schema describes who runs the site.</li>
<li>Service, Product or Article schema is on the pages it describes.</li>
<li>BreadcrumbList is on inner pages, and every schema value matches what visitors can see.</li>
<li>The Rich Results Test and Schema Markup Validator show no errors. My guide to <a href="/blog/schema-markup-for-small-businesses/">schema markup for small businesses</a> covers which types to use.</li>
</ol>
<h3>Authority, local and AI (22 to 25)</h3>
<ol start="22">
<li>Important pages are linked from the homepage or main navigation, and no key page is an orphan.</li>
<li>Your business name, description and website link are identical across social profiles and directories.</li>
<li>robots.txt does not block AI crawlers you want citing you, and an <a href="/blog/what-is-llms-txt/">llms.txt file</a> summarizes the site.</li>
<li>Google Business Profile is complete and links to the site, if you serve local customers.</li>
</ol>

<h2>How do you do an SEO audit step by step?</h2>
<p>Gather data first, then diagnose, then prioritize. Jumping straight to fixes based on one tool's warnings is how audits go wrong.</p>
<ol>
<li><strong>Collect the baseline.</strong> Export the last 3 to 6 months of clicks, impressions and top queries from Search Console so you can measure the effect of fixes later. If you are unsure which tool shows what, see <a href="/blog/google-search-console-vs-google-analytics/">Search Console vs Google Analytics</a>.</li>
<li><strong>Check indexing.</strong> Open the Page indexing report and the Sitemaps report. Note which important URLs are not indexed and the reason Google gives.</li>
<li><strong>Crawl the site.</strong> Run a crawler over every URL and export status codes, redirects, canonicals, titles, descriptions and H1s.</li>
<li><strong>Test speed on real templates.</strong> Run PageSpeed Insights on the homepage, one service page, one blog post and one listing page rather than every URL.</li>
<li><strong>Validate structured data</strong> on one page of each template type.</li>
<li><strong>Review content against search intent.</strong> Search your target queries yourself and compare your page with what ranks and what AI answers quote.</li>
<li><strong>Write the fix list</strong> with each issue, the URLs affected, the fix, and a priority.</li>
</ol>

<h2>Which free SEO audit tools should you use?</h2>
<p>For a site under a few hundred pages, free tools are enough. Paid suites mainly add backlink data, keyword volumes and scheduled crawls.</p>
<ul>
<li><strong>Google Search Console:</strong> the only source of truth for how Google indexes your site. Use Page indexing, URL Inspection, Sitemaps, Core Web Vitals and Links.</li>
<li><strong>Bing Webmaster Tools:</strong> the same view for Bing, which also feeds several AI search products.</li>
<li><strong>PageSpeed Insights or Lighthouse:</strong> lab and field data for Core Web Vitals.</li>
<li><strong>Rich Results Test and Schema Markup Validator:</strong> Google eligibility and general schema.org validity.</li>
<li><strong>Screaming Frog SEO Spider:</strong> the free version crawls up to 500 URLs, enough for most small business sites.</li>
</ul>

<h2>How long does an SEO audit take, and what does it cost?</h2>
<p>A small business site of up to about 50 pages typically takes one to three working days to audit properly. A site with hundreds of pages, several languages or an online store can take one to three weeks.</p>
<p>Cost depends on three things: the number of page templates (not just the number of pages), whether the audit includes content and keyword work, and whether fixes are included. An audit that only lists problems is cheaper up front, but if your developer then has to interpret it, you pay twice. In Pakistan and other markets with many freelancers, quotes vary widely, so compare what is delivered, not the headline price.</p>
<table>
<thead><tr><th>Site type</th><th>Typical audit time</th><th>Main focus</th></tr></thead>
<tbody>
<tr><td>Brochure site, up to 50 pages</td><td>1 to 3 days</td><td>Indexing, on-page, schema</td></tr>
<tr><td>Blog or content site</td><td>3 to 7 days</td><td>Duplicates, internal links</td></tr>
<tr><td>Online store or portal</td><td>1 to 3 weeks</td><td>Crawl budget, facets, speed</td></tr>
<tr><td>After a domain move</td><td>1 to 2 days</td><td>Redirects, canonicals</td></tr>
</tbody>
</table>

<h2>What should an SEO audit report include?</h2>
<p>A useful report starts with a one-page summary of the five to ten issues that matter most, then lists every issue with its affected URLs, why it matters, the exact fix and a priority.</p>
<p>I prioritize with two questions: how much traffic or revenue does this issue touch, and how hard is it to fix? A missing redirect on a page that gets most of your leads beats a hundred images with missing alt text. Warnings that affect pages nobody visits or that Google ignores anyway go at the bottom, or are left out.</p>
<p>If the site recently moved, the report should also confirm the redirect map. See <a href="/blog/change-domain-without-losing-seo/">how to change domain without losing SEO</a> for what that check involves.</p>

<h2>How I audit sites, and what I usually find</h2>
<p>I audit as a developer, so I check the HTML and server responses directly rather than relying only on a tool's summary. When I rebuilt <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>, a Pakistan tour operator's site, moving it from WordPress to custom Next.js, the audit drove the build: the redirect map, canonical URLs, answer-first page structure and an llms.txt file were planned before any design work.</p>
<p>On this site I hit two problems that a surface-level audit tool would miss. After moving from a github.io address to a custom domain behind Cloudflare, Search Console reported "Duplicate, Google chose different canonical than user" and 404s on Cloudflare's email-protection URLs. I wrote up both in <a href="/blog/fix-search-console-canonical-cloudflare-404/">fixing Google's chosen canonical and Cloudflare 404s</a>.</p>
<p>The patterns I see most on small business sites are consistent: duplicate titles from a template, service pages with no direct answer in the first paragraph, schema copied from a plugin that describes the wrong business type, and pages that exist but are linked from nowhere.</p>

<h2>What are the most common SEO audit mistakes?</h2>
<p>The biggest mistake is treating every tool warning as equally urgent. Automated scores flag hundreds of minor items and bury the one indexing problem that matters.</p>
<ul>
<li><strong>Skipping Search Console.</strong> A crawler shows what could go wrong. Search Console shows what Google actually did.</li>
<li><strong>Fixing symptoms, not templates.</strong> If 200 pages share a duplicate title, fix the template once.</li>
<li><strong>Blocking pages in robots.txt to remove them.</strong> Google can still index a blocked URL without its content. Use noindex or a redirect instead.</li>
<li><strong>No baseline.</strong> Without before-and-after data you cannot tell whether the fixes worked.</li>
<li><strong>Ignoring Bing and AI crawlers.</strong> Several AI answer tools rely on Bing's index or their own crawlers, so blocking them quietly removes you from those answers.</li>
</ul>
<p>If you would rather have the audit and the fixes done in one go, that is what my <a href="/seo-aeo-services/">SEO and AEO services</a> cover.</p>
""",
    'sources': [
        ('Google Search Central: SEO Starter Guide', 'https://developers.google.com/search/docs/fundamentals/seo-starter-guide'),
        ('Search Console Help: Page indexing report', 'https://support.google.com/webmasters/answer/7440203'),
        ('Google Search Central: Core Web Vitals and Search results', 'https://developers.google.com/search/docs/appearance/core-web-vitals'),
        ('web.dev: Web Vitals', 'https://web.dev/articles/vitals'),
        ('Google Search Central: Introduction to robots.txt', 'https://developers.google.com/search/docs/crawling-indexing/robots/intro'),
        ('Google Search Central: Introduction to structured data', 'https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data'),
    ],
    'faq': [
        ('Can I do a free SEO audit myself?', 'Yes. Google Search Console, Bing Webmaster Tools, PageSpeed Insights, the Rich Results Test and the free version of Screaming Frog cover most of the 25 checks in this guide for a small site.'),
        ('How often should I audit my website?', 'Run a full audit once or twice a year, and a quick check after any redesign, CMS change, migration or domain change. Look at Search Console at least monthly between audits.'),
        ('What is the difference between a technical SEO audit and a content audit?', 'A technical audit checks whether search engines can crawl, render and index your pages. A content audit checks whether those pages answer what people search for, and finds thin, outdated or duplicate pages to improve, merge or remove.'),
        ('What is a local SEO audit?', 'A local SEO audit focuses on ranking for nearby customers: Google Business Profile, consistent name, address and phone across directories, reviews, location pages and LocalBusiness schema.'),
        ('Do SEO audit scores from online tools matter?', 'Not on their own. Google does not use third-party audit scores, and a high score can hide a single indexing problem that blocks your most important page.'),
        ('Should an SEO audit cover AI search like ChatGPT and AI Overviews?', 'Yes. Check that AI crawlers are not blocked, that key pages answer questions in their first paragraph, and that facts about your business are consistent everywhere they appear.'),
        ('Can you audit and fix my website?', 'Yes. I audit sites and fix the issues directly in the code, from redirects and canonicals to schema and page structure. See my <a href="/seo-aeo-services/">SEO and AEO services</a>.'),
    ],
}
