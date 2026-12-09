"""Blog posts for shamsullahbaig.valour.ai/blog/.

Each post is written answer-first for AEO: a short direct answer at the top, question-style H2s,
lists AI tools can quote, and a FAQ (also emitted as FAQPage schema).
Fields:
  slug, title (<=65 chars), desc (<=160 chars), h1, date (first published, ISO), tags,
  service (slug of the related service page), answer (the short answer, plain text),
  body (HTML: h2/h3/p/ul/ol only), faq [(question, answer HTML)]
To add a post: append a dict here, run `python _build/build_pages.py`, commit, push.
"""

POSTS = [
    {
        "slug": "what-is-aeo-answer-engine-optimization",
        "title": "What Is AEO? Get Your Business Recommended by ChatGPT",
        "desc": "AEO (answer engine optimization) explained: how ChatGPT, Perplexity and Google AI Overviews pick sources, and 8 steps to get your business cited.",
        "h1": "What Is AEO, and How Do You Get Your Business Recommended by ChatGPT?",
        "date": "2026-12-09",
        "tags": ["AEO", "SEO", "AI search"],
        "service": "seo-aeo-services",
        "answer": (
            "AEO (answer engine optimization) is the work of making your website easy for AI assistants such as "
            "ChatGPT, Perplexity, Claude, Gemini and Google AI Overviews to find, understand and quote. In practice it "
            "means letting AI crawlers in, stating clearly who you are, what you do and where, answering real customer "
            "questions in short self-contained paragraphs, adding structured data and an llms.txt file, and being "
            "mentioned consistently on other trusted sites."
        ),
        "body": """
<h2>Why does AEO matter now?</h2>
<p>A growing share of people no longer type a query and scan ten blue links. They ask an assistant: "Who is a good web developer in Islamabad?" or "Which tour operator should I use for K2 Base Camp?" The assistant reads a handful of pages and writes one answer, often naming two or three businesses. If your site is not one of the pages it can read and trust, you are not in that answer.</p>
<p>AEO is sometimes also called GEO (generative engine optimization) or LLM SEO. The names differ; the goal is the same: be the source the AI quotes.</p>

<h2>How is AEO different from SEO?</h2>
<p>SEO aims to rank a page in Google's list of results. AEO aims to have your business named or cited inside an AI-written answer. They overlap heavily, because most AI assistants find pages through a search index first. A slow, badly structured site rarely does well in either. The main differences:</p>
<ul>
<li><strong>Unit of success:</strong> SEO wins a ranking position; AEO wins a mention or a citation link.</li>
<li><strong>Content shape:</strong> AI tools lift short, self-contained passages. A clear two-sentence answer under a question heading is far easier to quote than a long story.</li>
<li><strong>Entity clarity:</strong> AI needs to be sure who you are. Consistent names, locations and profiles across the web matter more than keyword density.</li>
</ul>

<h2>How do AI assistants choose which sites to cite?</h2>
<p>No assistant publishes its exact method, but the pattern is consistent. The assistant runs one or more searches, fetches the top pages it is allowed to crawl, and builds an answer from the passages that most directly answer the question. Pages that are fast, crawlable, clearly structured and consistent with what other sites say about the business are the ones that get used.</p>

<h2>8 steps to get your business cited by ChatGPT and other AI tools</h2>
<ol>
<li><strong>Allow AI crawlers.</strong> Check your robots.txt (and your CDN or firewall, such as Cloudflare's bot settings) does not block OAI-SearchBot, GPTBot, ClaudeBot, PerplexityBot or Google-Extended unless you mean to.</li>
<li><strong>Make sure you are indexed by Google and Bing.</strong> Several AI assistants lean on these indexes. Set up Google Search Console and Bing Webmaster Tools, submit a sitemap, and consider IndexNow for faster Bing pickup.</li>
<li><strong>State the basics plainly.</strong> Your name, what you do, where you are and who you serve should be in plain text on the homepage and about page, not only in images or sliders.</li>
<li><strong>Answer real questions, answer first.</strong> Put the customer's question as a heading and answer it in the first one or two sentences beneath it. Then add detail.</li>
<li><strong>Add an FAQ to key pages.</strong> FAQs map directly to how people prompt assistants.</li>
<li><strong>Add structured data.</strong> Use JSON-LD schema such as Organization or Person, Service, Product, FAQPage and BreadcrumbList so machines can read the facts without guessing.</li>
<li><strong>Publish an llms.txt file.</strong> A short Markdown summary of who you are and your key pages, at <code>/llms.txt</code>. It is cheap to add, though not an official standard. See <a href="/blog/what-is-llms-txt/">what llms.txt is and whether you need one</a>.</li>
<li><strong>Be consistent off-site.</strong> Use the same business name, description and website link on LinkedIn, Google Business Profile, directories and partner sites. AI tools cross-check.</li>
</ol>

<h2>What does not work?</h2>
<ul>
<li>Hiding keyword lists or text that only bots see.</li>
<li>Publishing thin AI-generated pages in bulk. Assistants prefer pages with specific, verifiable facts.</li>
<li>Expecting a guarantee. Nobody controls what an AI assistant says. You can only make your site the clearest, most trustworthy source available.</li>
</ul>

<h2>How I apply this</h2>
<p>This portfolio is built this way: every service page opens with a direct answer, has an FAQ with matching FAQPage schema, links to an llms.txt summary, and allows AI crawlers. When I rebuilt <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a> from WordPress to custom Next.js, it shipped with the same SEO-ready structure and an llms.txt guide for AI assistants.</p>
""",
        "faq": [
            ("What does AEO stand for?", "AEO stands for answer engine optimization: optimizing a website so AI answer engines such as ChatGPT, Perplexity, Claude, Gemini and Google AI Overviews can find, understand and cite it."),
            ("Is AEO the same as GEO?", "Mostly, yes. GEO (generative engine optimization) and LLM SEO are other names for the same goal: getting a business mentioned or cited in AI-generated answers."),
            ("Does SEO still matter if people use ChatGPT?", "Yes. Most AI assistants find pages through a search index first, so a site that is well indexed and well structured for SEO is also in a better position for AEO."),
            ("How long does AEO take to work?", "Technical fixes such as unblocking crawlers can matter as soon as pages are re-crawled. Being cited for competitive questions usually takes months and depends on your content and how often other sites mention you."),
            ("Can you do AEO for my website?", 'Yes. See my <a href="/seo-aeo-services/">SEO and AEO service</a>, or send me your website link and I will list the main issues I find.'),
        ],
    },
    {
        "slug": "what-is-llms-txt",
        "title": "What Is llms.txt and Does Your Website Need One?",
        "desc": "llms.txt is a Markdown file that summarizes your site for AI assistants. What it is, what it is not, an example, and whether it is worth adding.",
        "h1": "What Is llms.txt, and Does Your Website Need One?",
        "date": "2026-12-09",
        "tags": ["AEO", "llms.txt", "AI search"],
        "service": "seo-aeo-services",
        "answer": (
            "llms.txt is a plain Markdown file placed at the root of a website (yoursite.com/llms.txt) that gives AI "
            "tools a short, clean summary of who you are and links to your most important pages. It was proposed in "
            "2024 as a convention, not an official standard, and Google has said it does not need it for search. It is "
            "still worth adding for most business sites because it takes minutes, costs nothing and gives AI agents "
            "a reliable summary to read."
        ),
        "body": """
<h2>What problem does llms.txt solve?</h2>
<p>Web pages are built for people: navigation, scripts, cookie banners, sliders. An AI agent trying to understand a business has to dig through all of that. llms.txt gives it a shortcut: one small text file with the facts and a curated list of links, in Markdown, which language models read easily.</p>

<h2>What goes in an llms.txt file?</h2>
<p>The proposed format is simple:</p>
<ol>
<li>An H1 with the name of the business or person.</li>
<li>A short blockquote summary: who you are, what you do, where.</li>
<li>Optional plain paragraphs or bullet lists with key facts.</li>
<li>H2 sections with lists of links to your important pages, each with a one-line description.</li>
<li>Optionally, an "Optional" section for less important links.</li>
</ol>
<p>Some sites also publish <code>llms-full.txt</code>, a longer version with the full text of key pages.</p>

<h2>Example llms.txt</h2>
<p>A trimmed version of the file on this site looks like this:</p>
<pre><code># Shams Ullah Baig: Full-Stack Developer &amp; AI Engineer

&gt; Shams Ullah Baig is a Full-Stack Developer and AI Engineer in
&gt; Islamabad, Pakistan. He builds AI agents and chatbots, and
&gt; full-stack web apps with React, Node.js and NestJS.

## Services
- [SEO &amp; AEO](https://shamsullahbaig.valour.ai/seo-aeo-services/): rank on Google and in AI answers
- [AI Agents &amp; Chatbots](https://shamsullahbaig.valour.ai/ai-agent-development/)

## Optional
- [Full site content](https://shamsullahbaig.valour.ai/llms-full.txt)</code></pre>
<p>You can see the real one at <a href="/llms.txt">/llms.txt</a>.</p>

<h2>Is llms.txt the same as robots.txt?</h2>
<p>No. robots.txt tells crawlers what they may and may not fetch. llms.txt tells AI tools what is worth reading and gives them a summary. If robots.txt or your firewall blocks AI crawlers, llms.txt will not help, so check both.</p>

<h2>Does Google use llms.txt?</h2>
<p>Google has said publicly that it does not need llms.txt for Search or AI Overviews; normal SEO best practice applies. So do not expect a ranking boost on Google from it. Its value is with AI agents and tools that fetch your site directly and look for a clean summary.</p>

<h2>Should you add one?</h2>
<ul>
<li><strong>Yes, if</strong> you are a business, freelancer or product that wants AI assistants to describe you accurately. It takes minutes.</li>
<li><strong>Keep it honest and current.</strong> List only facts that are also on your visible pages. Update it when services or projects change.</li>
<li><strong>Do not treat it as a shortcut.</strong> It supports good pages; it does not replace them.</li>
</ul>
<p>Add a link to it from your page head with <code>&lt;link rel="alternate" type="text/plain" href="/llms.txt"&gt;</code> so tools can discover it.</p>
""",
        "faq": [
            ("Who created llms.txt?", "llms.txt was proposed in September 2024 by Jeremy Howard of Answer.AI as a simple convention for giving language models a summary of a website."),
            ("Where do I put llms.txt?", "At the root of your domain, so it loads at https://yourdomain.com/llms.txt, served as plain text."),
            ("Does llms.txt improve Google rankings?", "No. Google has said it does not need llms.txt. Its value is for AI agents and tools that read your site directly."),
            ("Can I add llms.txt to a WordPress site?", "Yes. You can upload the file to the site root or use a plugin that generates one. On custom sites it is just a static file."),
            ("Can you set up llms.txt for my site?", 'Yes, as part of my <a href="/seo-aeo-services/">SEO and AEO service</a>, along with schema and AI-crawler checks.'),
        ],
    },
    {
        "slug": "wordpress-vs-custom-website-tour-operators",
        "title": "WordPress vs Custom Website for Tour Operators in Pakistan",
        "desc": "Should a tour company stay on WordPress or move to a custom-coded website? Speed, cost, SEO, bookings and AI compared, from the Exploria.pk rebuild.",
        "h1": "WordPress vs a Custom Website for Tour Operators: Which Is Better?",
        "date": "2026-12-09",
        "tags": ["Tourism", "WordPress", "Next.js"],
        "service": "tourism-website-development",
        "answer": (
            "WordPress is fine for a small tour company that needs a few pages quickly and cheaply. Once you have a "
            "large trip catalogue, group departures, many destination guides, and you want speed, strong SEO and AI "
            "features, a custom-coded website (for example in Next.js) usually works better: it is faster, needs no "
            "plugin updates, and is built around how travellers search and enquire. The move can be done without "
            "losing Google rankings if URLs and redirects are planned."
        ),
        "body": """
<h2>When is WordPress enough for a tour operator?</h2>
<ul>
<li>You have a handful of tours and a contact form.</li>
<li>You need to launch in days on a small budget.</li>
<li>Someone on your team is comfortable updating themes and plugins.</li>
</ul>

<h2>Where do tour companies outgrow WordPress?</h2>
<ul>
<li><strong>Speed.</strong> Travel sites are image-heavy. A typical WordPress setup with a page builder, booking plugin, slider, gallery and SEO plugin loads a lot of code on every page. Slow pages lose mobile visitors and hurt Core Web Vitals.</li>
<li><strong>Plugin upkeep and security.</strong> Each plugin needs updates; outdated ones are a common way sites get hacked. Premium plugins also add yearly costs.</li>
<li><strong>Complex trip data.</strong> Treks, tours, day trips, seasons, group departure dates, prices and booking status are structured data. Forcing them into generic posts and page-builder blocks gets messy as the catalogue grows.</li>
<li><strong>SEO and AI readiness.</strong> Clean headings, schema for each trip, fast pages and llms.txt are easier to control when you own the code.</li>
</ul>

<h2>What does a custom tour website look like?</h2>
<p>When I rebuilt <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>, a Pakistan tour operator, we replaced WordPress with a custom Next.js site that includes:</p>
<ul>
<li>A catalogue of about 100 journeys across treks, mountain valleys, culture, pilgrimage and day tours.</li>
<li>A trip finder that filters by style, season and length.</li>
<li>A group departures calendar with dates, prices and booking status.</li>
<li>Seasonal destination guides, such as when to visit Hunza.</li>
<li>WhatsApp enquiry paths on every page, and an llms.txt guide for AI assistants.</li>
<li>AI agents being added to answer traveller questions around the clock.</li>
</ul>

<h2>WordPress vs custom: quick comparison</h2>
<ul>
<li><strong>Launch cost:</strong> WordPress is cheaper up front; custom costs more to build.</li>
<li><strong>Running cost:</strong> WordPress has hosting plus premium plugins and maintenance; a custom static or Next.js site often runs on low-cost hosting with little maintenance.</li>
<li><strong>Speed:</strong> custom usually wins clearly.</li>
<li><strong>Editing:</strong> WordPress has a familiar editor; a custom site can have an admin panel or headless CMS so your team still edits trips and prices.</li>
<li><strong>AI features:</strong> both can have a chatbot added; a custom site makes deeper integration (trip data, enquiries, WhatsApp) easier.</li>
</ul>

<h2>Will I lose my Google rankings if I leave WordPress?</h2>
<p>Not if the migration is planned. Keep your best-performing URLs where possible, add 301 redirects for any that change, carry over titles, descriptions and content, submit the new sitemap, and watch Google Search Console for errors in the weeks after launch.</p>

<h2>Can I just add AI to my existing WordPress site?</h2>
<p>Yes. An AI agent or chatbot trained on your trips, prices, seasons and visa information can be added to an existing site. See <a href="/blog/add-ai-chatbot-trained-on-your-documents/">how to add an AI chatbot trained on your own documents</a>.</p>
""",
        "faq": [
            ("Is WordPress bad for a travel website?", "No. It is fine for small sites. Tour operators with large catalogues, many departures and a focus on speed and SEO often get better results from a custom-coded site."),
            ("How long does a WordPress to custom migration take?", "A typical tour operator site takes about three to six weeks, depending on how many trips and guides need moving. Adding an AI agent usually takes one to two weeks more."),
            ("Can my team still update tours on a custom site?", "Yes. A custom site can include an admin panel or a headless CMS so your team edits trips, dates, prices and guides without code."),
            ("Who built Exploria.pk's website?", 'Shams Ullah Baig rebuilt Exploria.pk from WordPress as a custom Next.js website and is adding AI agents to it. See the <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk case study</a>.'),
            ("Can you rebuild my tour company website?", 'Yes. See <a href="/tourism-website-development/">tourism websites and AI agents for tour operators</a>.'),
        ],
    },
    {
        "slug": "add-ai-chatbot-trained-on-your-documents",
        "title": "How to Add an AI Chatbot Trained on Your Own Documents",
        "desc": "How a business chatbot trained on your own PDFs, FAQs and price lists works (RAG), what it costs to run, how to stop wrong answers, and how to launch one.",
        "h1": "How to Add an AI Chatbot Trained on Your Own Documents",
        "date": "2026-12-09",
        "tags": ["AI chatbots", "RAG", "AI agents"],
        "service": "ai-chatbot-development",
        "answer": (
            "To add an AI chatbot that answers from your own documents, you collect your content (FAQs, price lists, "
            "policies, PDFs), split it into chunks and store it in a searchable index, then connect a language model "
            "such as OpenAI's GPT or Anthropic's Claude so that every answer is based only on the most relevant chunks. "
            "This method is called RAG (retrieval-augmented generation). You then add a chat widget to your site, "
            "a hand-off to a human, and test it on real customer questions before launch."
        ),
        "body": """
<h2>What does "trained on your documents" actually mean?</h2>
<p>In most business chatbots the model is not retrained. Instead, the bot looks up the relevant parts of your documents for each question and passes them to the model with an instruction like "answer only from this information". That is RAG. It is cheaper than training a model, updates instantly when your documents change, and makes wrong answers much less likely.</p>

<h2>How does a RAG chatbot work, step by step?</h2>
<ol>
<li><strong>Collect content:</strong> FAQs, service and price lists, opening hours, policies, product sheets, past email answers.</li>
<li><strong>Chunk and embed:</strong> split the content into short passages and turn each into an embedding (a numeric fingerprint of its meaning).</li>
<li><strong>Store:</strong> save the embeddings in a vector database such as Pinecone, FAISS or Chroma.</li>
<li><strong>Retrieve:</strong> when a customer asks something, find the passages closest in meaning to the question.</li>
<li><strong>Generate:</strong> send the question and those passages to the model (GPT, Claude or similar) with strict instructions to answer only from them.</li>
<li><strong>Act:</strong> optionally let the bot capture a lead, book an appointment or hand over to a person. At that point it becomes an AI agent rather than a simple chatbot.</li>
</ol>

<h2>How do you stop the chatbot giving wrong answers?</h2>
<ul>
<li>Instruct it to answer only from the retrieved content and to say "I don't know" otherwise.</li>
<li>Keep the source documents clean, current and non-contradictory.</li>
<li>Add a human hand-off: collect the customer's name and WhatsApp or email when the bot cannot help.</li>
<li>Test with real questions from your inbox before launch, then review conversations weekly at first.</li>
<li>Block topics it must never answer, such as legal or medical advice, or exact availability it cannot check.</li>
</ul>

<h2>What does it cost to run?</h2>
<p>Running costs are mainly the AI provider's usage fees, charged per amount of text processed, plus hosting for the vector database and the chat service. For a small business answering a moderate number of chats, usage fees are typically modest; they grow with traffic and with longer documents per answer. Build cost depends on integrations: a bot that only answers is the simplest; booking, CRM and WhatsApp integrations add work.</p>

<h2>Chatbot or AI agent: which do you need?</h2>
<ul>
<li><strong>Chatbot:</strong> answers questions from your content.</li>
<li><strong>AI agent:</strong> also takes actions, such as booking into a calendar, qualifying leads and updating a CRM. <a href="/projects/agentra-ai-agents/">Agentra by Valour AI</a>, which I worked on, builds agents that answer customers and book appointments 24/7.</li>
</ul>

<h2>Can I add this to my existing website?</h2>
<p>Yes. A chat widget can be added to WordPress, Shopify or any custom site with a small script. The AI logic runs on a separate server, so you do not need to rebuild your site.</p>
""",
        "faq": [
            ("What is RAG in a chatbot?", "RAG (retrieval-augmented generation) means the chatbot first retrieves the most relevant passages from your own documents, then asks the language model to answer using only those passages."),
            ("Do I need to train my own AI model?", "No. Most business chatbots use an existing model such as GPT or Claude with RAG over your documents. No custom model training is needed."),
            ("Which is better for a chatbot, OpenAI or Claude?", "Both work well. The choice depends on cost, the languages you need, the length of your documents and your data requirements. A well-built chatbot can switch providers."),
            ("Is my business data safe with an AI chatbot?", "Use the providers' business APIs, which have stricter data terms than consumer apps, and keep your documents in your own cloud account where possible."),
            ("Can you build a chatbot for my business?", 'Yes. See <a href="/ai-chatbot-development/">AI chatbot development</a> and <a href="/ai-agent-development/">AI agent development</a>.'),
        ],
    },
    {
        "slug": "hire-full-stack-developer-pakistan-checklist",
        "title": "How to Hire a Full-Stack Developer in Pakistan: Checklist",
        "desc": "A practical checklist for hiring a full-stack developer in Pakistan: what to check, questions to ask, red flags, ownership of code, and remote work tips.",
        "h1": "How to Hire a Full-Stack Developer in Pakistan: A Practical Checklist",
        "date": "2026-12-09",
        "tags": ["Hiring", "Full-stack", "Pakistan"],
        "service": "hire-full-stack-developer",
        "answer": (
            "To hire a good full-stack developer in Pakistan, check live projects they actually built and ask what "
            "their exact role was, confirm the stack matches yours (for example React, Node.js or NestJS, and a SQL or "
            "MongoDB database), agree scope, price and milestones in writing, make sure you own the code repository "
            "and hosting accounts from day one, and start with a small paid milestone before committing to a large "
            "project."
        ),
        "body": """
<h2>Why hire a full-stack developer in Pakistan?</h2>
<p>Pakistan has a large pool of software developers with strong English, experience with international clients, and time zones that overlap with the Gulf, Europe and part of the US working day. For startups and small businesses, one full-stack developer can build the database, API, front end and deployment, which keeps communication simple.</p>

<h2>The hiring checklist</h2>
<ol>
<li><strong>Live work, not just screenshots.</strong> Ask for links to production apps. Open them. Ask what they personally built versus the team.</li>
<li><strong>Stack fit.</strong> Common modern stacks: React or Next.js with TypeScript on the front end; Node.js with NestJS or Express on the back end; PostgreSQL, MySQL or MongoDB; AWS or similar for hosting.</li>
<li><strong>Back-end depth.</strong> Ask how they handle authentication (for example JWT), roles and permissions, database design and payments. Many "full-stack" developers are mainly front-end.</li>
<li><strong>Communication.</strong> Agree how often you get demos and updates. Weekly or fortnightly working demos are a good standard.</li>
<li><strong>Ownership.</strong> The code repository (GitHub or GitLab), domain, hosting and third-party accounts should be in your name from day one.</li>
<li><strong>Written scope.</strong> List features, what is out of scope, milestones and payment per milestone.</li>
<li><strong>A small paid start.</strong> Begin with a one or two week milestone. It tells you more than any interview.</li>
<li><strong>After launch.</strong> Agree how bugs, hosting and future changes will be handled and charged.</li>
</ol>

<h2>Questions to ask in the interview</h2>
<ul>
<li>"Show me something you built end to end. What was the hardest part?"</li>
<li>"How would you structure the database for my app?"</li>
<li>"How do you deploy, and how do you handle backups?"</li>
<li>"How would you keep my users' data secure?"</li>
<li>"What would you build first, and why?"</li>
</ul>

<h2>Red flags</h2>
<ul>
<li>No live projects, or vague answers about their own role.</li>
<li>Refusing to put the code in your repository.</li>
<li>A fixed price for a vague scope, or no written scope at all.</li>
<li>No demos until "it's finished".</li>
</ul>

<h2>Freelancer, agency or full-time?</h2>
<ul>
<li><strong>Freelancer:</strong> best value for a defined project; check availability and backup.</li>
<li><strong>Agency:</strong> more people and process, higher cost.</li>
<li><strong>Full-time remote:</strong> best for an ongoing product with continuous work.</li>
</ul>

<h2>About me</h2>
<p>I am Shams Ullah Baig, a full-stack developer and AI engineer in Islamabad with 3+ years building production systems for government, healthcare, SaaS and tourism clients, including the <a href="/projects/dts-gilgit-baltistan-tourism-portal/">DTS Gilgit-Baltistan portal</a>, <a href="/projects/promis-product-management-system/">PROMIS</a> and <a href="/projects/uxl-pos-point-of-sale/">UXL POS</a>. Every project on this site is live, and clients own their code and accounts.</p>
""",
        "faq": [
            ("Where can I find a full-stack developer in Pakistan?", "Through referrals, LinkedIn, GitHub, freelance platforms and developer portfolios. Prioritize people who can show live projects and explain their own role in them."),
            ("What stack should a full-stack developer know?", "A common modern stack is React or Next.js with TypeScript, Node.js with NestJS or Express, a SQL or MongoDB database, and cloud hosting such as AWS."),
            ("Should I pay a developer hourly or fixed price?", "Fixed price works for a clearly defined scope. Hourly or monthly works for ongoing or changing work. Either way, pay per milestone."),
            ("How do I protect my code when hiring remotely?", "Keep the repository, domain and hosting accounts in your own name from day one and give the developer access, rather than the other way round."),
            ("Can I hire you?", 'Yes. See <a href="/hire-full-stack-developer/">hire a full-stack developer</a> or <a href="/#contact">contact me</a>.'),
        ],
    },
    {
        "slug": "fix-search-console-canonical-cloudflare-404",
        "title": "Fix “Google Chose Different Canonical” & Cloudflare 404s",
        "desc": "How to fix Search Console's 'Duplicate, Google chose different canonical than user' and 404s on /cdn-cgi/l/email-protection on a Cloudflare site.",
        "h1": "How to Fix “Google Chose Different Canonical” and Cloudflare /cdn-cgi/ 404s in Search Console",
        "date": "2026-12-09",
        "tags": ["Technical SEO", "Search Console", "Cloudflare"],
        "service": "seo-aeo-services",
        "answer": (
            "“Duplicate, Google chose different canonical than user” means Google found pages it considers "
            "duplicates and picked a different URL as the main one than your canonical tag says. It is common right "
            "after a domain move. Fix it by making the old URLs 301-redirect to the new ones, keeping canonicals, "
            "sitemap and internal links on the new URL, then requesting indexing and validating the fix. 404s on "
            "/cdn-cgi/l/email-protection come from Cloudflare's Email Obfuscation rewriting mailto links; turn that "
            "feature off or wrap pages in <!--email_off--> comments."
        ),
        "body": """
<p>I hit both of these on this portfolio after moving it from <code>shamsullah01.github.io</code> to a custom domain behind Cloudflare. Here is what caused them and how I fixed them.</p>

<h2>What does "Duplicate, Google chose different canonical than user" mean?</h2>
<p>Your page says, through <code>&lt;link rel="canonical"&gt;</code>, "this URL is the original". Google looked at the signals (redirects, internal links, sitemaps, which version it saw first, content similarity) and decided another URL is the original instead. Google then indexes its choice and leaves yours out.</p>

<h2>Common causes</h2>
<ul>
<li><strong>A recent domain or HTTPS move.</strong> Google still trusts the old URLs it has known for longer.</li>
<li><strong>Both versions resolve.</strong> http and https, www and non-www, or the old domain still serving pages instead of redirecting.</li>
<li><strong>Mixed signals.</strong> The sitemap, internal links or hreflang point to a different version than the canonical tag.</li>
<li><strong>Near-duplicate content.</strong> Several pages built from the same template with only a few words changed.</li>
</ul>

<h2>How to fix it</h2>
<ol>
<li>Use URL Inspection on an affected page and read "Google-selected canonical". That tells you which URL Google prefers.</li>
<li>Make every alternative version (old domain, http, www) 301-redirect to the exact canonical URL, including the trailing slash.</li>
<li>Check that the canonical tag, sitemap, internal links, Open Graph URL and structured data all use the same URL.</li>
<li>Make sure the pages are genuinely different, with unique titles, descriptions, headings and content.</li>
<li>Request indexing for the affected pages, resubmit the sitemap, then click "Validate fix". After a domain move it can take a few weeks to settle.</li>
</ol>

<h2>Why does Search Console show 404s on /cdn-cgi/l/email-protection?</h2>
<p>If your site runs through Cloudflare with Email Address Obfuscation turned on (under Scrape Shield), Cloudflare rewrites every email address and <code>mailto:</code> link in your HTML into a link like <code>/cdn-cgi/l/email-protection#…</code> and decodes it with JavaScript in the browser. Googlebot follows the rewritten link, gets a 404, and reports it. It also hides your email from AI tools that read your page without running JavaScript.</p>

<h2>How to fix the Cloudflare email-protection 404</h2>
<ul>
<li><strong>Option 1:</strong> in the Cloudflare dashboard, go to Scrape Shield and turn off Email Address Obfuscation.</li>
<li><strong>Option 2:</strong> wrap the HTML where emails appear (or the whole body) in <code>&lt;!--email_off--&gt;</code> and <code>&lt;!--/email_off--&gt;</code> comments. Cloudflare skips those areas.</li>
</ul>
<p>Then click "Validate fix" on the 404 report. The old URLs drop out as Google re-crawls.</p>

<h2>Bonus: redirects going to http:// behind Cloudflare</h2>
<p>If redirects on your site point to <code>http://</code> even though you use HTTPS, your Cloudflare SSL mode is probably "Flexible", so the origin (for example GitHub Pages) thinks the visitor is on http. Set SSL/TLS mode to "Full" and turn on "Always Use HTTPS".</p>
""",
        "faq": [
            ("Is 'Google chose different canonical' an error?", "It is a status rather than an error, but it means the page you want indexed is not the one Google shows. It is worth fixing for important pages."),
            ("How long does it take Google to accept my canonical?", "After fixing redirects and signals, it usually takes from a few days to a few weeks, depending on how often Google crawls your site."),
            ("Does Cloudflare email obfuscation hurt SEO?", "It creates 404 URLs that Search Console reports and hides your email from crawlers that do not run JavaScript. Most sites are better off turning it off."),
            ("What does <!--email_off--> do?", "It tells Cloudflare not to obfuscate email addresses in the HTML between &lt;!--email_off--&gt; and &lt;!--/email_off--&gt;."),
            ("Can you fix my Search Console errors?", 'Yes. See my <a href="/seo-aeo-services/">SEO and AEO service</a>.'),
        ],
    },
    {
        "slug": "ai-agent-vs-chatbot",
        "title": "AI Agent vs Chatbot: What Is the Difference?",
        "desc": "AI agent vs chatbot explained: what each does, real examples, when a business needs one or the other, and how to move from a chatbot to an agent.",
        "h1": "AI Agent vs Chatbot: What Is the Difference, and Which Does Your Business Need?",
        "date": "2026-12-09",
        "tags": ["AI agents", "AI chatbots", "Automation"],
        "service": "ai-agent-development",
        "answer": (
            "A chatbot answers questions in a conversation. An AI agent also takes actions to reach a goal: it can "
            "check a calendar and book an appointment, qualify a lead and save it to a CRM, or look up an order and "
            "update it, deciding which tool to use at each step. If you only need customers' questions answered, a "
            "chatbot is enough. If you want work done without staff involvement, such as bookings, lead capture or "
            "follow-ups, you need an AI agent."
        ),
        "body": """
<h2>What is a chatbot?</h2>
<p>A chatbot is software that holds a conversation. Older chatbots followed fixed scripts and buttons. Modern AI chatbots use a large language model (LLM) such as GPT or Claude and can answer free-form questions, ideally from your own documents using RAG (retrieval-augmented generation). Their job ends when the answer is given.</p>

<h2>What is an AI agent?</h2>
<p>An AI agent is an LLM connected to tools and given a goal. It decides what to do next, calls a tool (a calendar, a database, a CRM, an email or WhatsApp API), reads the result and continues until the job is done or it needs a human. The conversation is only the front door; the value is in the actions.</p>

<h2>AI agent vs chatbot: side by side</h2>
<ul>
<li><strong>Main job:</strong> a chatbot answers; an agent answers and acts.</li>
<li><strong>Connections:</strong> a chatbot needs your content; an agent also needs access to your systems (calendar, CRM, booking or order system).</li>
<li><strong>Example question:</strong> "What are your opening hours?" suits a chatbot. "Book me in for Thursday afternoon" needs an agent.</li>
<li><strong>Risk:</strong> a chatbot's worst case is a wrong answer; an agent's worst case is a wrong action, so it needs clear limits and checks.</li>
<li><strong>Build effort:</strong> a chatbot is quicker to build; an agent takes more work because each integration must be built and tested.</li>
</ul>

<h2>Real examples</h2>
<ul>
<li><strong>Chatbot:</strong> a website widget that answers questions about services, prices and policies from your documents.</li>
<li><strong>AI agent:</strong> <a href="/projects/agentra-ai-agents/">Agentra by Valour AI</a>, which I worked on, builds agents trained on a business's own documents that answer customers, qualify leads and book appointments straight into the calendar, 24/7.</li>
<li><strong>AI inside a business system:</strong> in <a href="/projects/ims-ai-enterprise-platform/">IMS for USS Group</a>, AI data processing turns incoming information into structured records, which cut manual data entry by about 30%.</li>
</ul>

<h2>Which does your business need?</h2>
<ul>
<li><strong>Choose a chatbot if</strong> most enquiries are repeated questions and your team handles the follow-up.</li>
<li><strong>Choose an AI agent if</strong> you lose leads or bookings outside office hours, staff spend hours on repetitive steps, or customers expect instant confirmation.</li>
<li><strong>Start small:</strong> many businesses launch a chatbot first, review real conversations, then add one action at a time, such as lead capture and then booking, turning it into an agent.</li>
</ul>

<h2>How do you keep an AI agent safe?</h2>
<ul>
<li>Give it only the tools and permissions it needs.</li>
<li>Require confirmation before irreversible actions such as payments or cancellations.</li>
<li>Log every action so you can review what it did.</li>
<li>Hand over to a human when the request is unclear or outside its scope.</li>
</ul>
""",
        "faq": [
            ("Is ChatGPT a chatbot or an AI agent?", "ChatGPT started as a chatbot. With tools such as web browsing and actions it can behave like an agent, but a business AI agent is usually a custom system connected to that business's own tools and data."),
            ("Can a chatbot be upgraded to an AI agent?", "Yes. A chatbot that already answers from your documents can be given tools one at a time, for example lead capture first, then calendar booking."),
            ("Do AI agents replace staff?", "They mainly take over repetitive steps such as answering common questions, collecting details and booking slots, so staff can focus on work that needs a person."),
            ("What tools do AI agents connect to?", "Common ones are calendars, CRMs, booking and order systems, databases, email and WhatsApp, usually through their APIs."),
            ("Can you build an AI agent for my business?", 'Yes. See <a href="/ai-agent-development/">AI agent development</a>, or start with an <a href="/ai-chatbot-development/">AI chatbot</a>.'),
        ],
    },
    {
        "slug": "how-to-show-up-in-google-ai-overviews",
        "title": "How to Show Up in Google AI Overviews",
        "desc": "How Google AI Overviews choose sources, what Google says about optimizing for them, and a practical checklist to get your pages cited.",
        "h1": "How to Get Your Website Cited in Google AI Overviews",
        "date": "2026-12-09",
        "tags": ["AEO", "Google", "AI search"],
        "service": "seo-aeo-services",
        "answer": (
            "Google says there is no special markup or file needed for AI Overviews: a page must be indexed and "
            "eligible to show a snippet in normal Search, and the usual SEO best practices apply. To improve your "
            "chances of being cited, make sure the page is crawlable and indexed, answer the question directly near "
            "the top, keep content accurate and specific, use clear headings and structured data, and build a strong, "
            "consistent reputation on other sites."
        ),
        "body": """
<h2>What are Google AI Overviews?</h2>
<p>AI Overviews are the AI-written summaries Google shows at the top of some search results, with links to the pages it used. Being one of those linked sources can bring visibility even when the searcher does not scroll to the regular results.</p>

<h2>What does Google officially say?</h2>
<ul>
<li>Pages need to be indexed and eligible to be shown with a snippet in Google Search.</li>
<li>There are no extra technical requirements or special schema for AI Overviews.</li>
<li>The same fundamentals apply: helpful, reliable, people-first content; good page experience; and allowing Googlebot to crawl.</li>
<li><strong>Google-Extended does not control AI Overviews.</strong> Blocking Google-Extended in robots.txt affects use of your content for Gemini models, not whether you appear in Search or AI Overviews.</li>
</ul>

<h2>Checklist: how to get cited in AI Overviews</h2>
<ol>
<li><strong>Be indexed.</strong> Use URL Inspection in Google Search Console. Fix "Crawled, currently not indexed", wrong canonicals and 404s first.</li>
<li><strong>Do not block snippets.</strong> Avoid <code>nosnippet</code> or a very small <code>max-snippet</code> on pages you want cited. Use <code>data-nosnippet</code> only for parts you want kept out.</li>
<li><strong>Answer first.</strong> Put the question in a heading and a direct one or two sentence answer right under it, then the detail.</li>
<li><strong>Cover the follow-up questions.</strong> AI Overviews often answer several related questions at once. A FAQ section covering those increases the number of passages that can be used.</li>
<li><strong>Be specific and verifiable.</strong> Real numbers, named examples and first-hand experience beat generic text.</li>
<li><strong>Show who wrote it.</strong> Author names, an about page, and Person or Organization structured data help Google connect content to a real expert or business.</li>
<li><strong>Keep pages fast and mobile-friendly.</strong> Page experience still matters for which pages get surfaced.</li>
<li><strong>Earn mentions elsewhere.</strong> Links and consistent mentions from trusted sites support your reputation for the topic.</li>
</ol>

<h2>How do you track AI Overview visibility?</h2>
<p>Search Console includes AI Overview appearances in the normal Performance report rather than as a separate filter. Watch impressions and clicks for the pages and queries you target, and manually check important queries in an incognito window, keeping in mind results vary by location and person.</p>

<h2>Is optimizing for AI Overviews different from optimizing for ChatGPT?</h2>
<p>Mostly not. Both reward crawlable, clearly structured, answer-first content from a trustworthy source. The extra steps for ChatGPT, Perplexity and Claude are allowing their crawlers, being indexed in Bing as well, and optionally adding an llms.txt file. See <a href="/blog/what-is-aeo-answer-engine-optimization/">what AEO is and how to get recommended by ChatGPT</a>.</p>
""",
        "faq": [
            ("Do I need special schema for Google AI Overviews?", "No. Google says no special markup is required. Structured data still helps Google understand your pages, so it is worth having."),
            ("Does blocking Google-Extended remove me from AI Overviews?", "No. Google-Extended controls use of your content for Gemini models. AI Overviews are part of Search and follow Googlebot and snippet controls."),
            ("Can I opt out of AI Overviews?", "You can limit how your content is shown with nosnippet, max-snippet or data-nosnippet, but these also limit normal search snippets."),
            ("Why is my page ranking but not cited in AI Overviews?", "The AI Overview may use passages that answer the question more directly. Add a clear direct answer near the top and cover related follow-up questions."),
            ("Can you help my site appear in AI Overviews?", 'Yes. See my <a href="/seo-aeo-services/">SEO and AEO service</a>.'),
        ],
    },
    {
        "slug": "schema-markup-for-small-businesses",
        "title": "Schema Markup for Small Businesses: What to Add",
        "desc": "Which schema markup a small business website should add (Organization, LocalBusiness, Service, FAQ, Breadcrumb), with JSON-LD examples and testing tips.",
        "h1": "Schema Markup for Small Businesses: Which Structured Data Should You Add?",
        "date": "2026-12-09",
        "tags": ["Technical SEO", "Schema", "AEO"],
        "service": "seo-aeo-services",
        "answer": (
            "Most small business websites should add, in JSON-LD format: Organization or LocalBusiness on the homepage "
            "(name, logo, address, phone, opening hours, social profiles), WebSite, BreadcrumbList on inner pages, "
            "Service or Product on offer pages, Person for founders or authors, Article or BlogPosting on blog posts, "
            "and FAQPage where a page has a real FAQ. Structured data helps Google and AI tools understand exactly who "
            "you are and what you offer, and some types unlock rich results."
        ),
        "body": """
<h2>What is schema markup?</h2>
<p>Schema markup (structured data) is code that describes the facts on a page in a format machines read without guessing, using the shared vocabulary at schema.org. Google recommends the JSON-LD format: a script block in the page that does not change what visitors see.</p>

<h2>Why does it matter for SEO and AEO?</h2>
<ul>
<li><strong>Clarity:</strong> it states plainly that this is a business, this is its address, these are its services and this person wrote this article.</li>
<li><strong>Rich results:</strong> some types can show extra information in Google, such as breadcrumbs, product details or business info.</li>
<li><strong>AI understanding:</strong> AI systems that read your page get clean facts that match your visible content.</li>
</ul>

<h2>Which schema types should a small business add?</h2>
<ol>
<li><strong>Organization or LocalBusiness</strong> (homepage): name, logo, URL, address, phone, opening hours, area served and <code>sameAs</code> links to your social profiles. Use a specific subtype if one fits, such as TravelAgency, Restaurant or Dentist.</li>
<li><strong>WebSite</strong> (homepage): your site name, so Google shows it correctly.</li>
<li><strong>BreadcrumbList</strong> (inner pages): the page's position in your site.</li>
<li><strong>Service or Product</strong> (offer pages): what you sell, who provides it and where.</li>
<li><strong>Person</strong> (about or author pages): for founders, freelancers and authors, with job title and profiles.</li>
<li><strong>Article or BlogPosting</strong> (blog): headline, author, dates and image.</li>
<li><strong>FAQPage</strong> (pages with a visible FAQ): question and answer pairs.</li>
</ol>

<h2>Example: LocalBusiness JSON-LD</h2>
<pre><code>&lt;script type="application/ld+json"&gt;
{
  "@context": "https://schema.org",
  "@type": "TravelAgency",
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

<h2>Is FAQ schema still worth adding?</h2>
<p>Since 2023 Google shows FAQ rich results mainly for well-known government and health sites, so most businesses will not get the expandable FAQ in search results. The markup is still valid and still describes your questions and answers clearly to search engines and AI tools, so it is worth adding where the page has a genuine, visible FAQ.</p>

<h2>Rules to follow</h2>
<ul>
<li>Mark up only what is visible on the page. Hidden or false information can lead to a manual action.</li>
<li>Use one consistent <code>@id</code> for your business or person across pages, so all pages point to the same entity.</li>
<li>Keep it updated when your address, phone or services change.</li>
</ul>

<h2>How to test schema markup</h2>
<ul>
<li>Google's Rich Results Test: checks eligibility for Google rich results.</li>
<li>Schema Markup Validator (validator.schema.org): checks general schema.org validity.</li>
<li>Search Console enhancements reports: show errors across your whole site after Google crawls it.</li>
</ul>
<p>This site uses Person, WebSite, ProfilePage, Service, CreativeWork, BlogPosting, FAQPage and BreadcrumbList, all linked to one Person ID.</p>
""",
        "faq": [
            ("What is the best format for schema markup?", "JSON-LD. Google recommends it, and it keeps the structured data separate from the visible HTML."),
            ("Does schema markup improve rankings?", "Not directly. It helps search engines understand your content and can enable rich results, which can improve how your listing looks and how often it is clicked."),
            ("Can I add schema to WordPress?", "Yes. SEO plugins add basic schema, and you can add custom JSON-LD for types they do not cover."),
            ("How many schema types can one page have?", "Several. A page can include, for example, Service, FAQPage and BreadcrumbList together, ideally linked with @id references."),
            ("Can you add schema markup to my site?", 'Yes. See my <a href="/seo-aeo-services/">SEO and AEO service</a>.'),
        ],
    },
    {
        "slug": "change-domain-without-losing-seo",
        "title": "How to Move a Website to a New Domain Without Losing SEO",
        "desc": "Step-by-step domain migration checklist: 301 redirects, canonicals, sitemaps, Search Console Change of Address, and what to expect in the weeks after.",
        "h1": "How to Move Your Website to a New Domain Without Losing SEO",
        "date": "2026-12-09",
        "tags": ["Technical SEO", "Migration", "Search Console"],
        "service": "seo-aeo-services",
        "answer": (
            "To change domains without losing SEO, keep the same pages and URL paths where possible, 301-redirect "
            "every old URL to its exact new equivalent, update canonicals, internal links, sitemaps and structured "
            "data to the new domain, verify both domains in Google Search Console and use the Change of Address tool, "
            "then submit the new sitemap and monitor indexing. Keep the redirects in place for at least a year. Some "
            "short-term ranking movement is normal while Google processes the move."
        ),
        "body": """
<p>I moved this portfolio from <code>shamsullah01.github.io</code> to a custom domain. These are the steps, plus the Search Console issues that appeared afterwards and how I dealt with them.</p>

<h2>Before the move</h2>
<ol>
<li><strong>List every URL</strong> on the old domain: from your sitemap, a crawl and Search Console's top pages.</li>
<li><strong>Map old to new.</strong> Ideally keep the same paths, so <code>old.com/about/</code> becomes <code>new.com/about/</code>.</li>
<li><strong>Verify the new domain</strong> in Google Search Console and Bing Webmaster Tools before switching.</li>
<li><strong>Note your current traffic</strong> and top queries so you can compare afterwards.</li>
</ol>

<h2>During the move</h2>
<ol>
<li><strong>301 redirects, page to page.</strong> Every old URL should redirect permanently to its exact new URL, not all to the homepage.</li>
<li><strong>Update canonicals</strong> on every page to the new domain.</li>
<li><strong>Update internal links</strong>, Open Graph URLs, structured data <code>@id</code> and <code>url</code> values, hreflang and your robots.txt sitemap line.</li>
<li><strong>Publish a new sitemap</strong> listing only new-domain URLs.</li>
<li><strong>Check HTTPS:</strong> one final version only (https, with or without www), with no redirect chains.</li>
</ol>

<h2>After the move</h2>
<ol>
<li>In the old property in Search Console, use <strong>Change of Address</strong> to point to the new domain (it requires the redirects to be working).</li>
<li>Submit the new sitemap in the new property and request indexing for key pages.</li>
<li>Update links you control: social profiles, Google Business Profile, directories, email signatures and partner sites.</li>
<li>Keep the redirects for at least a year, and ideally permanently.</li>
</ol>

<h2>Issues you may see in Search Console, and what they mean</h2>
<ul>
<li><strong>"Duplicate, Google chose different canonical than user":</strong> Google still prefers the old URLs it has known longer. It usually settles once it sees consistent redirects and canonicals. I wrote up <a href="/blog/fix-search-console-canonical-cloudflare-404/">how to fix this and Cloudflare 404s</a>.</li>
<li><strong>"Page with redirect":</strong> expected for the old URLs; not an error.</li>
<li><strong>Sitemap "could not be read" or 404:</strong> check the exact sitemap URL you submitted is in the new property and loads with status 200.</li>
<li><strong>Redirects going to http:// behind a CDN:</strong> if you use Cloudflare, set SSL mode to Full and turn on Always Use HTTPS.</li>
</ul>

<h2>How long until rankings recover?</h2>
<p>For a small, well-redirected site, Google often processes the move within a few weeks. Larger sites take longer. A temporary dip is common; a lasting drop usually points to missing or chained redirects, or pages that were not carried over.</p>
""",
        "faq": [
            ("Will changing my domain hurt SEO?", "There is usually a short period of movement, but with page-to-page 301 redirects and updated canonicals and sitemaps, rankings normally carry over."),
            ("How long should I keep 301 redirects after a domain change?", "At least one year, and ideally permanently, so old links and bookmarks keep working."),
            ("What is Google's Change of Address tool?", "A Search Console tool that tells Google your site has moved to a new domain. It requires both properties to be verified and the old site to 301-redirect to the new one."),
            ("Should I redirect all old pages to the homepage?", "No. Redirect each old page to its closest new equivalent. Mass redirects to the homepage are often treated like missing pages."),
            ("Can you handle my website migration?", 'Yes, including WordPress to custom-code moves. See my <a href="/seo-aeo-services/">SEO and AEO service</a>.'),
        ],
    },
    {
        "slug": "nextjs-vs-react-business-website",
        "title": "Next.js vs React for a Business Website: Which to Choose?",
        "desc": "Next.js vs React for a business website or web app: SEO, speed, hosting and cost compared, with a simple rule for which to choose.",
        "h1": "Next.js vs React for a Business Website: Which Should You Choose?",
        "date": "2026-12-09",
        "tags": ["Next.js", "React", "Web development"],
        "service": "hire-react-nextjs-developer",
        "answer": (
            "Next.js is a framework built on React, so the real choice is between React with Next.js and React on "
            "its own as a single-page app. For public business websites that need to rank on Google and be read by "
            "AI tools, such as marketing sites, tour catalogues, blogs and online stores, Next.js is usually the better "
            "choice because it sends ready-made HTML to browsers and crawlers. For apps behind a login, such as "
            "dashboards, admin panels and internal tools, plain React with a separate API works well."
        ),
        "body": """
<h2>What is the difference between React and Next.js?</h2>
<p>React is a library for building user interfaces. On its own it typically runs in the browser: the server sends a mostly empty page and JavaScript builds the content. Next.js is a framework around React that adds routing, server-side rendering, static generation, image optimization and API routes. The pages are still built with React components.</p>
<p>The React team itself now recommends starting new projects with a framework such as Next.js, and Create React App was deprecated in 2025.</p>

<h2>Next.js vs React: comparison</h2>
<ul>
<li><strong>SEO and AI crawlers:</strong> Next.js sends full HTML for each page, which search engines and AI tools read immediately. A client-only React app depends on crawlers running JavaScript; Google can, many AI crawlers do not.</li>
<li><strong>Speed:</strong> Next.js pages can be pre-built (static) or rendered on the server, which usually gives faster first loads and better Core Web Vitals.</li>
<li><strong>Routing:</strong> Next.js has file-based routing built in; plain React needs a router library.</li>
<li><strong>Hosting:</strong> plain React builds to static files you can host anywhere. Next.js can also export static sites, or run on Vercel, AWS or a Node.js server when it needs server features.</li>
<li><strong>Complexity:</strong> Next.js adds concepts such as server and client components and caching; for a simple internal app that may be more than you need.</li>
</ul>

<h2>When to use Next.js</h2>
<ul>
<li>Business and marketing websites that must rank on Google.</li>
<li>Large catalogues, such as tours, products or listings, with a page per item.</li>
<li>Blogs and content sites.</li>
<li>Sites that need fast loads on mobile networks.</li>
</ul>
<p>Example: I rebuilt <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>, a tour operator with about 100 trips, from WordPress as a custom Next.js site.</p>

<h2>When plain React is enough</h2>
<ul>
<li>Dashboards and admin panels behind a login, where SEO does not matter.</li>
<li>Internal business tools.</li>
<li>Apps that talk to a separate back end such as NestJS or Express.</li>
</ul>
<p>Examples: the React front ends I built for the <a href="/projects/dts-gilgit-baltistan-tourism-portal/">DTS Gilgit-Baltistan portal</a> and <a href="/projects/promis-product-management-system/">PROMIS</a> work with NestJS APIs.</p>

<h2>Simple rule</h2>
<p>If strangers need to find the page on Google or in AI answers, use Next.js. If users log in before they see anything, plain React with a good API is fine. Many products use both: a Next.js public site and a React app for logged-in users.</p>
""",
        "faq": [
            ("Is Next.js better than React?", "Next.js is not a replacement for React; it is a framework built on React. It is usually better for public websites that need SEO and speed."),
            ("Is a React website bad for SEO?", "A client-rendered React site can be indexed by Google, but it is slower to be understood and many AI crawlers do not run JavaScript. Server or static rendering, as in Next.js, avoids this."),
            ("Can I move my React app to Next.js?", "Yes. React components can usually be reused; the main work is moving routing and data fetching to Next.js patterns."),
            ("Does Next.js need special hosting?", "Not always. Static Next.js sites can be hosted anywhere. Server features need a Node.js host or a platform such as Vercel or AWS."),
            ("Can I hire you for a React or Next.js project?", 'Yes. See <a href="/hire-react-nextjs-developer/">hire a React and Next.js developer</a>.'),
        ],
    },
    {
        "slug": "ai-agents-for-tour-operators",
        "title": "AI Agents for Tour Operators: Answer Travellers 24/7",
        "desc": "How tour operators can use AI agents on their website and WhatsApp to answer traveller questions, recommend trips and capture enquiries around the clock.",
        "h1": "How Tour Operators Can Use AI Agents to Answer Travellers 24/7",
        "date": "2026-12-09",
        "tags": ["Tourism", "AI agents", "WhatsApp"],
        "service": "tourism-website-development",
        "answer": (
            "A tour operator can use an AI agent, trained on its own trips, prices, seasons, visa and safety "
            "information, to answer travellers' questions instantly on the website and WhatsApp, recommend suitable "
            "tours, and collect each traveller's dates, group size and contact details before handing a warm lead to "
            "the team. It works across time zones, so enquiries from Europe, the US or Australia that arrive at "
            "night in Pakistan are still answered right away."
        ),
        "body": """
<h2>Why do tour operators lose enquiries?</h2>
<ul>
<li>International travellers write in their own daytime, which is often night in Pakistan.</li>
<li>The same questions come in again and again: best season, visa, safety, prices, fitness level, what is included.</li>
<li>A traveller who waits a day for a reply has often already booked with someone else.</li>
</ul>

<h2>What can an AI agent do for a tour company?</h2>
<ol>
<li><strong>Answer common questions</strong> from your own content: itineraries, inclusions, prices, seasons, altitude and fitness, visas and safety.</li>
<li><strong>Recommend trips:</strong> ask a few questions (dates, interests, budget, fitness) and suggest matching tours or treks, with links.</li>
<li><strong>Share group departures:</strong> list upcoming fixed-date departures and booking status.</li>
<li><strong>Capture the lead:</strong> collect name, travel dates, group size, country and WhatsApp or email, and send it to your team or CRM.</li>
<li><strong>Hand over to a human</strong> for custom quotes, payments and anything it is not sure about.</li>
</ol>

<h2>Website chat or WhatsApp?</h2>
<p>Ideally both, backed by the same knowledge. A website chat catches visitors while they are browsing a trip page. WhatsApp is where many travellers prefer to continue. Businesses connect bots to WhatsApp through Meta's WhatsApp Business Platform; replies to a customer's message are free-form within a 24-hour window, and messages started by the business outside that window need pre-approved templates. Plan your follow-up flow around that rule.</p>

<h2>What does the agent need to be trained on?</h2>
<ul>
<li>Every trip: itinerary, duration, price range, inclusions and exclusions, difficulty.</li>
<li>Seasons per region, for example when to visit Hunza, Skardu or Swat.</li>
<li>Visa process, safety guidance, payment and cancellation policies.</li>
<li>Your tone of voice and the questions it must always hand over to a person.</li>
</ul>
<p>If your site already has well-structured trip pages and guides, as a custom site like <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a> does, much of this content already exists.</p>

<h2>How do you keep it accurate?</h2>
<ul>
<li>Answer only from your content (RAG) and say "let me connect you with our trip planner" when unsure.</li>
<li>Do not let it confirm availability or prices it cannot check live.</li>
<li>Review conversations weekly at first and improve weak answers.</li>
<li>Update the content whenever prices, dates or policies change.</li>
</ul>

<h2>Do I need a new website to add an AI agent?</h2>
<p>No. An agent can be added to an existing WordPress or custom site and to WhatsApp. A rebuild makes sense only if the site itself is slow or hard to maintain; see <a href="/blog/wordpress-vs-custom-website-tour-operators/">WordPress vs a custom website for tour operators</a>.</p>
""",
        "faq": [
            ("Can an AI agent book tours automatically?", "It can collect all booking details and, if connected to a booking or calendar system, reserve a slot. Most tour operators keep custom quotes and payments with a person."),
            ("Can the AI agent reply on WhatsApp?", "Yes, through Meta's WhatsApp Business Platform. Free-form replies are allowed within 24 hours of the traveller's last message; later follow-ups use approved templates."),
            ("Will the AI give travellers wrong information?", "Set up correctly, it answers only from your own content and hands over to a person when it is unsure. Regular reviews keep it accurate."),
            ("Which languages can a travel AI agent use?", "Modern language models handle English and many other languages, so an agent can reply in the traveller's language while using your English content."),
            ("Can you add an AI agent to my tour company?", 'Yes. See <a href="/tourism-website-development/">tourism websites and AI agents for tour operators</a>.'),
        ],
    },
]
