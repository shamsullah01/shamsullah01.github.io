POST = {
    'slug': 'aeo-troubleshooting-not-cited-by-ai',
    'title': "AEO Troubleshooting: Why AI Answers Don't Cite Your Site",
    'desc': 'Not showing up in ChatGPT, Perplexity or Google AI Overviews? A step-by-step AEO troubleshooting checklist, a content reviewer checklist and fixes.',
    'h1': 'AEO Troubleshooting: Why AI Answers Do Not Cite Your Site, and How to Fix It',
    'date': '2026-12-28',
    'tags': ['AEO', 'AI search', 'SEO', 'GEO'],
    'service': 'seo-aeo-services',
    'answer': 'When AI answers do not cite your site, check five things in order: AI crawlers can reach the page, the page is indexed in Google and Bing, it answers the exact question in its first lines, it ranks reasonably in normal search, and other trusted sites mention you. Most problems are the first two, and they are the quickest to fix.',
    'takeaways': [
        'Troubleshoot AEO in order: access, indexing, answer quality, search ranking, then authority. Fix the earliest failing step first.',
        'AI assistants mostly find pages through search indexes, so a page that ranks on page five rarely gets cited.',
        'An AEO content review checks that each page answers one question directly, with specifics, sources, an author and a date.',
        'Track a fixed set of 20 to 50 questions across 5 to 10 topics, and test each one the same way every month.',
        'Change one thing at a time and wait for a recrawl, or you will not know which change worked.',
    ],
    "body": """
<h2>Why is my site not showing up in AI answers?</h2>
<p>AI assistants such as ChatGPT, Perplexity, Microsoft Copilot and Google's AI Overviews build answers from pages they can fetch and trust. If your site is missing, one of five things is usually wrong. Work through them in this order, because each step depends on the one before:</p>
<table>
<thead>
<tr><th>Step</th><th>Symptom</th><th>Likely cause</th><th>First fix</th></tr>
</thead>
<tbody>
<tr><td>1. Access</td><td>Not cited anywhere, even for your own brand</td><td>AI crawlers blocked in robots.txt, a firewall or Cloudflare</td><td>Allow OAI-SearchBot, PerplexityBot, Bingbot and Googlebot</td></tr>
<tr><td>2. Indexing</td><td>Page not found with a site: search</td><td>Not indexed in Google or Bing</td><td>Fix errors, submit the sitemap, request indexing</td></tr>
<tr><td>3. Answer</td><td>Indexed, but competitors are quoted instead</td><td>The page does not answer the question directly</td><td>Put a 40 to 60 word answer under a question heading</td></tr>
<tr><td>4. Ranking</td><td>Cited for easy questions, not competitive ones</td><td>The page ranks too low in normal search</td><td>Improve the page and internal links for that query</td></tr>
<tr><td>5. Authority</td><td>Cited sometimes, never recommended</td><td>Few other sites mention you</td><td>Earn mentions on directories, partners and press</td></tr>
</tbody>
</table>

<h2>Step 1: Can AI crawlers reach your pages?</h2>
<p>Each AI service uses its own crawler. If it is blocked, nothing else matters. Check three places:</p>
<ul>
<li><strong>robots.txt.</strong> Open <code>yoursite.com/robots.txt</code> and make sure you are not disallowing Googlebot, Bingbot, OAI-SearchBot (ChatGPT search), PerplexityBot or ClaudeBot. OpenAI's <a href="https://platform.openai.com/docs/bots" rel="noopener" target="_blank">crawler documentation</a> says sites that block OAI-SearchBot will not appear in ChatGPT search answers.</li>
<li><strong>Cloudflare and firewalls.</strong> Cloudflare has <a href="https://www.cloudflare.com/press-releases/2025/cloudflare-just-changed-how-ai-crawlers-scrape-the-internet-at-large/" rel="noopener" target="_blank">changed its AI crawler defaults</a> more than once since 2025, and new domains can block some AI crawlers without the owner noticing. Check the bot and AI crawler settings in your dashboard.</li>
<li><strong>Snippet controls.</strong> A <code>nosnippet</code> or <code>max-snippet:0</code> robots meta tag stops Google using the page in AI Overviews. Google lists these controls in its guide to <a href="https://developers.google.com/search/docs/appearance/snippet" rel="noopener" target="_blank">snippets</a>.</li>
</ul>

<h2>Step 2: Is the page indexed in Google and Bing?</h2>
<p>Google says there is no special setup for AI Overviews and AI Mode: a page must be indexed and eligible to show with a snippet, the same as for normal results (<a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" rel="noopener" target="_blank">Google's AI features guide</a>). Copilot relies on Bing's index, and other assistants use search indexes too.</p>
<ol>
<li>In <strong>Google Search Console</strong>, run URL Inspection on the page. "URL is on Google" is what you want.</li>
<li>In <strong>Bing Webmaster Tools</strong>, check the page is indexed. Many sites set up Search Console and forget Bing.</li>
<li>Submit your sitemap to both, and use IndexNow if your platform supports it so Bing hears about changes quickly.</li>
</ol>
<p>Canonical mistakes are a common hidden cause: Google indexes a different version of the page than the one you edited. I cover that in <a href="/blog/fix-search-console-canonical-cloudflare-404/">fixing Search Console canonical and 404 errors</a>.</p>

<h2>Step 3: Does the page answer the question directly?</h2>
<p>AI answers quote passages, not whole pages. A page can be indexed and still never quoted if the answer is buried under an introduction. Check that:</p>
<ul>
<li>The question appears as a heading, in the words people use.</li>
<li>The first one or two sentences under it answer the question on their own.</li>
<li>The answer includes specifics: numbers, steps, prices, names, dates.</li>
<li>Follow-up questions are answered on the same page, so it covers the topic fully.</li>
</ul>
<p>The page template in <a href="/blog/website-structure-for-aeo/">website structure for AEO</a> shows how to lay this out.</p>

<h2>Step 4: Does the page rank in normal search?</h2>
<p>Because AI assistants search before they answer, pages that rank well are much more likely to be read. In Search Console, open Performance, filter by the page and look at its average position for the question you care about. If it is beyond the first two pages, work on normal SEO first: a clearer title, better internal links from related pages, and content that covers the question better than what ranks now.</p>

<h2>Step 5: Do other sites mention you?</h2>
<p>When an assistant recommends a business rather than explaining a topic, it leans on what other sources say. A site nobody else mentions is a weak candidate. Keep your name, services and location consistent on your Google Business Profile, LinkedIn, directories and partner sites, and earn genuine mentions in industry articles.</p>

<h2>What does an AEO content reviewer check?</h2>
<p>An AEO content review is an editor's pass over a page before or after publishing. This is the checklist I use:</p>
<table>
<thead>
<tr><th>Check</th><th>Pass when</th></tr>
</thead>
<tbody>
<tr><td>One main question</td><td>The page targets one question or a tight group of related ones</td></tr>
<tr><td>Direct answer</td><td>A 40 to 60 word answer appears near the top</td></tr>
<tr><td>Question headings</td><td>H2s are real questions people ask, not clever labels</td></tr>
<tr><td>Specifics</td><td>Numbers, examples and steps instead of general claims</td></tr>
<tr><td>Sources</td><td>Claims link to official or primary sources</td></tr>
<tr><td>Author and date</td><td>A named author with a bio, and a visible published or updated date</td></tr>
<tr><td>Freshness</td><td>Prices, versions and dates are still correct</td></tr>
<tr><td>Structure</td><td>Lists and tables for steps and comparisons</td></tr>
<tr><td>Schema</td><td>Article, breadcrumb and author markup that matches the visible page</td></tr>
<tr><td>Internal links</td><td>Links to the related service page and to deeper articles</td></tr>
</tbody>
</table>

<h2>Do FAQ sections still help with AI answers?</h2>
<p>Yes, but not for the reason they used to. Google <a href="https://developers.google.com/search/blog/2023/08/howto-faq-changes" rel="noopener" target="_blank">limited FAQ rich results in August 2023</a> to well-known government and health sites, so most businesses no longer get the expandable FAQ in search results. FAQ sections still help AEO because each one is a clean question and answer pair that an assistant can quote. Write them from real customer questions, keep answers short and do not repeat the same FAQ on every page.</p>

<h2>Does comparison content help AEO?</h2>
<p>Often, yes. People ask AI assistants to compare options ("X vs Y", "best tool for..."), and a fair comparison table with clear criteria is easy to quote. Two cautions: compare on criteria the reader cares about, and be honest about where competitors are better. One-sided comparisons read as advertising, and assistants increasingly cross-check claims against other sources.</p>

<h2>How many topics and questions should you track for AEO?</h2>
<p>For a small business, track <strong>20 to 50 questions across 5 to 10 topics</strong>. Pick questions that lead to a sale or enquiry, add a few brand questions ("Who is [your business]?") and a few competitor comparisons. Fewer than 20 is too noisy to show a trend; more than 50 becomes a job nobody keeps up. My guide to <a href="/blog/how-to-measure-aeo-geo-success/">measuring AEO and GEO success</a> explains how to turn this list into a citation rate.</p>

<h2>Why do AI rankings change from day to day?</h2>
<p>AI answers are generated fresh each time, so the same question can cite different sources on different days, for different users and in different locations. That is normal. Do not react to one test. Run each question a few times, note how often you are cited, and judge the monthly trend.</p>

<h2>How do you build a repeatable AEO process?</h2>
<ol>
<li><strong>Baseline.</strong> Test your question list once and record which sites are cited.</li>
<li><strong>Diagnose.</strong> For each question you lose, find the first failing step from the table above.</li>
<li><strong>Change one thing per page.</strong> Rewrite the answer, add a table or fix indexing, not all at once.</li>
<li><strong>Log it.</strong> Keep a simple changelog: date, page, what changed and why.</li>
<li><strong>Wait for a recrawl.</strong> Request indexing, then give it two to four weeks.</li>
<li><strong>Retest and compare.</strong> Keep what worked, undo what did not, and repeat monthly.</li>
</ol>
<p>On this site, Search Console's Generative AI features report showed only 10 AI impressions over three months to late December 2026, against about 400 normal search impressions. That is typical for a young site: AI visibility follows search visibility, so most of my effort still goes into steps 2 to 4.</p>
""",
    'sources': [
        ('Google Search Central: AI features and your website', 'https://developers.google.com/search/docs/fundamentals/ai-optimization-guide'),
        ('Google Search Central: Control your snippets in search results', 'https://developers.google.com/search/docs/appearance/snippet'),
        ('Google Search Central Blog: Changes to HowTo and FAQ rich results (August 2023)', 'https://developers.google.com/search/blog/2023/08/howto-faq-changes'),
        ('OpenAI: Overview of OpenAI crawlers', 'https://platform.openai.com/docs/bots'),
        ('Cloudflare: Changes to how AI crawlers access websites (2025)', 'https://www.cloudflare.com/press-releases/2025/cloudflare-just-changed-how-ai-crawlers-scrape-the-internet-at-large/'),
        ('IndexNow: Instantly index your web content', 'https://www.indexnow.org/'),
    ],
    'faq': [
        ('Why is my website not showing in ChatGPT answers?', 'Usually because OAI-SearchBot is blocked, the page is not indexed, or the page does not answer the question directly. Check robots.txt and your firewall first, then indexing, then the content.'),
        ('Why does Google AI Overviews not show my site?', 'Google uses pages that are indexed and eligible for a snippet, and that rank for the question. Check URL Inspection in Search Console, remove nosnippet tags and improve the page for that query.'),
        ('What does an AEO content reviewer check?', 'That each page answers one main question directly near the top, uses question headings, includes specifics and sources, shows an author and date, is up to date, and has matching schema and internal links.'),
        ('How many topics should I track for AEO?', 'Track 20 to 50 questions across 5 to 10 topics, chosen from questions that lead to sales, plus a few brand and comparison questions.'),
        ('How long does it take to fix AEO problems?', 'Access and indexing fixes can show within days to a few weeks after a recrawl. Content and authority improvements usually take one to three months.'),
        ('Do FAQ sections help AEO?', 'Yes. They give assistants clean question and answer pairs to quote, even though Google now shows FAQ rich results only for well-known government and health sites.'),
        ('Why do AI citations change every day?', 'Answers are generated fresh each time and vary by user, location and wording. Test each question several times and judge the monthly trend.'),
        ('Can you find out why my site is not cited by AI?', 'Yes. See my <a href="/seo-aeo-services/">SEO and AEO service</a>. I check access, indexing, content and authority, and give you a prioritized fix list.'),
    ],
}
