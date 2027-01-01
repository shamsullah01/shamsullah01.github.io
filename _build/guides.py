"""Topic hub pages at /guides/<slug>/: each groups blog posts into an ordered reading path.

Every post should belong to exactly one guide (build_pages.py checks this).
GUIDES = [{slug, title (<=60), desc (<=158), h1, eyebrow, intro (HTML), service, steps: [(heading, intro, [post slugs])], faq}]
"""

GUIDES = [
    {
        "slug": "seo-aeo",
        "title": "SEO & AEO Guide: Rank on Google and in AI Answers",
        "desc": "A free step-by-step SEO and AEO guide: how search and AI answers work, how to audit and fix your site, structure content, and measure results.",
        "h1": "The SEO & AEO Guide: Rank on Google and Get Cited by AI",
        "eyebrow": "Guide · SEO & AEO",
        "intro": """<p><strong>SEO</strong> (search engine optimization) gets your pages ranked in Google and Bing. <strong>AEO</strong> (answer engine optimization) gets your business named and cited when people ask ChatGPT, Perplexity, Gemini or Google's AI Overviews. They share the same foundations: a site that search engines can crawl, pages that answer real questions clearly, and a business that other sites talk about.</p>
<p>This guide puts my articles in the order I would read them if I were starting from zero. Work through the four stages: understand how search and AI answers work, fix the technical foundations, structure your content, then plan and measure. Each article opens with a short answer, so you can skim and go deeper only where you need to.</p>""",
        "service": "seo-aeo-services",
        "steps": [
            ("Understand how search and AI answers work",
             "Start with the terms, how AI assistants choose which sites to quote, and how AI shopping agents pick products.",
             ["what-is-aeo-answer-engine-optimization", "geo-vs-aeo-vs-seo", "how-to-show-up-in-google-ai-overviews", "ai-shopping-agents-agentic-commerce"]),
            ("Audit and fix the foundations",
             "Make sure Google can crawl and index the right version of every page, and set up the tools that show you what is happening.",
             ["what-is-an-seo-audit", "google-search-console-vs-google-analytics", "fix-search-console-canonical-cloudflare-404", "change-domain-without-losing-seo"]),
            ("Structure your site and content",
             "Turn real customer questions into pages, headings and structured data that both people and machines can read.",
             ["keyword-research-for-aeo", "website-structure-for-aeo", "schema-markup-for-small-businesses", "what-is-llms-txt"]),
            ("Plan, track and improve",
             "Put it together into a 90-day plan and measure whether you are being found and cited.",
             ["aeo-strategy-step-by-step", "how-to-measure-aeo-geo-success", "aeo-troubleshooting-not-cited-by-ai"]),
        ],
        "faq": [
            ("Where should a beginner start with SEO and AEO?", "Start with an audit: confirm Google can crawl and index your pages in Search Console, fix errors, then improve the pages that matter most for customers. Clear, answer-first content comes next."),
            ("Is AEO different from SEO?", "AEO builds on SEO. Most AI assistants find pages through search indexes, so the same technical foundations apply; AEO adds a focus on clear, quotable answers and consistent information about your business across the web."),
            ("How long does SEO take to work?", "Technical fixes can show results within weeks of Google re-crawling your pages. Ranking for competitive searches usually takes several months of consistent work."),
            ("Can you do SEO and AEO for my website?", 'Yes. See my <a href="/seo-aeo-services/">SEO and AEO service</a>, or send me your website for a list of the main issues.'),
        ],
    },
    {
        "slug": "ai-agents-chatbots",
        "title": "AI Agents & Chatbots Guide for Businesses",
        "desc": "A plain-English guide to AI agents and chatbots for businesses: how they differ, the main types, how to build one on your documents, and real use cases.",
        "h1": "The AI Agents & Chatbots Guide for Businesses",
        "eyebrow": "Guide · AI Agents & Chatbots",
        "intro": """<p>An <strong>AI chatbot</strong> answers questions; an <strong>AI agent</strong> also takes actions, such as booking an appointment or updating a CRM. Both run on large language models like those from OpenAI and Anthropic, and both work best when they answer from your own documents instead of general knowledge.</p>
<p>This guide takes you from the basics to a working build: what the difference is, which type of agent fits which job, how to train a chatbot on your own material safely, and what this looks like in a real industry. I build these systems for clients, so every article is written from practice.</p>""",
        "service": "ai-agent-development",
        "steps": [
            ("Understand the options",
             "Know what you are buying before you build: a chatbot, an agent, or a mix.",
             ["ai-agent-vs-chatbot", "types-of-ai-agents"]),
            ("Build one on your own documents",
             "The practical setup: collect your content, index it, and keep answers grounded and safe.",
             ["add-ai-chatbot-trained-on-your-documents"]),
            ("See it in a real industry",
             "How agents answer travellers and capture enquiries for tour operators, step by step.",
             ["ai-agents-for-tour-operators"]),
            ("Keep your agents secure",
             "Skills, MCP servers and tools give agents real access, so install them carefully, limit what they can reach and enforce your rules outside the model.",
             ["malicious-ai-agent-skills-mcp-security", "ai-agent-guardrails-aws-greenlight"]),
            ("Get ready for customers' AI agents",
             "Customers now send AI agents to call and compare businesses for them. Make sure yours answers well.",
             ["google-ask-for-me-ai-calling-businesses"]),
        ],
        "faq": [
            ("Should my business start with a chatbot or an AI agent?", "Usually a chatbot. It answers the most common questions quickly and shows you what customers ask; then you add actions such as bookings one at a time."),
            ("Will an AI chatbot make up answers?", "It can if it is set up badly. A chatbot grounded in your documents, instructed to say when it does not know and tested on real questions, keeps wrong answers rare."),
            ("Do I need technical staff to run an AI chatbot?", "No. Once it is built, updating it usually means editing the documents it answers from. Reviewing conversations every few weeks keeps it accurate."),
            ("Can you build an AI agent or chatbot for my business?", 'Yes. See <a href="/ai-agent-development/">AI agent development</a> and <a href="/ai-chatbot-development/">AI chatbot development</a>.'),
        ],
    },
    {
        "slug": "web-development-hiring",
        "title": "Website & App Development Guide: Build or Hire",
        "desc": "A practical guide to building a website or web app: choosing WordPress, React or Next.js, and how to hire, outsource or use AI without wasting money.",
        "h1": "The Website & App Development Guide: Choose, Build and Hire",
        "eyebrow": "Guide · Web Development & Hiring",
        "intro": """<p>Most expensive website and software mistakes happen before any code is written: the wrong platform, the wrong hire, or a scope nobody wrote down. This guide covers the decisions that come first.</p>
<p>Read it in order: choose the right platform for what your site must do, then decide who builds it and how to check them. It is written from my own work as a full-stack developer on government, healthcare, retail, tourism and SaaS platforms.</p>""",
        "service": "hire-full-stack-developer",
        "steps": [
            ("Choose the right platform",
             "WordPress, React or Next.js: what each is good at, and when a custom build pays off.",
             ["nextjs-vs-react-business-website", "wordpress-vs-custom-website-tour-operators"]),
            ("Decide who builds it",
             "Hiring, outsourcing or building with AI tools, and how to vet a developer before you pay.",
             ["saas-startup-hire-outsource-or-ai", "hire-full-stack-developer-pakistan-checklist"]),
            ("Build faster with AI coding models",
             "What the newest AI coding models from OpenAI, Anthropic, Google and Amazon do well, what they cost, which Claude skills improve their design work, and how to keep their code reviewable.",
             ["gpt-6-3-astra-for-coding", "claude-opus-5-6-for-coding", "gemini-helium-for-business", "amazon-ergo-open-weight-model", "best-claude-skills-for-website-design"]),
        ],
        "faq": [
            ("Should I build my website on WordPress or custom code?", "WordPress suits simple sites you want to edit heavily yourself. Custom code suits sites that must be fast, rank well, or do something specific such as bookings, portals or a SaaS product."),
            ("Is Next.js better than React for a business website?", "For public websites, usually yes, because Next.js renders pages on the server so they load fast and are easy for search engines to read. For apps behind a login, plain React is also fine."),
            ("What should I check before hiring a developer?", "Live projects they actually built, who will own the code and accounts, a written scope and price, and regular demos during the build."),
            ("Can you build my website or web app?", 'Yes. See <a href="/hire-full-stack-developer/">full-stack development</a>, <a href="/custom-web-application-development/">custom web apps and SaaS</a> or, if you are local, <a href="/web-developer-islamabad/">web developer in Islamabad</a>.'),
        ],
    },
]
