POST = {
    'slug': 'website-structure-for-aeo',
    'title': 'How to Structure a Page for AEO: Website Structure Guide',
    'desc': 'How to structure a page for AEO: a copyable page template, question headings, answer-first sections, internal links and schema that AI tools can quote.',
    'h1': 'How to Structure a Page and Website for AEO',
    'date': '2026-12-09',
    'updated': '2026-12-16',
    'tags': ['AEO', 'Website structure', 'SEO'],
    'service': 'seo-aeo-services',
    'answer': 'A website structured for AEO gives every page one clear H1 naming its topic, uses the questions customers ask as H2 headings, answers each question in the first one or two sentences below it, and organizes the site into distinct page types (home, about, one page per service, case studies, articles) connected by descriptive internal links, with schema that matches the visible content.',
    'takeaways': [
        'AI answer engines quote passages, so each section should open with a direct, standalone answer to its heading.',
        'Use one descriptive H1 per page and question-style H2s where they match what customers actually ask.',
        'Give each service, case study and question its own page, and link them together with descriptive anchor text.',
        'Make sure important content is in the server-rendered HTML, because many AI crawlers do not run JavaScript reliably.',
        'Google says no chunking or special markup is required, so structure pages for readers first; clear structure serves both.',
    ],
    "body": """
<h2>How do you structure a page for AEO?</h2>
<p>To structure a page for AEO, put one H1 that names the topic at the top, answer the main question directly under it, then give each follow-up question its own H2 with the answer in the first one or two sentences. Finish with a short FAQ and links to related pages.</p>
<p>This is the AEO page structure I use for articles, as a template you can copy:</p>
<pre><code>H1: the topic, in the words people search
  Short answer: 40 to 70 words that stand alone
  Key takeaways: 3 to 5 bullets
H2: the main question
  Direct answer, then a table, list or steps
H2: the next question a reader would ask
  Direct answer, then detail and an example
H2: your own experience or data
H2: FAQ (4 to 8 short questions)
Links: the matching service page and related articles</code></pre>
<p>Service pages follow the same order, with the offer, process and proof in place of the middle sections.</p>

<h2>Why does website structure matter for AEO?</h2>
<p>Website structure matters for AEO because AI answer engines quote passages, not whole pages. When a heading asks a question and the paragraph under it answers that question directly, the passage can be lifted and cited with little risk of being misread.</p>
<p>Google explains that its AI features use retrieval from its Search index plus <strong>query fan-out</strong>: the model runs several related searches to answer one question. ChatGPT search, Perplexity and Claude do something similar when they browse. A site that answers the main question and the obvious follow-ups, each in a clearly labelled section, gives all of them more usable passages.</p>
<p>One honest caveat. Google's <a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" rel="noopener" target="_blank">guide to optimizing for generative AI features</a> says you do not need to break content into tiny chunks or rewrite it specially for AI. Good structure is not a trick for machines. It is the same clear organization that helps a busy human reader, and that is why it works.</p>

<h2>What should the H1 do on an AEO-ready page?</h2>
<p>The H1 should state the page's main topic in the words people search, once per page. "Custom Web Application Development" tells people and machines what the page is about; "Welcome" or a slogan tells them nothing.</p>
<ul>
<li><strong>One H1 per page.</strong> Google can handle more than one, but MDN notes that multiple H1s on a page are not considered best practice, and one clear H1 removes ambiguity for screen readers and parsers.</li>
<li><strong>Not the logo.</strong> Logos, taglines and big decorative text should be styled paragraphs, not headings.</li>
<li><strong>Homepage H1 says who and what.</strong> For a freelancer, name and role; for a business, what it does and where.</li>
<li><strong>Consistent with the title tag</strong>, though the two do not need to be identical.</li>
</ul>

<h2>How should you write H2 and H3 headings for AEO?</h2>
<p>Write H2s as the questions customers actually ask, where that reads naturally, and use H3s for steps or sub-points beneath them. The heading outline alone should read like a useful table of contents.</p>
<p>Good question headings come from real sources: sales calls, enquiry emails, Google's "People also ask" boxes and Search Console queries. "How much does a tour operator website cost?" beats "Pricing" because it matches the way the question is asked. My <a href="/blog/keyword-research-for-aeo/">keyword research for AEO</a> guide covers how to collect these.</p>
<p>Do not force it. Section labels like "Our process" are fine where a question would sound awkward, and heading levels should not skip (an H4 directly under an H2 confuses screen readers and parsers alike).</p>

<h2>How do you write answer-first sections?</h2>
<p>An answer-first section gives the complete answer in its first one or two sentences, then adds detail, examples and caveats. Here is the pattern I follow for every heading:</p>
<ol>
<li><strong>Restate the subject.</strong> Write "A tour operator website typically costs..." rather than "It costs...", so the sentence makes sense when quoted alone.</li>
<li><strong>Answer in 40 to 60 words.</strong> Long enough to be complete, short enough to quote.</li>
<li><strong>Add the specifics.</strong> Ranges, steps, named examples, trade-offs.</li>
<li><strong>Use the right format.</strong> Numbered lists for processes, bullets for options, tables for comparisons.</li>
<li><strong>Close the loop.</strong> Link to the service page or deeper article that continues the topic.</li>
</ol>
<p>Short paragraphs of two to four sentences help too. A 300-word paragraph that answers three questions at once is hard for anyone to quote, and it hides the one sentence a reader or an AI tool was looking for.</p>

<h2>Which pages does an AEO-ready website need?</h2>
<p>An AEO-ready website gives each distinct job its own page: one page that answers "who are you", one per service, one per project and one per common question. Cramming everything onto a single long page blurs what each part is about.</p>
<table>
<thead>
<tr><th>Page type</th><th>Job it does</th><th>Matching schema</th></tr>
</thead>
<tbody>
<tr><td>Homepage</td><td>Who, what, where, proof</td><td>Person or Organization</td></tr>
<tr><td>About</td><td>Identity facts and credentials</td><td>Person or Organization</td></tr>
<tr><td>Service pages</td><td>One service, process, FAQ</td><td>Service, FAQPage</td></tr>
<tr><td>Case studies</td><td>Original, specific evidence</td><td>CreativeWork or Article</td></tr>
<tr><td>Articles</td><td>One question, fully answered</td><td>BlogPosting</td></tr>
</tbody>
</table>
<p>Add BreadcrumbList on every inner page, and an <a href="/blog/what-is-llms-txt/">llms.txt file</a> that summarizes the site for AI agents. My <a href="/blog/schema-markup-for-small-businesses/">schema markup guide</a> has examples of each type.</p>

<h3>What about SaaS and B2B sites?</h3>
<p>SaaS buyers ask assistants comparison and fit questions, so give them pages to quote: a plain "what it is and who it is for" product page, one page per use case or industry, honest comparison pages, a pricing page in real HTML rather than images or a calculator only, and public documentation. Each should open with a direct answer.</p>

<h2>How should internal links and URLs be organized?</h2>
<p>Organize internal links as hubs and spokes: service pages are hubs, and related articles and case studies link to them and to each other with descriptive anchor text. This tells crawlers which pages matter and how topics connect.</p>
<ul>
<li><strong>Use real links.</strong> Google can only reliably follow <code>&lt;a href&gt;</code> links; buttons that navigate with JavaScript alone may not be crawled.</li>
<li><strong>Descriptive anchors.</strong> "custom web application development" beats "click here".</li>
<li><strong>Readable URLs.</strong> Short, lowercase, hyphenated words like <code>/blog/website-structure-for-aeo/</code>.</li>
<li><strong>No orphans.</strong> Every page should be reachable from at least one other page and listed in the sitemap.</li>
<li><strong>Surface new content.</strong> Link the latest articles from the homepage so they are discovered quickly.</li>
</ul>

<h2>Do JavaScript-heavy sites need a different structure?</h2>
<p>Yes, in one important way: the headings and answers must be present in the HTML the server sends, not only after JavaScript runs. Google renders JavaScript, but many AI crawlers fetch raw HTML and do not run scripts reliably, so a client-side React app can look nearly empty to them.</p>
<p>The fix is server-side rendering or static generation, which frameworks such as Next.js provide. Test it by viewing the page source (not the inspector) and checking that your H1, H2s and answer paragraphs appear as text. I compare the options in <a href="/blog/nextjs-vs-react-business-website/">Next.js vs React for a business website</a>.</p>

<h2>Do FAQ sections and schema still matter for AEO?</h2>
<p>Yes, but for understanding rather than rich results. Since 2023 Google shows FAQ rich results only for a small set of well-known government and health sites, yet a short FAQ still captures follow-up questions in a format both readers and AI tools can quote.</p>
<p>End important pages with four to eight FAQs covering cost, timelines, how it works, who it is for and how to start. If you add FAQPage schema, the marked-up questions and answers must match the visible text. Google states that structured data is not required for its AI features, so treat schema as clarification of a well-built page, not a substitute for one. The same goes for <a href="/blog/how-to-show-up-in-google-ai-overviews/">appearing in AI Overviews</a>.</p>

<h2>How I structure websites for AEO</h2>
<p>This site is my working example. Every page has one H1, service pages open with a direct answer and end with an FAQ, and each page carries JSON-LD for its type: Service and FAQPage on services, BlogPosting and BreadcrumbList on articles. Articles link to the matching service page, and the newest ones are listed automatically on the homepage. llms.txt, llms-full.txt and an RSS feed sit alongside, and new URLs are pinged to Bing through IndexNow.</p>
<p>I applied the same approach when moving <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a> from WordPress to a custom Next.js site: server-rendered pages per tour and region, clear headings, and an llms.txt from launch. For a content-heavy project like the <a href="/projects/ismaili-books-digital-library/">Ismaili Books digital library</a>, with 314 books in 9 languages, the same principle shows up as one clear page per item with consistent headings and search, so both people and machines can find the right record.</p>
<p>To plan what fills this structure, see my <a href="/blog/aeo-strategy-step-by-step/">step-by-step AEO strategy</a>. To check whether it works, see <a href="/blog/how-to-measure-aeo-geo-success/">how to measure AEO success</a>.</p>
""",
    'sources': [
        ('Google Search Central: Optimizing for generative AI features (AI features and your website)', 'https://developers.google.com/search/docs/fundamentals/ai-optimization-guide'),
        ('Google Search Central: SEO Starter Guide', 'https://developers.google.com/search/docs/fundamentals/seo-starter-guide'),
        ('Google Search Central: Make your links crawlable', 'https://developers.google.com/search/docs/crawling-indexing/links-crawlable'),
        ('Google Search Central: URL structure best practices', 'https://developers.google.com/search/docs/crawling-indexing/url-structure'),
        ('MDN Web Docs: HTML heading elements', 'https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/Heading_Elements'),
        ('Google Search Central: FAQPage structured data', 'https://developers.google.com/search/docs/appearance/structured-data/faqpage'),
    ],
    'faq': [
        ('What is the best page structure for AEO?', 'One H1, a 40 to 70 word direct answer, question-style H2s that each open with their own answer, then a short FAQ and links to related pages. Readers can skim it and AI tools can quote any section on its own.'),
        ('How many H1 tags should a page have for AEO?', 'One. A single H1 that names the page topic in the words people search is clearest for readers, screen readers and AI tools.'),
        ('Should every heading be a question?', 'No. Use question headings where they match how customers ask, and plain labels where a question would sound forced. The outline should read naturally.'),
        ('How long should an answer paragraph be for AEO?', 'Aim for a 40 to 60 word direct answer at the start of each section, then as much detail as the topic needs.'),
        ('Is a long single page or many short pages better for AEO?', 'Usually one page per distinct topic or service. Google says there is no ideal page length, but separate pages make it clear what each one answers and give AI tools a precise URL to cite.'),
        ('Does site speed affect AEO?', 'Indirectly. Google lists good page experience among its recommendations for AI features, and slow or script-dependent pages are harder for crawlers and readers to use.'),
        ('Do I need to rebuild my website to improve AEO structure?', 'Often not. Rewriting headings, adding answer-first openings, splitting crowded pages and fixing internal links can be done on most existing sites; a rebuild is mainly needed when content only renders with client-side JavaScript.'),
        ('Can you restructure my website for AEO?', 'Yes. I audit headings, page types, internal links, rendering and schema, then implement the changes as part of my <a href="/seo-aeo-services/">SEO and AEO services</a>.'),
    ],
}
