"""Extra long-form content for service pages, merged into SERVICES by build_pages.py.

EXTRA[slug] = {
  "sections": HTML (h2/h3/p/ul/ol/table) rendered after "How we'll work",
  "faq": [(question, answer HTML)] inserted before the page's last FAQ ("How do I start?"),
  "reading": [blog slugs] shown in the sidebar "Related articles" box (after posts tagged with this service),
}
Facts here must match the rest of the site: real projects only, no invented clients, results or prices.
"""

EXTRA = {
    "web-developer-islamabad": {
        "sections": """
<h2>Why hire a web developer based in Islamabad?</h2>
<p>A local developer works in your time zone, can meet you in person in Islamabad or Rawalpindi, and understands how customers here actually behave: most enquiries arrive on WhatsApp or by phone, many people browse on mobile data, and trust comes from a clear address, real photos and a working phone number. I build for those habits from the first sketch, not as an afterthought.</p>
<p>I have worked from Islamabad on government, healthcare, retail and tourism platforms, and I am available for remote work with businesses anywhere in Pakistan or abroad.</p>

<h2>What kind of website does your business need?</h2>
<p>The right build depends on what the site has to do for you. This is how I usually match the business to the build:</p>
<table>
<thead><tr><th>Your business</th><th>What usually works</th><th>Similar work</th></tr></thead>
<tbody>
<tr><td>Shop, clinic, restaurant or local service</td><td>A fast business website with WhatsApp, map, opening hours and a Google Business Profile</td><td>Business websites</td></tr>
<tr><td>Tour operator or travel company</td><td>A trip catalogue with itineraries, departures and enquiry forms on every page</td><td><a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>, <a href="/projects/elham-asia-tour-operator-website/">Elham Asia</a></td></tr>
<tr><td>Shop or chain with stock and branches</td><td>A point-of-sale and inventory web app with invoicing and online payments</td><td><a href="/projects/uxl-pos-point-of-sale/">UXL POS</a></td></tr>
<tr><td>Training institute or school</td><td>A learning platform with courses, progress tracking and mobile apps</td><td><a href="/projects/levelupskills-ai-learning-platform/">LevelUpSkills.io</a></td></tr>
<tr><td>Government or regulated service</td><td>An online portal with applications, approvals, payments and certificates</td><td><a href="/projects/dts-gilgit-baltistan-tourism-portal/">DTS Gilgit-Baltistan</a></td></tr>
<tr><td>Company with internal paperwork</td><td>A custom dashboard for orders, records and reports</td><td><a href="/projects/promis-product-management-system/">PROMIS</a>, <a href="/projects/ims-ai-enterprise-platform/">IMS</a></td></tr>
</tbody>
</table>
<p>If you are unsure, start small. A fast five-page website that ranks and brings in WhatsApp enquiries is often worth more than a large site nobody finds. For bigger systems, see <a href="/custom-web-application-development/">custom web application development</a>.</p>

<h2>What affects the cost of a website in Islamabad?</h2>
<p>Website prices in Islamabad vary widely because "a website" can mean anything from five pages to a full booking system. These are the things that move the price, so you can decide what you really need before asking for quotes:</p>
<table>
<thead><tr><th>Factor</th><th>Keeps the cost lower</th><th>Raises the cost</th></tr></thead>
<tbody>
<tr><td>Pages</td><td>5 to 10 pages with your own text</td><td>Dozens of pages, or content written for you</td></tr>
<tr><td>Design</td><td>A clean layout built from proven patterns</td><td>A fully custom design with animations</td></tr>
<tr><td>User accounts</td><td>No logins</td><td>Customer, staff and admin logins with roles</td></tr>
<tr><td>Payments</td><td>Enquiries by WhatsApp or form</td><td>Online payments, invoices and refunds</td></tr>
<tr><td>Languages</td><td>English only</td><td>English and Urdu, including right-to-left layout</td></tr>
<tr><td>Integrations</td><td>None</td><td>CRM, accounting, SMS, email or an AI chatbot</td></tr>
</tbody>
</table>
<p>After a short free call I give a fixed quote for a clear scope, so the price does not grow halfway through. Ask any developer you talk to for the same, and read <a href="/blog/hire-full-stack-developer-pakistan-checklist/">my checklist for hiring a developer in Pakistan</a> before you sign.</p>

<h2>How to show up when people search in Islamabad</h2>
<p>A good website is only half the job; people need to find it when they search "near me" or name your area. Every local site I build includes the basics of local SEO:</p>
<ol>
<li><strong>Google Business Profile.</strong> Your exact business name, address, phone number and hours, matching the website word for word.</li>
<li><strong>City and area in the right places.</strong> Page titles, headings and text that say what you do and where, for example "physiotherapy clinic in F-8, Islamabad".</li>
<li><strong>Structured data.</strong> LocalBusiness or Organization schema so Google can read your address, hours and services. See <a href="/blog/schema-markup-for-small-businesses/">schema markup for small businesses</a>.</li>
<li><strong>Fast mobile pages.</strong> Many visitors are on mobile data, so pages are kept light. This site scores 100 for performance in Google Lighthouse on mobile.</li>
<li><strong>Reviews and listings.</strong> Real reviews on Google and consistent listings in local directories build trust with people and with search engines.</li>
<li><strong>Search Console from day one.</strong> Your sitemap submitted and indexing checked, so problems are caught early. See <a href="/blog/what-is-an-seo-audit/">what an SEO audit checks</a>.</li>
</ol>
<p>For ongoing ranking work, including showing up in ChatGPT and Google AI answers, see my <a href="/seo-aeo-services/">SEO and AEO service</a>.</p>

<h2>Projects built from Islamabad</h2>
<p>At uExel Solutions (Pvt.) Ltd. in Islamabad I work on four live platforms: the <a href="/projects/dts-gilgit-baltistan-tourism-portal/">DTS portal</a> for the Gilgit-Baltistan tourism department, with online payments, renewals and digital certificates; <a href="/projects/promis-product-management-system/">PROMIS</a> for a diagnostics company; <a href="/projects/ims-ai-enterprise-platform/">IMS</a> for USS Group, where AI data processing cut manual data entry by about 30%; and the <a href="/projects/uxl-pos-point-of-sale/">UXL POS</a> multi-tenant point-of-sale system.</p>
<p>For local tour operators I rebuilt <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>, a company with offices in Islamabad and Hunza, moving it from WordPress to a fast custom Next.js site, and built the website for <a href="/projects/elham-asia-tour-operator-website/">Elham Asia</a>, a licensed Islamabad tour operator.</p>

<h2>What you get when your website is finished</h2>
<ul>
<li><strong>Ownership.</strong> The domain, hosting and code are in your name, not mine.</li>
<li><strong>Google set up.</strong> Search Console, sitemap and analytics connected and working.</li>
<li><strong>A walkthrough.</strong> A short session showing you how to update text, photos and prices.</li>
<li><strong>Support after launch.</strong> Fixes and small changes after go-live, and ongoing work if you need it.</li>
</ul>
""",
        "faq": [
            ("Do you build websites in Urdu?", "Yes. Sites can be in English, Urdu or both, with right-to-left layout for Urdu text. I have built right-to-left, multi-language layouts for the <a href=\"/projects/ismaili-books-digital-library/\">Ismaili Books</a> digital library."),
            ("Can customers pay online through my website?", "Yes. I integrate payment gateways so customers can pay online, as on the DTS portal and UXL POS. Which options you can offer, such as cards or mobile wallets, depends on the gateway your bank or business account supports."),
            ("Should my business use WordPress or a custom website?", "WordPress suits a simple site you want to edit heavily yourself. A custom site is faster, has no plugin stack to maintain, and is easier to rank. I explain the trade-offs in <a href=\"/blog/wordpress-vs-custom-website-tour-operators/\">WordPress vs a custom website</a>."),
            ("Will I own my website and domain?", "Yes. The domain, hosting account and code are registered in your name, and you get full access from the start."),
            ("Do you offer website maintenance?", "Yes. After launch I handle fixes, updates and new features, either as needed or on a monthly arrangement."),
            ("Can you add an AI chatbot to my website?", "Yes. I build chatbots that answer customer questions from your own price lists and FAQs, day and night. See <a href=\"/ai-chatbot-development/\">AI chatbot development</a>."),
        ],
        "reading": ["hire-full-stack-developer-pakistan-checklist", "wordpress-vs-custom-website-tour-operators",
                    "schema-markup-for-small-businesses", "what-is-an-seo-audit", "nextjs-vs-react-business-website"],
    },

    "hire-react-nextjs-developer": {
        "sections": """
<h2>When should you hire a React or Next.js developer?</h2>
<p>Hire a React developer when your product needs an interactive interface: dashboards, portals, booking flows, admin panels or a SaaS app. Hire for Next.js specifically when the pages also need to rank on Google or load fast for first-time visitors, because Next.js renders pages on the server before they reach the browser.</p>
<ul>
<li>You are building a new product or MVP and need someone who can own the front end and the API.</li>
<li>Your team has more tickets than developers and needs a reliable extra pair of hands.</li>
<li>Your existing React app is slow, hard to change or still in plain JavaScript.</li>
<li>Your marketing site needs to be faster and easier to find in search and AI answers.</li>
</ul>

<h2>React or Next.js: which does your project need?</h2>
<p>React is the library for building the interface; Next.js is a framework on top of React that adds routing, server rendering and performance defaults. The React team itself now recommends starting new apps with a framework.</p>
<table>
<thead><tr><th>Project</th><th>Best fit</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Public website, blog or catalogue</td><td>Next.js</td><td>Server-rendered pages rank and load faster</td></tr>
<tr><td>SaaS app behind a login</td><td>React or Next.js</td><td>Either works; the team's existing setup decides</td></tr>
<tr><td>Admin panel or internal tool</td><td>React (with Vite)</td><td>No SEO needs, simple to host</td></tr>
<tr><td>Marketing site plus app</td><td>Next.js</td><td>One codebase for public pages and the app</td></tr>
</tbody>
</table>
<p>I go deeper in <a href="/blog/nextjs-vs-react-business-website/">Next.js vs React for a business website</a>.</p>

<h2>Ways to work together</h2>
<table>
<thead><tr><th>Model</th><th>Best for</th><th>How it works</th></tr></thead>
<tbody>
<tr><td>Fixed-scope project</td><td>A defined MVP, feature or rebuild</td><td>Written scope and fixed quote, delivered in sprints</td></tr>
<tr><td>Dedicated monthly</td><td>Teams with an ongoing backlog</td><td>I join your standups, tickets and code reviews</td></tr>
<tr><td>Hourly or ad hoc</td><td>Fixes, audits and small features</td><td>Agreed tasks, billed for time spent</td></tr>
<tr><td>Paid trial task</td><td>Checking the fit first</td><td>One small real ticket before a longer commitment</td></tr>
</tbody>
</table>

<h2>How I write React and Node.js code</h2>
<ul>
<li><strong>TypeScript end to end.</strong> Shared types between the React front end and the NestJS API catch mistakes before users do.</li>
<li><strong>Clear structure.</strong> Reusable components, predictable state and API modules that a new developer can follow.</li>
<li><strong>Secure APIs.</strong> Validation on every input, JWT authentication and role checks on the server, not only in the browser.</li>
<li><strong>Performance by default.</strong> Server rendering where it helps, lazy loading, right-sized images and lean API responses.</li>
<li><strong>Team habits.</strong> Small pull requests, readable commit history, code review and documented setup steps.</li>
<li><strong>Deployment.</strong> Docker, CI/CD pipelines and hosting on AWS, Azure or Vercel.</li>
</ul>

<h2>Results from production work</h2>
<ul>
<li>At ValourAI, API work on a remote international project made responses about 35% faster.</li>
<li>On <a href="/projects/ims-ai-enterprise-platform/">IMS</a>, a React and NestJS platform, AI data processing cut manual data entry by about 30%.</li>
<li><a href="/projects/uxl-pos-point-of-sale/">UXL POS</a> is a multi-tenant SaaS in React and NestJS with real-time sales, inventory and online payments.</li>
<li>The <a href="/projects/dts-gilgit-baltistan-tourism-portal/">DTS Gilgit-Baltistan</a> government portal handles licensing, renewals, payments and digital certificates.</li>
<li>This site's homepage scores 100 for performance in Google Lighthouse on mobile.</li>
</ul>
<p>Before you hire anyone, run through <a href="/blog/hire-full-stack-developer-pakistan-checklist/">this hiring checklist</a>.</p>
""",
        "faq": [
            ("Do you work with Next.js server rendering?", "Yes. I build server-rendered and statically generated Next.js sites so pages load fast and are fully readable by Google and AI crawlers, as on the <a href=\"/projects/exploria-pakistan-tour-operator-website/\">Exploria.pk</a> rebuild."),
            ("Which time zone do you work in?", "Pakistan Standard Time (UTC+5). That overlaps with the working day in the UK, Europe and the Gulf, and with early mornings in the US, and I keep async updates for the rest."),
            ("Can you speed up a slow React app?", "Yes. I profile the app, then fix the main causes, usually large bundles, unnecessary re-renders, oversized images and slow API calls, and measure the result before and after."),
            ("Can you migrate our JavaScript code to TypeScript?", "Yes, step by step without stopping feature work: new files in TypeScript first, then shared types for the API, then the rest of the codebase."),
            ("Do you also build the back end?", "Yes. I build Node.js back ends with NestJS or Express, with MongoDB, PostgreSQL or MySQL, so one developer can own the whole feature. See <a href=\"/hire-full-stack-developer/\">full-stack development</a>."),
        ],
        "reading": ["nextjs-vs-react-business-website", "hire-full-stack-developer-pakistan-checklist", "saas-startup-hire-outsource-or-ai"],
    },

    "ai-chatbot-development": {
        "sections": """
<h2>How does an AI chatbot trained on your documents work?</h2>
<p>The chatbot does not memorize your documents. It looks up the right passages each time someone asks a question, then writes an answer from them. This approach is called retrieval-augmented generation (RAG):</p>
<ol>
<li><strong>Collect.</strong> Your FAQs, price lists, policies, brochures and web pages are gathered in one place.</li>
<li><strong>Index.</strong> The text is split into short passages and stored in a search index that understands meaning, not just keywords.</li>
<li><strong>Retrieve.</strong> When a customer asks a question, the most relevant passages are found in milliseconds.</li>
<li><strong>Answer.</strong> The language model (OpenAI or Claude) writes a reply using only those passages, in your tone.</li>
<li><strong>Hand off.</strong> If the answer is not in your material, the bot says so and passes the chat to a person or collects contact details.</li>
</ol>
<p>I explain each step, and the common mistakes, in <a href="/blog/add-ai-chatbot-trained-on-your-documents/">how to add an AI chatbot trained on your own documents</a>.</p>

<h2>Where can your chatbot live?</h2>
<table>
<thead><tr><th>Channel</th><th>Good for</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Website chat widget</td><td>Visitors reading your service or product pages</td><td>Quickest to launch; matches your brand</td></tr>
<tr><td>WhatsApp</td><td>Customers who prefer messaging</td><td>Runs through the WhatsApp Business Platform and follows Meta's messaging rules</td></tr>
<tr><td>Inside your app</td><td>Logged-in customers asking about their account</td><td>Can use their own data, with permissions</td></tr>
<tr><td>Internal assistant</td><td>Staff searching policies and manuals</td><td>Private; never shown to the public</td></tr>
</tbody>
</table>

<h2>Do you need a chatbot or an AI agent?</h2>
<p>A chatbot answers questions. An AI agent also takes actions, such as booking an appointment, checking stock or updating your CRM. Most businesses should start with a chatbot, see which questions come in, and then add actions one at a time. Read <a href="/blog/ai-agent-vs-chatbot/">AI agent vs chatbot</a> for the full comparison, or see <a href="/ai-agent-development/">AI agent development</a> if you already know you need bookings and integrations.</p>

<h2>What affects the cost of an AI chatbot?</h2>
<table>
<thead><tr><th>Factor</th><th>Simpler</th><th>More work</th></tr></thead>
<tbody>
<tr><td>Knowledge</td><td>A few clean documents</td><td>Hundreds of files, scans or changing data</td></tr>
<tr><td>Channels</td><td>Website widget only</td><td>Website, WhatsApp and app together</td></tr>
<tr><td>Actions</td><td>Answers and lead capture</td><td>Bookings, CRM updates, order lookups</td></tr>
<tr><td>Languages</td><td>One language</td><td>Several, such as English, Urdu and Roman Urdu</td></tr>
<tr><td>Running costs</td><td>Low traffic</td><td>High traffic and long conversations</td></tr>
</tbody>
</table>
<p>Besides the build, you pay the AI provider for usage, which for most small businesses is a small monthly amount, plus hosting. I give a fixed quote for the build after a short free call.</p>

<h2>How I keep answers accurate and safe</h2>
<ul>
<li><strong>Answers only from your sources.</strong> The bot is instructed to use your material and to say "I don't know" instead of guessing.</li>
<li><strong>Tested before launch.</strong> We run it against real customer questions, including tricky and off-topic ones, and fix weak answers.</li>
<li><strong>Guardrails against misuse.</strong> Limits on what the bot will discuss, and protection against prompt injection, following the <a href="https://owasp.org/www-project-top-10-for-large-language-model-applications/" rel="noopener" target="_blank">OWASP guidance for LLM applications</a>.</li>
<li><strong>Private data stays private.</strong> Business API accounts, no sensitive customer data in the knowledge base, and hosting in your own cloud account if you prefer.</li>
<li><strong>Reviewed after launch.</strong> Conversation logs show what customers ask and where the bot needs better content.</li>
</ul>

<h2>Who uses AI chatbots?</h2>
<ul>
<li><strong>Clinics and service businesses:</strong> services, prices, hours and how to book.</li>
<li><strong>Tour operators:</strong> trips, seasons, visas and what is included. See <a href="/blog/ai-agents-for-tour-operators/">AI agents for tour operators</a>.</li>
<li><strong>Schools and training institutes:</strong> courses, fees, admissions and schedules.</li>
<li><strong>SaaS and software companies:</strong> product questions and first-line support.</li>
<li><strong>Internal teams:</strong> HR policies, manuals and procedures, as an assistant for staff.</li>
</ul>
<p>The same approach powers <a href="/projects/agentra-ai-agents/">Agentra by Valour AI</a>, custom AI agents trained on a business's own documents that answer customers, qualify leads and book appointments.</p>
""",
        "faq": [
            ("How long does it take to build an AI chatbot?", "A chatbot that answers from your documents can often be live in one to two weeks. Adding WhatsApp, bookings or other integrations usually takes a few weeks more."),
            ("Can the chatbot reply in Urdu or Roman Urdu?", "Yes. Current OpenAI and Claude models handle Urdu and Roman Urdu well enough for most customer questions. We test it on your real questions in each language before launch."),
            ("Can I update what the chatbot knows myself?", "Yes. When your prices or policies change you update the document, and the chatbot's index is refreshed, so answers change without rebuilding the bot."),
            ("Is OpenAI or Claude better for a business chatbot?", "Both work well. I test your real questions on both and pick the one that answers your material most accurately for the cost, and the setup lets you switch later."),
            ("Can the chatbot book appointments?", "A chatbot can collect details and hand over. Booking directly into your calendar makes it an AI agent, which I also build. See <a href=\"/ai-agent-development/\">AI agent development</a>."),
        ],
        "reading": ["add-ai-chatbot-trained-on-your-documents", "ai-agent-vs-chatbot", "types-of-ai-agents", "ai-agents-for-tour-operators"],
    },
}
