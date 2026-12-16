POST = {
    'slug': 'fix-search-console-canonical-cloudflare-404',
    'title': 'Fix “Google Chose Different Canonical” in Search Console',
    'desc': 'Resolve a Google canonical conflict in 6 steps: find the URL Google chose, align redirects, canonicals and sitemap, and clear Cloudflare email 404s.',
    'h1': 'How to Fix “Google Chose Different Canonical” and Cloudflare /cdn-cgi/ 404s in Search Console',
    'date': '2026-12-09',
    'updated': '2026-12-16',
    'tags': ['Search Console', 'Canonical URLs', 'Cloudflare'],
    'service': 'seo-aeo-services',
    'answer': "“Duplicate, Google chose different canonical than user” means Google treats your page as a duplicate and indexed another URL instead of the one your canonical tag names. Fix it by 301-redirecting every duplicate version to your preferred URL and making canonicals, sitemaps and internal links all agree. 404s on /cdn-cgi/l/email-protection come from Cloudflare Email Address Obfuscation; turn it off or wrap emails in email_off comments.",
    'takeaways': [
        "A canonical tag is a hint, not a rule: Google weighs redirects, canonicals, sitemaps and internal links together before choosing which URL to index.",
        "URL Inspection shows both the user-declared and the Google-selected canonical, which tells you exactly which URL Google prefers.",
        "The fix is consistency: one-hop 301 redirects to the preferred URL, plus canonicals, sitemap and internal links that all name the same URL.",
        "404s on /cdn-cgi/l/email-protection come from Cloudflare Email Address Obfuscation and disappear once it is turned off or bypassed with email_off comments.",
        "Behind Cloudflare, use Full or Full (strict) SSL mode with Always Use HTTPS so origin redirects do not point to http://.",
    ],
    "body": """
<h2>What does "Duplicate, Google chose different canonical than user" mean?</h2>
<p>It means your page declares one URL as the original with <code>&lt;link rel="canonical"&gt;</code>, but Google decided a different URL is the better representative and indexed that one instead. Your declared URL is excluded from the index.</p>
<p>Google's documentation is explicit that a canonical tag is <strong>a hint, not a rule</strong>. Google weighs several signals: redirects and canonical tags are strong signals, sitemap inclusion is a weaker one, and internal links, HTTPS and how long it has known each URL also count. When those signals disagree, Google picks for itself.</p>
<p>It is easy to confuse with two related statuses in the Page indexing report:</p>
<table>
<thead><tr><th>Status</th><th>What it means</th><th>Action</th></tr></thead>
<tbody>
<tr><td>Alternate page with proper canonical tag</td><td>Google agreed with your canonical</td><td>None</td></tr>
<tr><td>Duplicate without user-selected canonical</td><td>No canonical set; Google chose</td><td>Add a canonical</td></tr>
<tr><td>Duplicate, Google chose different canonical than user</td><td>Google overrode your canonical</td><td>Fix signals</td></tr>
</tbody>
</table>

<h2>What causes Google to choose a different canonical?</h2>
<p>The cause is almost always conflicting signals, or pages that genuinely look the same. These are the cases I see most often.</p>
<ul>
<li><strong>A recent domain or HTTPS move.</strong> Google has known the old URLs longer and keeps trusting them until it has recrawled the redirects. This is the most common cause, and the subject of my guide to <a href="/blog/change-domain-without-losing-seo/">changing domain without losing SEO</a>.</li>
<li><strong>Several versions still load.</strong> http and https, www and non-www, with and without a trailing slash, or the old domain still serving pages with status 200 instead of redirecting.</li>
<li><strong>Mixed signals.</strong> The canonical says one URL while the sitemap, internal links, hreflang or structured data use another.</li>
<li><strong>Near-duplicate content.</strong> Location or service pages built from one template with only the city name changed.</li>
<li><strong>Parameter URLs.</strong> Tracking or filter parameters that create many URLs for the same content.</li>
</ul>

<h2>How do you fix "Google chose different canonical"?</h2>
<p>To resolve a Google canonical conflict, make every signal point to the same URL, then ask Google to recrawl. Work through these steps in order.</p>
<ol>
<li><strong>Inspect an affected URL.</strong> In Search Console, run URL Inspection and compare "User-declared canonical" with "Google-selected canonical". The Google-selected one is the URL you need to redirect or differentiate.</li>
<li><strong>Redirect every alternative version.</strong> Old domain, http, www and slash variants should each return a single 301 to the exact canonical URL. Test with <code>curl -I</code> and confirm there is one hop, not two or three.</li>
<li><strong>Align every reference.</strong> The canonical tag, XML sitemap, internal links, Open Graph <code>og:url</code> and structured data <code>url</code> values should all use the identical URL, including protocol and trailing slash.</li>
<li><strong>Differentiate genuine near-duplicates.</strong> Give each page a unique title, description, H1 and substantial content of its own, or merge pages that do not deserve to exist separately.</li>
<li><strong>Request indexing</strong> for the most important affected pages and resubmit the sitemap.</li>
<li><strong>Validate the fix</strong> in the Page indexing report. Validation can take days to weeks, depending on how often Google crawls the site.</li>
</ol>
<p>Two things not to do: do not block the duplicate in robots.txt, because Google then cannot see its canonical or redirect, and do not use noindex as a canonicalization tool. Google's canonicalization guidance warns against both.</p>

<h2>When can you ignore a different canonical?</h2>
<p>If Google picked a URL that is genuinely the same content and is the one you would want people to land on, the status is harmless. The page is still represented in search through Google's choice.</p>
<p>It is worth fixing when Google chose an old domain, an http version, a URL with tracking parameters, or a different page entirely. In those cases the URL shown in results is not the one you want, or a page you care about is missing from the index altogether.</p>

<h2>Why does Search Console show 404s on /cdn-cgi/l/email-protection?</h2>
<p>These 404s come from Cloudflare's <strong>Email Address Obfuscation</strong> feature, which Cloudflare enables by default when you add a site. It rewrites every email address and <code>mailto:</code> link in your HTML into a link like <code>/cdn-cgi/l/email-protection#...</code>, then decodes it with JavaScript in the visitor's browser to hide it from spam harvesters.</p>
<p>Googlebot discovers that rewritten link, requests it, and gets an error page, which then appears in the "Not found (404)" report. The 404s do not damage your other pages' rankings, but they clutter the report and make real problems harder to spot. The feature also hides your email address from AI tools and crawlers that read HTML without running JavaScript, which works against you if you want your contact details quoted.</p>

<h2>How do you fix the Cloudflare email-protection 404?</h2>
<p>Turn off Email Address Obfuscation, or stop it from touching the parts of the page that contain your email. Pick one of these options.</p>
<ol>
<li><strong>Turn it off for the whole site.</strong> In the current Cloudflare dashboard it sits under Security, then Settings (older dashboards list it under Scrape Shield). Switch Email Address Obfuscation to Off.</li>
<li><strong>Exclude specific emails.</strong> Wrap them in comments so Cloudflare skips them: <code>&lt;!--email_off--&gt;hello@example.com&lt;!--/email_off--&gt;</code>.</li>
<li><strong>Turn it off for certain URLs only</strong> with a Cloudflare Configuration Rule, if you want protection elsewhere.</li>
</ol>
<p>Then purge the Cloudflare cache so pages are served without the rewritten links, and click "Validate fix" on the 404 report. The old <code>/cdn-cgi/</code> URLs drop out as Google recrawls and keeps getting the same result, typically over a few weeks.</p>

<h2>Why do redirects go to http:// behind Cloudflare?</h2>
<p>If a redirect on your HTTPS site points to an <code>http://</code> URL, Cloudflare is most likely connecting to your origin over plain HTTP. That happens with the <strong>Flexible</strong> SSL mode, where the visitor uses HTTPS to Cloudflare but Cloudflare talks to the origin over HTTP.</p>
<p>The origin then builds redirects, such as adding a missing trailing slash, using the scheme it sees: http. The visitor goes https, then http, then back to https: a redirect chain on every affected URL, and another inconsistent signal for canonicalization.</p>
<ul>
<li>Set the SSL/TLS encryption mode to <strong>Full (strict)</strong> if your origin has a valid certificate, as GitHub Pages provides for a configured custom domain. Use Full only if strict is not possible.</li>
<li>Turn on <strong>Always Use HTTPS</strong> so any http request is upgraded at Cloudflare's edge.</li>
<li>Link internally to the final URL form, with the trailing slash, so most visitors and crawlers never trigger the origin redirect at all.</li>
</ul>

<h2>What I found on this site after moving it behind Cloudflare</h2>
<p>I ran into all three issues on this portfolio after moving it from <code>shamsullah01.github.io</code> to a custom domain with Cloudflare in front of GitHub Pages.</p>
<p>The canonical status appeared on pages Google had known at the github.io address. Every canonical tag already named the new domain, so the fix was not in the tags. It was in the other signals: the github.io redirects, the sitemap and the internal links all had to name exactly the same URLs. The email-protection 404s appeared because my contact email was in the page HTML and Cloudflare's obfuscation was on by default. Checking redirects with <code>curl -I</code> showed the third issue: a request for a URL without its trailing slash came back as a 301 to the <code>http://</code> version, adding a hop before the final HTTPS page. The automatic redirect from the old github.io address also lands on <code>http://</code> first, so even a correct move can produce a two-hop chain unless Always Use HTTPS is on at the edge.</p>
<p>None of these show up in a typical automated SEO score. You find them by reading Search Console and the raw HTTP responses together, which is how I approach every <a href="/blog/what-is-an-seo-audit/">SEO audit</a>. The same site also publishes <a href="/blog/what-is-llms-txt/">llms.txt</a> and allows AI crawlers, so clean URLs and readable contact details matter for <a href="/blog/how-to-show-up-in-google-ai-overviews/">AI Overviews and other answer engines</a> as well as classic search.</p>
""",
    'sources': [
        ('Google Search Central: What is URL canonicalization', 'https://developers.google.com/search/docs/crawling-indexing/canonicalization'),
        ('Google Search Central: How to specify a canonical URL', 'https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls'),
        ('Search Console Help: URL Inspection tool', 'https://support.google.com/webmasters/answer/9012289'),
        ('Search Console Help: Page indexing report', 'https://support.google.com/webmasters/answer/7440203'),
        ('Cloudflare Docs: Email Address Obfuscation', 'https://developers.cloudflare.com/waf/tools/scrape-shield/email-address-obfuscation/'),
        ('Cloudflare Docs: Encryption (SSL/TLS) modes', 'https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/'),
    ],
    'faq': [
        ("Is 'Google chose different canonical than user' an error?", 'It is an indexing status, not an error. It matters when the URL Google chose is the wrong one, such as an old domain or an http version, or when a page you care about is missing from the index.'),
        ('How long does it take Google to accept my canonical?', 'After you fix redirects and signals, it usually takes from a few days to a few weeks, depending on how often Google crawls the affected pages. Requesting indexing for key URLs can speed up the first recrawl.'),
        ('Can I force Google to use my canonical URL?', 'No. A canonical tag is a hint. A one-hop 301 redirect from the duplicate is the strongest signal you control, combined with consistent sitemaps and internal links.'),
        ('Does Cloudflare email obfuscation hurt SEO?', 'It does not directly lower rankings, but it creates 404 URLs that clutter Search Console and hides your email from crawlers that do not run JavaScript. Most business sites are better off turning it off.'),
        ('What does the email_off comment do in Cloudflare?', 'Cloudflare does not obfuscate email addresses that sit between &lt;!--email_off--&gt; and &lt;!--/email_off--&gt; comments in the HTML, so those addresses stay as plain text and links.'),
        ('Should I block /cdn-cgi/ in robots.txt?', 'It is not necessary once obfuscation is off, because the links disappear from your pages. Blocking also does not remove URLs already reported; they drop out as Google recrawls.'),
        ('Can you fix my Search Console errors?', 'Yes. I diagnose canonical, redirect, Cloudflare and indexing issues and fix them in the code and configuration. See my <a href="/seo-aeo-services/">SEO and AEO services</a>.'),
    ],
}
