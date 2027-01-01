"""Curated Claude skills directory at /claude-skills/.

Every entry was checked against its public GitHub repository (folder exists, licence, install command)
on CHECKED. Descriptions are my own summaries of each skill's SKILL.md, not copied listings.

CATEGORIES = [(id, heading, intro, [skill, ...])]
skill = {name, repo, url, license, what, best, install}
"""

CHECKED = "1 January 2027"
CHECKED_ISO = "2027-01-01"

GH = "https://github.com/"


def s(name, repo, path, license, what, best, install):
    return {"name": name, "repo": repo, "url": GH + repo + (f"/tree/main/{path}" if path else ""),
            "license": license, "what": what, "best": best, "install": install}


ANTHROPIC = "/plugin marketplace add anthropics/skills"

CATEGORIES = [
    ("web-design", "Website design and UI skills",
     "These skills change how Claude designs pages: layout, typography, colour and the details that stop a site looking like every other AI-generated template.",
     [
         s("frontend-design", "anthropics/skills", "skills/frontend-design", "Anthropic (see repo)",
           "Gives Claude a clear visual direction before it writes UI code: an aesthetic, a type pairing and layout choices that do not read as default templates.",
           "New landing pages, portfolios and redesigns where the site has to look distinctive.",
           ANTHROPIC),
         s("UI UX Pro Max", "nextlevelbuilder/ui-ux-pro-max-skill", "", "MIT",
           "A searchable design knowledge base inside Claude: UI styles, colour palettes, font pairings, chart types and UX rules for web and mobile stacks.",
           "Picking a style and palette for a new product, or when you are not a designer yourself.",
           "/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill"),
         s("Taste Skill (design-taste-frontend)", "Leonxlnx/taste-skill", "skills/taste-skill", "MIT",
           "Gives coding agents art direction: it chooses a design direction, works from reference images and checks the result in a browser instead of guessing.",
           "Front ends that need a strong, opinionated look rather than safe defaults.",
           "npx skills add Leonxlnx/taste-skill --skill design-taste-frontend"),
         s("Impeccable", "pbakaus/impeccable", "", "Apache-2.0",
           "A design vocabulary for your agent: commands to polish, make bolder, critique and audit an interface, plus a detector that flags generic \u201cAI slop\u201d UI patterns.",
           "Reviewing and tightening a UI that already works but looks unfinished.",
           "npx impeccable install"),
         s("web-design-guidelines", "vercel-labs/agent-skills", "skills/web-design-guidelines", "See repo",
           "Reviews UI code against Vercel's Web Interface Guidelines: accessibility, focus states, forms, motion and layout details.",
           "A final accessibility and UX check before launch.",
           "npx skills add vercel-labs/agent-skills"),
         s("theme-factory", "anthropics/skills", "skills/theme-factory", "Anthropic (see repo)",
           "Applies one of 10 ready colour-and-font themes, or a new generated one, to HTML pages, slides and documents.",
           "Quick, consistent styling for landing pages, reports and pitch decks.",
           ANTHROPIC),
         s("canvas-design", "anthropics/skills", "skills/canvas-design", "Anthropic (see repo)",
           "Creates original posters, banners and static visuals as PNG or PDF from a written design philosophy.",
           "Hero images, social graphics and one-off visual pieces.",
           ANTHROPIC),
     ]),
    ("build-test", "Building and testing web apps",
     "Skills that make Claude write faster, cleaner React and Next.js code and then prove it works in a real browser.",
     [
         s("web-artifacts-builder", "anthropics/skills", "skills/web-artifacts-builder", "Anthropic (see repo)",
           "Builds multi-component web apps with React, Tailwind CSS and shadcn/ui, with state and routing, bundled into a single HTML file.",
           "Interactive prototypes, calculators and internal tools.",
           ANTHROPIC),
         s("react-best-practices", "vercel-labs/agent-skills", "skills/react-best-practices", "See repo",
           "Vercel Engineering's React and Next.js performance rules: data fetching, bundle size, rendering and re-render fixes.",
           "Writing or refactoring React and Next.js code that has to be fast.",
           "npx skills add vercel-labs/agent-skills"),
         s("webapp-testing", "anthropics/skills", "skills/webapp-testing", "Anthropic (see repo)",
           "Lets Claude drive a local web app with Playwright: click through flows, take screenshots and read browser logs to find bugs.",
           "Checking forms, checkouts and booking flows before every release.",
           ANTHROPIC),
         s("Superpowers", "obra/superpowers", "skills", "MIT",
           "A full development method as skills: brainstorming, written plans, test-driven development, systematic debugging and code review before completion.",
           "Larger features where you want Claude to plan and test, not just type code.",
           "/plugin install superpowers@claude-plugins-official"),
         s("Matt Pocock's skills", "mattpocock/skills", "skills", "MIT",
           "Engineering skills from TypeScript educator Matt Pocock, taken from his own agent setup: domain modelling, planning and productivity workflows.",
           "TypeScript projects and developers who want a tested personal workflow.",
           "npx skills@latest add mattpocock/skills"),
     ]),
    ("seo-aeo", "SEO and AEO skills",
     "Skills that audit a site for Google and for AI answer engines such as ChatGPT, Perplexity and Google AI Overviews.",
     [
         s("Claude SEO", "AgriciDaniel/claude-seo", "", "MIT",
           "A large SEO toolkit: 30 sub-skills and 20 sub-agents for technical SEO, E-E-A-T, schema, Core Web Vitals, local SEO, sitemaps and GEO for AI search.",
           "A deep, whole-site SEO audit with a prioritised plan.",
           "/plugin marketplace add AgriciDaniel/claude-seo"),
         s("seo-audit", "coreyhaines31/marketingskills", "skills/seo-audit", "MIT",
           "Diagnoses SEO problems: indexing, canonicals, redirects, titles, Core Web Vitals and why traffic dropped or a page will not rank.",
           "When someone says \u201cour SEO is bad\u201d and you need to know where to start.",
           "npx skills add coreyhaines31/marketingskills --skill seo-audit"),
         s("ai-seo", "coreyhaines31/marketingskills", "skills/ai-seo", "MIT",
           "Works on getting cited in AI answers: which content gets cited, why AI picks a competitor, llms.txt and agent-readable pages.",
           "Answer engine optimisation (AEO) and GEO work.",
           "npx skills add coreyhaines31/marketingskills --skill ai-seo"),
         s("schema", "coreyhaines31/marketingskills", "skills/schema", "MIT",
           "Adds, fixes and validates JSON-LD structured data and explains which types still earn rich results.",
           "Product, article, local business and FAQ markup.",
           "npx skills add coreyhaines31/marketingskills --skill schema"),
         s("site-architecture", "coreyhaines31/marketingskills", "skills/site-architecture", "MIT",
           "Plans which pages a site needs, its URL structure, navigation and internal linking, including migrations.",
           "Planning a new site or restructuring an old one before a rebuild.",
           "npx skills add coreyhaines31/marketingskills --skill site-architecture"),
     ]),
    ("content-conversion", "Copywriting and conversion skills",
     "Design gets attention; words and page structure get the enquiry. These skills work on both.",
     [
         s("copywriting", "coreyhaines31/marketingskills", "skills/copywriting", "MIT",
           "Writes or rewrites homepage, landing and pricing copy, and refuses claims you cannot support.",
           "Hero headlines, service pages and calls to action.",
           "npx skills add coreyhaines31/marketingskills --skill copywriting"),
         s("cro", "coreyhaines31/marketingskills", "skills/cro", "MIT",
           "Conversion rate optimisation: finds why a page or form is not converting and what to change first.",
           "Contact forms, booking pages and landing pages with traffic but few leads.",
           "npx skills add coreyhaines31/marketingskills --skill cro"),
         s("brand-guidelines", "anthropics/skills", "skills/brand-guidelines", "Anthropic (see repo)",
           "An example of a brand skill: it applies a fixed set of brand colours and typography to everything Claude makes. Copy its pattern for your own brand.",
           "Keeping every page, deck and document on-brand.",
           ANTHROPIC),
     ]),
    ("make-your-own", "Make your own skills",
     "The best skill is often one written for your own business. These help you build and test it.",
     [
         s("skill-creator", "anthropics/skills", "skills/skill-creator", "Anthropic (see repo)",
           "Creates new skills, improves existing ones and runs evals to check that a skill triggers and works as intended.",
           "Turning your own checklists and processes into reusable skills.",
           ANTHROPIC),
         s("mcp-builder", "anthropics/skills", "skills/mcp-builder", "Anthropic (see repo)",
           "A guide for building MCP servers in Python or TypeScript so Claude can use your own APIs and data.",
           "Connecting Claude to a booking system, CRM or internal database.",
           ANTHROPIC),
         s("docx, pdf, pptx and xlsx", "anthropics/skills", "skills", "Anthropic (see repo)",
           "Anthropic's document skills: create and edit Word files, PDFs, slide decks and spreadsheets.",
           "Proposals, reports and client handover documents.",
           "/plugin install document-skills@anthropic-agent-skills"),
     ]),
]

