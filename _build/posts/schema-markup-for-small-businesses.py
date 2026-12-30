POST = {
    'slug': 'schema-markup-for-small-businesses',
    'title': 'Schema Markup for Small Businesses: What to Add in 2026',
    'desc': 'Schema markup for small businesses: the 6 types to add, a copy-paste LocalBusiness JSON-LD example, which rich results still work, and how to test it.',
    'h1': 'Schema Markup for Small Businesses: Which Structured Data Should You Add?',
    'date': '2026-12-09',
    'updated': '2026-12-16',
    'tags': ['Schema markup', 'Technical SEO', 'AEO'],
    'service': 'seo-aeo-services',
    'answer': "Schema markup for a small business means adding JSON-LD structured data that describes who you are and what you offer: Organization or LocalBusiness on the homepage, WebSite for your site name, BreadcrumbList on inner pages, Service or Product on offer pages, and Article on blog posts. It helps Google and AI tools understand your pages and makes some rich results possible, but it is not a direct ranking boost.",
    'takeaways': [
        "Schema markup is JSON-LD code that states facts about your business and pages in the schema.org vocabulary search engines understand.",
        "It helps search engines and AI tools understand your content and can make pages eligible for some rich results, but it does not directly raise rankings.",
        "Most small businesses need Organization or LocalBusiness, WebSite, BreadcrumbList, Service or Product, and Article, all linked with consistent @id values.",
        "FAQ rich results are now shown only for well-known government and health sites, so add FAQPage for clarity, not for a search feature.",
        "Mark up only what visitors can see, and test every template with the Rich Results Test and the Schema Markup Validator.",
    ],
    "body": """
<h2>What is schema markup?</h2>
<p><strong>Schema markup</strong> (structured data) is code that describes the facts on a page in a format machines can read without guessing. It uses the shared vocabulary published at <a href="https://schema.org/docs/gs.html" rel="noopener" target="_blank">schema.org</a>, which Google, Bing and other search engines support.</p>
<p>Google recommends the <strong>JSON-LD</strong> format where your setup allows it: a <code>&lt;script type="application/ld+json"&gt;</code> block in the page that visitors never see. It sits apart from your design, so you can add or change it without touching the layout.</p>

<h2>Does schema markup help SEO and AI search?</h2>
<p>Schema markup helps search engines understand your pages and can make them eligible for rich results, but Google does not treat it as a direct ranking factor. Think of it as removing ambiguity rather than adding points.</p>
<ul>
<li><strong>Understanding:</strong> it states plainly that this is a business, this is its address and phone, these are its services and this person wrote this article. Google uses structured data to understand page content and the entities behind it.</li>
<li><strong>Eligibility, not a guarantee:</strong> valid markup makes a page eligible for features such as product details, breadcrumbs or a business logo. Google decides whether to show them.</li>
<li><strong>AI answers:</strong> AI search tools work best when facts are clear and consistent. Schema that matches your visible text, your Google Business Profile and your social profiles reinforces the same facts everywhere. It is one input, not a switch that gets you cited. For the wider picture, see <a href="/blog/how-to-show-up-in-google-ai-overviews/">how to show up in Google AI Overviews</a> and <a href="/blog/how-to-measure-aeo-geo-success/">how to measure AEO success</a>.</li>
</ul>

<h2>Which schema types should a small business add?</h2>
<p>Most small business websites need five or six schema types, placed on the pages they describe. Start with the homepage entity, because every other type points back to it.</p>
<table>
<thead><tr><th>Page</th><th>Schema type</th><th>What it tells search engines</th></tr></thead>
<tbody>
<tr><td>Homepage</td><td>Organization or LocalBusiness</td><td>Name, logo, address, phone, hours, profiles</td></tr>
<tr><td>Homepage</td><td>WebSite</td><td>Your preferred site name</td></tr>
<tr><td>Inner pages</td><td>BreadcrumbList</td><td>Where the page sits in the site</td></tr>
<tr><td>Service or product pages</td><td>Service or Product</td><td>What you sell, who provides it, where</td></tr>
<tr><td>About or author page</td><td>Person</td><td>Founder or author, role, profiles</td></tr>
<tr><td>Blog posts</td><td>Article or BlogPosting</td><td>Headline, author, dates, image</td></tr>
</tbody>
</table>
<h3>Choose the most specific LocalBusiness subtype</h3>
<p>schema.org has subtypes such as <code>TravelAgency</code>, <code>Restaurant</code>, <code>Dentist</code> and <code>LegalService</code>. Use the most specific one that fits. A tour operator is better described as a TravelAgency than as a generic LocalBusiness. If you do not serve customers at a physical address, Organization is usually the honest choice.</p>
<h3>Link everything with one @id</h3>
<p>Give your business (or yourself, for a freelancer) a stable <code>@id</code>, such as <code>https://example.com/#organization</code>, and reference it as the <code>provider</code>, <code>publisher</code> or <code>author</code> on every other page. This tells search engines that all your pages describe the same entity, instead of leaving them to work it out.</p>

<h2>Which rich results can a small business still get?</h2>
<p>Fewer than a few years ago. Google has narrowed several rich result types, so add schema for understanding first and treat any rich result as a bonus.</p>
<ul>
<li><strong>FAQ rich results:</strong> since August 2023, Google shows them only for well-known, authoritative government and health websites. Most businesses will not get the expandable FAQ in results. FAQPage markup is still valid and still describes your questions clearly.</li>
<li><strong>How-to rich results:</strong> deprecated in the same change.</li>
<li><strong>Review stars on your own business:</strong> Google does not show star ratings for reviews a LocalBusiness or Organization publishes about itself on its own site.</li>
<li><strong>Still available:</strong> logo and business details through Organization and LocalBusiness, site names through WebSite, breadcrumbs, product snippets and merchant listings, events and articles, subject to each feature's guidelines. For online stores, Product markup also feeds AI shopping assistants; see <a href="/blog/ai-shopping-agents-agentic-commerce/">how to get your products found by AI shopping agents</a>.</li>
</ul>
<p>Google's <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery" rel="noopener" target="_blank">structured data search gallery</a> lists the features currently supported. Check it before building markup for a specific rich result.</p>

<h2>What does LocalBusiness JSON-LD look like?</h2>
<p>Here is a minimal LocalBusiness example for an Islamabad tour operator. Replace every value with your real details, and only include properties that also appear on the page.</p>
<pre><code>&lt;script type="application/ld+json"&gt;
{
  "@context": "https://schema.org",
  "@type": "TravelAgency",
  "@id": "https://example.com/#organization",
  "name": "Example Tours",
  "url": "https://example.com/",
  "logo": "https://example.com/logo.png",
  "telephone": "+92-300-0000000",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Islamabad",
    "addressCountry": "PK"
  },
  "sameAs": ["https://www.facebook.com/example"]
}
&lt;/script&gt;</code></pre>
<p>Add <code>openingHoursSpecification</code>, <code>geo</code> and <code>areaServed</code> if they apply. The <code>sameAs</code> list should point to your official profiles, which helps connect your site to the same business elsewhere on the web.</p>

<h2>How do you add schema markup to your website?</h2>
<p>Add it per template, not per page, so every new page gets correct markup automatically.</p>
<ol>
<li><strong>List your page templates:</strong> homepage, service page, blog post, contact page and so on.</li>
<li><strong>Pick the types</strong> for each template from the table above.</li>
<li><strong>Write the JSON-LD</strong> using the values already visible on the page: the same name, price, address and dates.</li>
<li><strong>Add it to the template.</strong> In WordPress, an SEO plugin covers the basics; add custom JSON-LD for anything it misses. In Next.js or another framework, generate it from the same data that renders the page.</li>
<li><strong>Test one page per template</strong> with the Rich Results Test and the Schema Markup Validator.</li>
<li><strong>Deploy and monitor</strong> the enhancement reports in Google Search Console after Google recrawls.</li>
</ol>

<h2>How do you test schema markup?</h2>
<p>Use two free tools, because they answer different questions.</p>
<ul>
<li><strong>Google's Rich Results Test</strong> checks whether a page is eligible for Google rich results and shows errors that block them. It ignores schema types Google does not use for rich results.</li>
<li><strong>Schema Markup Validator</strong> (validator.schema.org) checks any schema.org markup, including types Google does not display, such as Service.</li>
<li><strong>Search Console enhancement reports</strong> show errors and warnings across the whole site once Google has crawled it, which catches template bugs you missed.</li>
</ul>
<p>Warnings about missing recommended properties are not errors. Fill them in when you genuinely have the data. Never invent values to clear a warning.</p>

<h2>What does "site markup is abnormally small" mean?</h2>
<p>"Site markup is abnormally small" is a warning from Moz's Spam Score, not from Google. It means a page has a lot of visible text compared with its HTML, CSS and JavaScript. It refers to page code in general, not to schema markup, so adding JSON-LD is not the fix.</p>
<p>Moz's reasoning was that established sites tend to invest in design and scripts, so a page that is almost all text looked unusual across the spam sites it studied. It was one of 17 flags in the original score, and Moz said a few flags on their own are no cause for concern.</p>
<ul>
<li><strong>If the page is a fast, clean, text-rich article:</strong> ignore it. Lean code is good for visitors, and you should never add code just to change a ratio.</li>
<li><strong>If the page really is bare:</strong> add what visitors would expect anyway, such as navigation, contact details, images, an about page and internal links.</li>
<li><strong>If your site shows several flags at once:</strong> look for real problems such as thin pages, missing contact information or poor-quality links.</li>
</ul>

<h2>What schema mistakes should you avoid?</h2>
<p>The most serious mistake is marking up content that is not on the page. Google's structured data policies say markup must represent the visible content, and spammy or misleading structured data can lead to a manual action that removes rich result eligibility.</p>
<ul>
<li><strong>Fake or self-written reviews</strong> marked up as customer ratings.</li>
<li><strong>Wrong business type</strong>, often a plugin default that calls a consultancy a "Store".</li>
<li><strong>Stale details:</strong> an old phone number or address in schema that no longer matches the page or your Google Business Profile.</li>
<li><strong>Duplicate entities:</strong> two plugins each outputting a different Organization, with different names or logos.</li>
<li><strong>FAQPage on pages with no visible FAQ</strong>, added only in the hope of a rich result.</li>
</ul>
<p>A schema check is part of every <a href="/blog/what-is-an-seo-audit/">SEO audit</a> I run, because these errors are easy to miss and easy to fix.</p>

<h2>How I use schema markup on this site</h2>
<p>This site is built as a working example. Every page outputs JSON-LD generated from the same data that renders the page, so the markup cannot drift from the visible content. I use Person, WebSite, ProfilePage, Service, CreativeWork, BlogPosting, FAQPage and BreadcrumbList, all linked to a single Person <code>@id</code>, so every service page and article points to the same author.</p>
<p>The FAQ sections you see on service pages and posts like this one are marked up as FAQPage. I do not expect FAQ rich results from them, since this is not a government or health site. They are there because they describe real questions clearly (found through <a href="/blog/keyword-research-for-aeo/">keyword research for AEO</a>), and the same answers also appear in the site's <a href="/blog/what-is-llms-txt/">llms.txt and llms-full.txt</a> files for AI tools.</p>
<p>On custom builds such as the <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk rebuild</a>, a move from WordPress to Next.js, the SEO structure and the llms.txt file were planned with the pages from the start rather than bolted on with plugins afterwards. I treat structured data the same way: as part of the template, not an add-on. That approach is part of my <a href="/tourism-website-development/">tourism website development</a> work and pairs well with an <a href="/blog/website-structure-for-aeo/">AEO-friendly site structure</a>.</p>
""",
    'sources': [
        ('Search Engine Land: Moz adds spam analysis (the original 17 flags)', 'https://searchengineland.com/moz-open-site-explorer-adds-spam-analysis-for-risky-links-217694'),
        ('Google Search Central: Introduction to structured data', 'https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data'),
        ('Google Search Central: General structured data guidelines', 'https://developers.google.com/search/docs/appearance/structured-data/sd-policies'),
        ('Google Search Central: Local business structured data', 'https://developers.google.com/search/docs/appearance/structured-data/local-business'),
        ('Google Search Central: Organization structured data', 'https://developers.google.com/search/docs/appearance/structured-data/organization'),
        ('Google Search Central Blog: Changes to HowTo and FAQ rich results', 'https://developers.google.com/search/blog/2023/08/howto-faq-changes'),
        ('schema.org: Getting started with schema.org', 'https://schema.org/docs/gs.html'),
    ],
    'faq': [
        ('Is "site markup is abnormally small" a Google penalty?', 'No. It is a Moz Spam Score flag for pages with far more visible text than code. Google does not use that score, and a fast, text-rich page can trigger it without having any problem.'),
        ('What is the best format for schema markup?', 'JSON-LD. Google recommends it where your setup allows, because it is easiest to add and maintain and keeps structured data separate from the visible HTML.'),
        ('Does schema markup improve Google rankings?', 'Not directly. It helps Google understand your content and can make pages eligible for rich results, which can change how your listing looks, but valid markup alone does not move rankings.'),
        ('Is FAQ schema still worth adding in 2026?', 'Only where a page has a genuine, visible FAQ. Google now shows FAQ rich results only for well-known government and health sites, so the value for most businesses is clarity for search engines and AI tools, not a search feature.'),
        ('Can I add schema markup to WordPress without coding?', 'Yes. SEO plugins add Organization, WebSite, BreadcrumbList and Article markup automatically. You may need custom JSON-LD for Service pages or a specific LocalBusiness subtype.'),
        ('How many schema types can one page have?', 'Several. A service page can include Service, BreadcrumbList and FAQPage together, ideally linked to your Organization or Person through @id references.'),
        ('How long does it take Google to show schema changes?', 'Google has to recrawl the page first, which can take days to weeks. Use URL Inspection in Search Console to request a recrawl of important pages.'),
        ('Can you add schema markup to my website?', 'Yes. I plan, write and test JSON-LD for each page template and fix existing errors. See my <a href="/seo-aeo-services/">SEO and AEO services</a>.'),
    ],
}
