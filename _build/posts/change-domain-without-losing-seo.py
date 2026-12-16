POST = {
    'slug': 'change-domain-without-losing-seo',
    'title': 'Change Domain Without Losing SEO: 2026 Migration Checklist',
    'desc': "How to change your domain without losing SEO: a step-by-step checklist for 301 redirects, canonicals, sitemaps and Google's Change of Address tool.",
    'h1': 'How to Change Domain Without Losing SEO: Step-by-Step Checklist',
    'date': '2026-12-09',
    'updated': '2026-12-16',
    'tags': ['Domain migration', 'Technical SEO', 'Search Console'],
    'service': 'seo-aeo-services',
    'answer': "To change your domain without losing SEO, keep the same URL paths, 301-redirect every old URL to its exact new equivalent, and update canonicals, internal links, sitemaps and structured data to the new domain. Verify both domains in Google Search Console, submit the move with the Change of Address tool, and keep the redirects for at least a year. Expect some ranking movement for a few weeks.",
    'takeaways': [
        "Page-to-page 301 redirects from every old URL to its exact new equivalent are the single most important part of a domain change.",
        "Change only the domain if you can; changing URLs, design and content at the same time makes problems harder to diagnose.",
        "Google's Change of Address tool works only for domain-level moves, needs both properties verified and the 301s already live, and stays in effect for 180 days.",
        "Keep the redirects for at least one year, and longer if old URLs still get traffic or links.",
        "Small and medium sites typically settle within a few weeks; a lasting drop usually means missing, chained or wrong redirects.",
    ],
    "body": """
<h2>How to change domain without losing SEO: the checklist</h2>
<p>To change domain without losing SEO, map every old URL to a new one, redirect each with a single 301, switch every on-site reference to the new domain, then submit the move in Search Console. Work through the steps in this order; each is explained below.</p>
<table>
<thead><tr><th>When</th><th>Step</th><th>Done when</th></tr></thead>
<tbody>
<tr><td>Before</td><td>1. List every old URL</td><td>Sitemap, crawl and Search Console lists are merged</td></tr>
<tr><td>Before</td><td>2. Build the 301 redirect map</td><td>Every old URL has one new URL</td></tr>
<tr><td>Before</td><td>3. Verify both domains</td><td>Both show as verified in Search Console</td></tr>
<tr><td>Before</td><td>4. Save a traffic baseline</td><td>Top queries and pages are exported</td></tr>
<tr><td>Move day</td><td>5. Publish the site on the new domain</td><td>Pages return 200 and are not blocked or noindexed</td></tr>
<tr><td>Move day</td><td>6. Switch on the 301s</td><td>Each old URL reaches its new URL in one hop</td></tr>
<tr><td>Move day</td><td>7. Update canonicals, links, sitemap and schema</td><td>No page mentions the old domain</td></tr>
<tr><td>Move day</td><td>8. Submit Change of Address</td><td>Search Console shows the move in progress</td></tr>
<tr><td>After</td><td>9. Submit the new sitemap and recheck the map</td><td>No unexpected 404s in the Pages report</td></tr>
<tr><td>After</td><td>10. Keep redirects and the old domain</td><td>At least one year, ideally longer</td></tr>
</tbody>
</table>

<h2>Can you transfer SEO to a new domain?</h2>
<p>Yes. You can transfer most of a site's SEO to a new domain with permanent redirects. Google's documentation says 301 and other permanent redirects do not cause a loss in PageRank, and recommends keeping them for at least a year so all signals can move to the new URLs.</p>
<p>What transfers is tied to pages, not to the domain as a whole, so a page without a redirect leaves its links and history behind. Reports do not transfer either: Search Console keeps the old domain's data in the old property, which is why you export a baseline first.</p>

<h2>Will changing your domain hurt SEO?</h2>
<p>A domain change done properly causes temporary ranking movement, not a permanent loss. Google documents site moves as a supported process: 301 redirects tell it the old URLs have moved, and it transfers signals to the new ones as it recrawls.</p>
<p>Lasting damage almost always comes from mistakes: old pages redirected to the homepage, pages dropped during the move, redirect chains, or the new site blocked from crawling at launch. The checklist above is designed to avoid each of those.</p>

<h2>What should you do before changing your domain?</h2>
<p>Preparation takes most of the effort. The aim is a complete redirect map and a baseline you can compare against.</p>
<ol>
<li><strong>List every URL on the old domain.</strong> Combine your XML sitemap, a full crawl, and the Pages report and top pages in Search Console. Include images and PDFs that receive traffic or links.</li>
<li><strong>Build a redirect map.</strong> A spreadsheet with two columns: old URL and new URL. Keep the same paths where possible, so <code>old.com/tours/k2/</code> becomes <code>new.com/tours/k2/</code>.</li>
<li><strong>Verify the new domain</strong> in Google Search Console and Bing Webmaster Tools before launch. Make sure the old domain's properties, including www and non-www variants, are verified too.</li>
<li><strong>Record a baseline:</strong> clicks, impressions, top queries and top landing pages for the last 3 months.</li>
<li><strong>Check the new domain's history.</strong> If you bought it second-hand, look for past spam or a manual action before you move.</li>
<li><strong>Choose a quiet period.</strong> Avoid your busiest season, since some movement is normal.</li>
</ol>

<h2>How do you set up 301 redirects for a domain change?</h2>
<p>Every old URL should return a <strong>301 (permanent) redirect</strong> in one hop to its exact new equivalent. Google treats a permanent server-side redirect as a strong signal that the target should become the canonical URL.</p>
<ul>
<li><strong>Page to page, not to the homepage.</strong> Redirecting everything to the new homepage is treated much like the old pages disappearing.</li>
<li><strong>One hop.</strong> <code>http://www.old.com/page</code> should go straight to <code>https://new.com/page/</code>, not through http, then https, then the trailing slash.</li>
<li><strong>Preserve paths and query strings</strong> where they matter, so deep links keep working.</li>
<li><strong>Pages you removed:</strong> redirect to the closest relevant page. If none exists, a 404 or 410 is more honest than a redirect to an unrelated page.</li>
</ul>
<h3>What does a 301 redirect map look like?</h3>
<p>A redirect map is a two-column list with a note on why each target was chosen. Most rows keep the same path; the exceptions are where mistakes happen.</p>
<table>
<thead><tr><th>Old URL</th><th>New URL</th><th>Why</th></tr></thead>
<tbody>
<tr><td><code>old.com/</code></td><td><code>new.com/</code></td><td>Homepage to homepage</td></tr>
<tr><td><code>old.com/tours/k2/</code></td><td><code>new.com/tours/k2/</code></td><td>Same path kept</td></tr>
<tr><td><code>old.com/k2-trek-2019/</code></td><td><code>new.com/tours/k2/</code></td><td>Old page merged into the current one</td></tr>
<tr><td><code>old.com/brochure.pdf</code></td><td><code>new.com/brochure.pdf</code></td><td>PDF with incoming links</td></tr>
<tr><td><code>old.com/closed-offer/</code></td><td>None (410)</td><td>No relevant replacement</td></tr>
</tbody>
</table>
<p>How you add redirects depends on your stack: server rules in Apache or Nginx, a redirect plugin in WordPress, redirect configuration in Next.js, or Redirect Rules at a CDN such as Cloudflare. On GitHub Pages, setting a custom domain makes GitHub redirect the old <code>github.io</code> address for you.</p>

<h2>What needs updating on the new domain?</h2>
<p>Every signal on the new site should point to the new URLs, so Google sees one consistent story. Mixed signals are the main cause of the "Google chose different canonical" status after a move.</p>
<table>
<thead><tr><th>Item</th><th>Update to</th><th>Common miss</th></tr></thead>
<tbody>
<tr><td>Canonical tags</td><td>New-domain URL of each page</td><td>Hard-coded old domain</td></tr>
<tr><td>Internal links</td><td>New URLs, final form</td><td>Links in old blog posts</td></tr>
<tr><td>XML sitemap</td><td>New URLs only</td><td>Old sitemap still submitted</td></tr>
<tr><td>robots.txt</td><td>New sitemap line</td><td>Staging "Disallow: /" left on</td></tr>
<tr><td>Structured data</td><td>New @id and url values</td><td>Logo URL on old domain</td></tr>
<tr><td>Open Graph and hreflang</td><td>New URLs</td><td>og:url left unchanged</td></tr>
</tbody>
</table>

<h2>How do you use Google's Change of Address tool?</h2>
<p>The <strong>Change of Address tool</strong> in Search Console tells Google your site has moved from one domain or subdomain to another. You run it from the old site's property after the 301 redirects are live.</p>
<ol>
<li>Confirm you are a verified owner of both the old and new properties in Search Console.</li>
<li>Confirm the old URLs return 301 redirects to the new ones, including the homepage.</li>
<li>Open the old property, go to Settings, then Change of Address, and select the new property.</li>
<li>Let the tool run its pre-move checks. It will warn you if, for example, the homepage does not redirect.</li>
<li>Submit. Both properties then show a "move in progress" notice for 180 days.</li>
</ol>
<p>Know its limits. It works only for domain-level properties, not paths such as <code>example.com/shop/</code>. It does not move subdomains below the one you specify, so <code>www</code> and non-www need separate submissions if both existed. It is not needed for an http to https switch, which Google handles from the redirects alone. Bing Webmaster Tools has its own site move feature, so repeat the step there.</p>

<h2>What should you do after the move?</h2>
<p>The first two weeks are about confirming Google sees what you intended, and fixing anything it does not.</p>
<ol>
<li><strong>Submit the new sitemap</strong> in the new property and request indexing for your most important pages with URL Inspection.</li>
<li><strong>Crawl the old URL list</strong> and confirm every one returns a single 301 to the right page.</li>
<li><strong>Update links you control:</strong> Google Business Profile, social profiles, directories, email signatures, ads and partner sites.</li>
<li><strong>Watch both properties.</strong> Clicks should shift from the old property to the new one over a few weeks.</li>
<li><strong>Keep the redirects</strong> for at least one year, and longer if the old URLs still receive traffic or links. Keep renewing the old domain so nobody else can take it.</li>
</ol>
<p>A post-move check is one of the most useful <a href="/blog/what-is-an-seo-audit/">SEO audits</a> you can run, because errors found in week one cost far less than errors found in month three.</p>

<h2>Which Search Console messages are normal after a domain change?</h2>
<p>Several statuses look alarming but are expected during a move. Others need action.</p>
<ul>
<li><strong>"Page with redirect"</strong> on old URLs: expected. It means Google saw the redirect.</li>
<li><strong>"Duplicate, Google chose different canonical than user":</strong> common for a few weeks while Google still prefers the old URLs it has known longer. If it persists, check for mixed signals. I wrote up <a href="/blog/fix-search-console-canonical-cloudflare-404/">how I fixed this and Cloudflare 404s</a>.</li>
<li><strong>Sitemap "Couldn't fetch":</strong> confirm the sitemap URL loads with status 200 and was submitted in the new property, not the old one.</li>
<li><strong>A sudden rise in 404s:</strong> pages missing from the redirect map. Fix these first.</li>
</ul>

<h2>How long does it take to recover rankings after a domain change?</h2>
<p>Google says a small to medium site typically takes a few weeks for most pages to move, and larger sites take longer. The speed depends on how many URLs you have and how often Google crawls them.</p>
<p>A short dip in clicks during that window is normal. If traffic has not recovered after two to three months, look for the usual causes: redirects to the wrong page, chains, important pages missing from the map, the new site blocked by robots.txt or noindex, or content that changed significantly at the same time.</p>

<h2>What I learned moving this site to a custom domain</h2>
<p>I moved this portfolio from <code>shamsullah01.github.io</code> to its own domain, with Cloudflare in front of GitHub Pages. GitHub handled the github.io redirect automatically, which made the move itself simple. The lessons came afterwards.</p>
<p>First, Search Console reported "Google chose different canonical" for pages Google had known on the old address, even though every canonical tag pointed to the new domain. Google simply trusted the URLs it had known longer; consistent redirects, canonicals and sitemap entries are what move that choice over as it recrawls. Second, redirects generated by the origin, such as the one that adds a trailing slash, can point to <code>http://</code> when Cloudflare connects to the origin over plain HTTP, which adds an extra hop. The fix is to use Cloudflare's Full or Full (strict) SSL mode with Always Use HTTPS, and to make every internal link use the final URL with its trailing slash so the redirect never fires.</p>
<p>The same principles apply to bigger moves, such as my rebuild of <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a> from WordPress as a custom Next.js site. There the rule is even stricter: every URL on the old site needs a mapped destination on the new one before launch, because a platform change alters URL patterns far more than a domain change does. If you are weighing that kind of rebuild, see <a href="/blog/wordpress-vs-custom-website-tour-operators/">WordPress vs a custom website</a> and <a href="/blog/nextjs-vs-react-business-website/">Next.js vs React for business websites</a>. If the move is part of a rebuild, I handle both as <a href="/custom-web-application-development/">custom web development</a>.</p>
""",
    'sources': [
        ('Google Search Central: Site moves with URL changes', 'https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes'),
        ('Search Console Help: Change of Address tool', 'https://support.google.com/webmasters/answer/9370220'),
        ('Google Search Central: Redirects and Google Search', 'https://developers.google.com/search/docs/crawling-indexing/301-redirects'),
        ('Google Search Central: How to specify a canonical URL', 'https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls'),
        ('GitHub Docs: About custom domains and GitHub Pages', 'https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages'),
        ('Cloudflare Docs: Encryption (SSL/TLS) modes', 'https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/'),
    ],
    'faq': [
        ('Can you transfer SEO from one domain to another?', 'Yes, page by page. A 301 redirect from each old URL to its equivalent passes its signals to the new one, and Google says permanent redirects do not cause a loss in PageRank. Pages without a redirect lose what they had earned.'),
        ('How long does a domain migration take to recover?', 'A small or medium site usually settles within a few weeks, and larger sites take longer. If traffic is still down after two to three months, check for missing redirects, chains, noindex tags or changed content.'),
        ('How do I migrate a website without losing SEO?', 'Keep the content and URL paths the same where you can, redirect every old URL with a single 301, update canonicals, links and sitemap, then watch Search Console for 404s. The same steps apply to a new domain or a new platform.'),
        ('How long should I keep 301 redirects after a domain change?', 'Google recommends keeping them for as long as possible, generally at least one year. Keep them longer if the old URLs still get traffic or backlinks.'),
        ('Do I lose backlinks when I change domain?', 'No, as long as every old URL 301-redirects to its new equivalent. Google passes the signals through the redirect, though it is still worth asking the most important linking sites to update their links.'),
        ('Should I redirect all old pages to the new homepage?', 'No. Redirect each old page to its closest new equivalent. Mass redirects to the homepage are treated much like missing pages, and the rankings of those pages are lost.'),
        ('Can I change my domain and redesign the site at the same time?', 'You can, but it makes any traffic drop hard to diagnose. If possible, move the domain first with the same pages, let it settle, then redesign.'),
        ('Do I need the Change of Address tool for an http to https move?', 'No. Google handles protocol changes from the 301 redirects alone. The tool is for moving to a different domain or subdomain.'),
        ('What happens if I let my old domain expire?', 'The redirects stop working, old links break, and someone else can register the domain. Keep renewing it for as long as it receives traffic or links.'),
        ('Can you handle my website migration?', 'Yes, including redirect maps, WordPress to custom-code moves and post-move Search Console fixes. See my <a href="/seo-aeo-services/">SEO and AEO services</a>.'),
    ],
}