# Which skill for which job (used for the quick-pick table on the page and in the blog post).
PICKS = [
    ("Make a new website look distinctive", "frontend-design + Taste Skill"),
    ("Choose a colour palette and fonts", "UI UX Pro Max"),
    ("Polish or critique an existing UI", "Impeccable"),
    ("Accessibility and UX review before launch", "web-design-guidelines"),
    ("Faster React / Next.js code", "react-best-practices"),
    ("Test forms and flows in a browser", "webapp-testing"),
    ("Whole-site SEO audit", "Claude SEO or seo-audit"),
    ("Get cited by ChatGPT and AI Overviews", "ai-seo"),
    ("Better headlines and more enquiries", "copywriting + cro"),
    ("Turn your own process into a skill", "skill-creator"),
]

FAQ = [
    ("What is a Claude skill?",
     "A skill is a folder with a SKILL.md file of instructions, plus optional scripts and reference files, that Claude loads only when a task needs it. It teaches Claude a repeatable way of doing one job, such as designing a page or auditing SEO."),
    ("How do I install a Claude skill?",
     "In Claude Code, run the install command shown on each card (a /plugin or npx skills command), or copy the skill folder into ~/.claude/skills/. In the Claude app, upload the skill as a ZIP under Customize, Skills. Start a new chat afterwards so Claude picks it up."),
    ("Are Claude skills free?",
     "The skills on this page are free and open on GitHub under their own licences, mostly MIT or Apache-2.0; Anthropic's own skills carry the licence in their repository. You still need a Claude plan or API access to use them."),
    ("Are Claude skills safe to install?",
     'Only if you check them first. A skill can include scripts that run on your machine, and fake skills spreading malware have been found. Read SKILL.md and any scripts, prefer well-known publishers and pin a version. See my <a href="/blog/malicious-ai-agent-skills-mcp-security/">checklist for installing agent skills safely</a>.'),
    ("What is the best Claude skill for website design?",
     "Start with Anthropic's frontend-design for visual direction, add UI UX Pro Max for palettes and fonts, and use Impeccable or web-design-guidelines to review the result. Together they cover direction, choices and quality control."),
    ("Do skills work outside Claude?",
     'Many do. Skills follow the open <a href="https://agentskills.io" target="_blank" rel="noopener">Agent Skills</a> format, and several repositories here also install into Cursor, Codex and other coding agents.'),
    ("Can you build my website using these skills?",
     'Yes. I use Claude and skills like these every day to design, build and audit sites. See <a href="/hire-react-nextjs-developer/">React &amp; Next.js development</a> or <a href="/seo-aeo-services/">SEO &amp; AEO services</a>.'),
]


def all_skills():
    return [x for c in CATEGORIES for x in c[3]]
