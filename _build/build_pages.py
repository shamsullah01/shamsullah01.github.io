"""Generate project case-study pages and service pages for shamsullahbaig.valour.ai.

Run from the repo root:   python _build/build_pages.py
Edit the PROJECTS / SERVICES data below, re-run, commit and push.
GitHub Pages (Jekyll) ignores folders starting with "_", so this script is not published.
"""
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from html import escape, unescape

SITE = "https://shamsullahbaig.valour.ai"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = date.today().isoformat()
NOW = datetime.now(timezone(timedelta(hours=5))).replace(microsecond=0).isoformat()  # Google wants full datetime with timezone (PKT)
PERSON_ID = f"{SITE}/#person"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blog_posts import POSTS  # noqa: E402
from blog_images import PHOTOS  # noqa: E402
import blog_diagrams  # noqa: E402
from service_extra import EXTRA  # noqa: E402
from guides import GUIDES  # noqa: E402
import claude_skills as CS  # noqa: E402
import skill_covers  # noqa: E402
EMAIL = "shamsullahbaig999@gmail.com"
WHATSAPP = "https://wa.me/923179292371"
LINKEDIN = "https://www.linkedin.com/in/shams-ullah-baig-8312a018b/"
GITHUB = "https://github.com/shamsullah01"
X_URL = "https://x.com/Shamsullah999"
INSTAGRAM = "https://www.instagram.com/shams_ullah01/"

# --------------------------------------------------------------------------------------
# Projects. Keep claims factual: only what the CV states or the live site shows.
# --------------------------------------------------------------------------------------
PROJECTS = [
    {
        "slug": "levelupskills-ai-learning-platform",
        "name": "LevelUpSkills.io",
        "short": "LevelUp",
        "kind": "AI-powered learning platform with Android & iOS apps",
        "tag": "EdTech + Mobile",
        "shot": "levelup",
        "url": "https://levelupskills.io/",
        "c": ("#0f5132", "#03140c"),
        "title": "LevelUpSkills.io: AI Learning Platform + Apps | Case Study",
        "desc": "Case study: LevelUpSkills.io, an AI-powered, SFIA-aligned skills platform and LMS for training institutes, with Android and iOS apps live in the stores.",
        "lead": "An AI-powered learning platform that maps learners' skills to real industry roles using SFIA, the global framework for IT skills, with skill tracks, roadmaps and bootcamps, an LMS for training institutes, and apps for Android and iOS.",
        "client": "LevelUpSkills.io (via uExel)",
        "role": "Developer: web platform and Android & iOS apps",
        "industry": "Education / EdTech",
        "stack": ["React", "Android app", "iOS app", "AI personalization", "REST APIs", "LMS"],
        "overview": [
            "LevelUpSkills.io prepares learners for real jobs. It is built on SFIA (Skills Framework for the Information Age), so a learner's skills are assessed, placed at a level and matched to industry roles, and the platform suggests AI-personalized learning paths, skill tracks, roadmaps, bootcamps and sponsored courses.",
            "For training providers it is a white-label LMS covering student registration, cohorts, payments with instalments and refunds, progress dashboards and automated certificates with verification links. Partner institutions listed on the site include SDA Technology Hub, uExel, uConnect and NorthNext. I worked on the platform as part of the uExel team and launched its Android and iOS apps.",
        ],
        "built": [
            "Work on the React web platform at levelupskills.io",
            "The LevelUp Android and iOS apps, launched on Google Play and the App Store",
            "The platform's learning experience on mobile, so learners can follow their tracks and courses on their phones",
        ],
        "features": [
            "Free SFIA-aligned skills assessment",
            "Skills mapped to levels and industry roles, with a role-match score",
            "Skill tracks, roadmaps, bootcamps, learning paths and sponsored courses",
            "White-label LMS for institutes: registration, payments, progress tracking and certificates",
            "Certificate verification links",
            "Android and iOS apps",
        ],
        "results": [
            "Web platform live at levelupskills.io",
            "Android and iOS apps live on Google Play and the App Store",
            "5 partner institutes listed on the platform",
        ],
    },
    {
        "slug": "ismaili-books-digital-library",
        "name": "Ismaili Books",
        "short": "Ismaili Books",
        "kind": "Multilingual digital library",
        "tag": "Library",
        "shot": "ismailibooks",
        "url": "https://ismailibooks.org/",
        "c": ("#0b6b35", "#03140a"),
        "title": "Ismaili Books: Multilingual Digital Library | Case Study",
        "desc": "Case study: Ismaili Books, a free digital library of 314 books in 9 languages, with right-to-left scripts, search, authors, subjects and Q&A.",
        "lead": "A free online library of 314 books on Ismaili history, thought and literature in 9 languages, with search, author and subject pages, and a questions-and-answers section.",
        "client": "Ismaili Books (ismailibooks.org)",
        "role": "Developer: design, build and launch",
        "industry": "Publishing / Digital library",
        "stack": ["Custom code", "Multilingual (9 languages)", "Right-to-left (RTL) layout", "Search", "Technical SEO"],
        "overview": [
            "Ismaili Books makes 314 books free to read and download in Urdu, English, Persian, Gujarati, Burushaski, Arabic, French, Swedish and Tajik. Readers browse by language, author or subject, search the whole collection, and read answers to common questions drawn from the Qur'an and the books in the library.",
            "The main challenge is language. The site mixes right-to-left scripts (Urdu, Persian, Arabic and Burushaski) with Gujarati, Cyrillic Tajik and Latin text, and each is marked with the right language and direction so pages display correctly and search engines understand them.",
        ],
        "built": [
            "A custom-coded library website, launched live at ismailibooks.org",
            "A catalogue of 314 books with language, author and subject pages",
            "Search across titles and authors in several scripts",
            "Right-to-left layouts for Urdu, Persian, Arabic and Burushaski, with correct language tags",
            "A questions section with answers on topics such as Imamat, beliefs, practice and history",
            "Free reading and download for every book",
        ],
        "features": [
            "314 books in 9 languages, including 120 in Urdu and 98 in English",
            "Browse by language, author or subject",
            "Multi-script search",
            "Questions and answers by topic",
            "Recently added books on the homepage",
        ],
        "results": [
            "Live at ismailibooks.org",
            "314 books in 9 languages, free to read and download",
        ],
    },
    {
        "slug": "exploria-pakistan-tour-operator-website",
        "reading": ["ai-agents-for-tour-operators", "wordpress-vs-custom-website-tour-operators"],
        "name": "Exploria.pk",
        "short": "Exploria",
        "kind": "Tour operator website with AI agents",
        "tag": "Travel + AI",
        "shot": "exploria",
        "url": "https://www.exploria.pk/",
        "c": ("#164a6b", "#041019"),
        "title": "Exploria.pk: WordPress to Custom Next.js + AI | Case Study",
        "desc": "Case study: Exploria.pk, a Pakistan tour operator moved from WordPress to a fast custom Next.js site, with AI agents being added for traveller enquiries.",
        "lead": "A Pakistan tour operator's website rebuilt from WordPress as a fast, custom-coded site: about 100 tours, treks and day trips, group departures with dates and prices, and travel guides, with AI agents now being added to answer travellers.",
        "client": "Exploria.pk (Islamabad and Hunza tour operator)",
        "role": "Full-stack developer: WordPress-to-custom rebuild and AI agents",
        "industry": "Travel / Tourism",
        "stack": ["Next.js", "React", "Custom code (no WordPress)", "Technical SEO", "AI Agents", "LLMs"],
        "overview": [
            "Exploria.pk is a locally owned tour operator, running since 2016 with offices in Islamabad and Hunza. It runs private tours, treks, pilgrimages and fixed-date group departures across Gilgit-Baltistan, Khyber Pakhtunkhwa, Punjab and Kashmir.",
            "The old WordPress site was replaced with a custom-coded Next.js website that I built and took live. It has no theme or plugin stack to maintain, loads fast and is easy for search engines and AI assistants to read. I am now adding AI agents so travellers get answers about trips, seasons and visas at any hour.",
        ],
        "built": [
            "A custom Next.js website replacing the old WordPress site, launched live at exploria.pk",
            "A trip catalogue of about 100 journeys across treks and hiking, mountain valleys, culture and heritage, pilgrimage and day tours",
            "A trip finder that filters journeys by style, season and length",
            "A group departures calendar with dates, durations, prices and booking status",
            "Destination pages and travel guides, such as when to visit Hunza and Pakistan tourist visas",
            "WhatsApp and contact enquiry paths on every page, plus an llms.txt guide for AI assistants",
            "AI agents (in progress) to answer traveller questions and capture trip enquiries around the clock",
        ],
        "features": [
            "About 100 tours, treks and day trips in one browsable catalogue",
            "Group departures by month with prices and booking status",
            "Seasonal destination guides for Gilgit-Baltistan, KPK, Punjab and Kashmir",
            "One-tap WhatsApp enquiries to a local trip planner",
            "SEO-ready structure that search engines and AI assistants can read",
        ],
        "results": [
            "Moved off WordPress onto custom code, now live at exploria.pk",
            "AI agents being added so traveller questions are answered 24/7",
        ],
    },
    {
        "slug": "agentra-ai-agents",
        "name": "Agentra by Valour AI",
        "short": "Agentra",
        "kind": "AI agent platform",
        "tag": "AI",
        "shot": "agentra",
        "url": "https://agents.valour.ai/",
        "c": ("#16365f", "#05101d"),
        "title": "Agentra AI Business Agents | AI Engineer Case Study",
        "desc": "Case study: Agentra by Valour AI, custom AI agents trained on a business's own documents to answer customers, qualify leads and book appointments 24/7.",
        "lead": "Custom AI agents that learn a business's own documents and handle customer conversations around the clock: answering questions, screening prospects and booking appointments straight into the calendar.",
        "client": "ValourAI (international client)",
        "role": "Developer, ValourAI team",
        "industry": "AI / SaaS",
        "stack": ["AI Agents", "LLMs", "React", "TypeScript", "Node.js", "NestJS", "REST APIs"],
        "overview": [
            "Agentra builds an AI agent for a business, trained on its own material: price lists, opening hours, policies and FAQs. The agent works 24/7 across channels, so small businesses such as clinics and service providers stop missing enquiries outside office hours.",
            "I worked on Agentra as part of the remote ValourAI team, collaborating with international stakeholders through code reviews, async standups and agile sprints.",
        ],
        "built": [
            "Interfaces for setting up and previewing a business's AI agent, built in React",
            "Conversation flows for the agent's core jobs: answering questions, capturing leads and booking appointments",
            "API work connecting the front end to the agent and booking back end",
            "Responsive, fast-loading pages for the product and marketing site",
        ],
        "features": [
            "AI agent trained on the business's own documents",
            "Appointment booking directly into the calendar",
            "Answers about services, hours, insurance and location",
            "Lead capture so no enquiry is missed, 24/7",
        ],
        "results": [
            "Live product serving businesses at agents.valour.ai",
            "Agents answer and book without staff involvement, around the clock",
        ],
    },
    {
        "slug": "dts-gilgit-baltistan-tourism-portal",
        "reading": ["ai-agents-for-tour-operators", "wordpress-vs-custom-website-tour-operators"],
        "name": "DTS Gilgit-Baltistan Tourism Portal",
        "short": "DTS GB",
        "kind": "Government licensing portal",
        "tag": "GovTech",
        "shot": "dts",
        "url": "https://app.dtsgb.gog.pk/",
        "c": ("#1d4d2c", "#04110a"),
        "title": "DTS Gilgit-Baltistan Tourism Portal | Full-Stack Case Study",
        "desc": "Case study: the Gilgit-Baltistan government portal for tourism licensing, with online payments, renewals, digital certificates and mountaineering permits.",
        "lead": "A government portal that moves tourism licensing in Gilgit-Baltistan online: tour operators, hotels, camping sites and tourist guides register, pay, renew and receive official certificates in one place.",
        "client": "Government of Gilgit-Baltistan (via uExel)",
        "role": "Front-end owner (React)",
        "industry": "Government / Tourism",
        "stack": ["React", "TypeScript", "NestJS", "REST APIs", "Online Payments", "AWS"],
        "overview": [
            "DTS is the Gilgit-Baltistan portal for tourism licensing. It replaces paper-based applications with an online system for every licence type the department issues, plus permits for mountaineering and trekking in restricted areas.",
            "I owned the React front end of this production system for a public-sector user base, working within the uExel team that also delivered PROMIS, IMS and UXL POS.",
        ],
        "built": [
            "The React front end: sign-in, account creation and applicant dashboards",
            "Application flows for each licence type: tour operators, hotels and camping sites, and tourist guides",
            "Registration, renewal and status tracking screens",
            "Integration with the NestJS back end and the online payment step",
        ],
        "features": [
            "Licensing for tour operators, hotels/camping sites and tourist guides",
            "Streamlined online registration with renewal reminders",
            "Secure online payments with multiple options",
            "Official digital certificates and credentials",
            "Mountaineering permits (peaks above 6,000 m) and trekking permits for restricted zones",
        ],
        "results": [
            "Production government system in daily use",
            "Licensing processed online in 3 to 14 days, with licences valid for a renewable year",
        ],
    },
    {
        "slug": "promis-product-management-system",
        "name": "PROMIS",
        "short": "PROMIS",
        "kind": "Product management information system",
        "tag": "HealthTech",
        "shot": "promis",
        "url": "https://promis.precipiodx.com/",
        "c": ("#0f4c5c", "#04121a"),
        "title": "PROMIS Healthcare Product Management System | Case Study",
        "desc": "Case study: PROMIS, a React and NestJS product management system for a diagnostics company, covering products, orders and clinical data workflows.",
        "lead": "A one-stop Product Management Information System for a diagnostics company, used to manage products, access order details and run clinical data workflows.",
        "client": "Precipio Diagnostics (via uExel)",
        "role": "Full-stack developer, module owner",
        "industry": "Healthcare / Diagnostics",
        "stack": ["React", "TypeScript", "NestJS", "Node.js", "REST APIs", "SQL"],
        "overview": [
            "PROMIS gives a diagnostics company one system for its product catalogue, orders and the clinical data that flows around them.",
            "I had full ownership of modules covering clinical data workflows, from the NestJS API to the React screens.",
        ],
        "built": [
            "End-to-end modules for clinical data workflows: data model, NestJS APIs and React UI",
            "Product and order management screens",
            "Authenticated dashboard with role-appropriate views",
            "Reusable UI components shared across modules",
        ],
        "features": [
            "Product management in one place",
            "Order details and status for each customer",
            "Clinical data workflows owned end to end",
            "Secure sign-in with remember-me and password recovery",
        ],
        "results": [
            "Live production system for a healthcare client",
            "Full module ownership, from database to UI",
        ],
    },
    {
        "slug": "ims-ai-enterprise-platform",
        "name": "IMS for USS Group",
        "short": "IMS",
        "kind": "Incident management platform for security teams",
        "tag": "Security + AI",
        "shot": None,
        "url": "https://ims.ussgroup.pk/",
        "c": ("#3a2a66", "#0a0716"),
        "title": "IMS: AI Incident Management for USS Group | Case Study",
        "desc": "Case study: IMS, incident management for security teams, live at USS Group Pakistan: live incident map, AI-drafted advisories and a one-tap SOS app.",
        "lead": "An incident management system for security teams, live with USS Group Pakistan: incidents on a live map, alerts and advisories, response coordination and a one-tap SOS app, with AI that classifies incidents and drafts advisories.",
        "client": "USS Group Pakistan (via uExel)",
        "role": "Full-stack developer, AI integration",
        "industry": "Security services",
        "stack": ["React", "NestJS", "Node.js", "AI Data Processing", "REST APIs", "AWS"],
        "overview": [
            "IMS is uExel's incident management product for security teams, and it is live with USS Group Pakistan, a security services company. Incidents are logged on a live map by location, type and severity, so the team can see what is happening and where.",
            "From there, advisories go out to clients and field teams, the response is coordinated in the same system, and people in the field can call for help with a one-tap SOS that sends their location. AI helps classify incidents, spot patterns and draft advisories.",
            "I worked on IMS as part of the uExel team, building features across the React front end and NestJS back end, including the AI data processing that turns incoming information into structured records so staff no longer type it in by hand.",
        ],
        "built": [
            "AI-assisted data processing that turns incoming information into structured records",
            "React dashboards and data-entry screens",
            "NestJS APIs and database models behind them",
            "Deployment on AWS",
        ],
        "features": [
            "Live incident map by location, type and severity",
            "Alerts and advisories sent to clients and field teams",
            "AI that helps classify incidents, spot patterns and draft advisories",
            "Response coordination",
            "One-tap SOS app that shares location",
        ],
        "results": [
            "Live with USS Group Pakistan",
            "Manual data entry reduced by about 30%",
        ],
    },
    {
        "slug": "uxl-pos-point-of-sale",
        "name": "UXL POS",
        "short": "UXL POS",
        "kind": "Multi-tenant point-of-sale SaaS",
        "tag": "SaaS",
        "shot": "pos",
        "url": "https://app.uxlpos.com/",
        "c": ("#5c1f2a", "#14050a"),
        "title": "UXL POS: Multi-Tenant Point-of-Sale System | Case Study",
        "desc": "Case study: UXL POS, a multi-tenant point-of-sale SaaS built with React and NestJS: real-time sales, inventory, invoicing and online payments.",
        "lead": "A multi-tenant point-of-sale system where each business gets its own space for sales, inventory and invoices, updated in real time.",
        "client": "uExel (SaaS product)",
        "role": "Full-stack developer",
        "industry": "Retail / SaaS",
        "stack": ["React", "NestJS", "Node.js", "MySQL", "Payment Gateway", "AWS"],
        "overview": [
            "UXL POS is a SaaS point-of-sale product. Many businesses run on one platform, each with its own isolated data, staff and settings.",
            "I worked across the stack on transactions, inventory and invoicing. The uExel team also integrated a third-party payment gateway, which cut manual billing overhead by about 40%.",
        ],
        "built": [
            "Multi-tenant architecture so each business's data stays separate",
            "Real-time sales transactions and stock updates",
            "Inventory management and invoicing",
            "Payment-gateway integration for online transactions",
        ],
        "features": [
            "Separate workspace per business (multi-tenant)",
            "Real-time transactions and inventory",
            "Invoice generation",
            "Online payments",
        ],
        "results": [
            "Live SaaS product at app.uxlpos.com",
            "Payment-gateway integration cut manual billing overhead by about 40% (uExel)",
            "Hosted on AWS with 99%+ uptime",
        ],
    },
    {
        "slug": "elham-asia-tour-operator-website",
        "reading": ["ai-agents-for-tour-operators", "wordpress-vs-custom-website-tour-operators"],
        "name": "Elham Asia",
        "short": "Elham Asia",
        "kind": "Tour operator website",
        "tag": "Travel",
        "shot": "elham",
        "url": "https://www.elhamasia.com/",
        "c": ("#5b3d10", "#140c03"),
        "title": "Elham Asia: Pakistan Tour Operator Website Case Study",
        "desc": "See how the Elham Asia website presents K2 Base Camp treks, expeditions and Pakistan tours, and guides visitors to a WhatsApp enquiry. By its developer.",
        "lead": "The website for a licensed Islamabad tour operator that runs guided holidays, treks and expeditions across Pakistan and Asia.",
        "client": "Elham Asia",
        "role": "Web developer",
        "industry": "Travel / Tourism",
        "stack": ["Web Development", "Responsive UI", "UI/UX", "SEO"],
        "overview": [
            "Elham Asia has run guided holidays, treks and expeditions since 2020: K2 Base Camp and Gondogoro La treks, expeditions up to 8,000-metre peaks, festival tours, bike tours and corporate retreats.",
            "The site has to show a large catalogue of trips clearly on any device and turn visitors into enquiries.",
        ],
        "built": [
            "Responsive pages for destinations, tours, treks and expeditions",
            "Clear navigation across a large trip catalogue",
            "Enquiry paths such as WhatsApp and tour customisation",
            "Performance and on-page SEO for travel searches",
        ],
        "features": [
            "Destinations, tours, trekking, expeditions and corporate retreats",
            "Customise-your-trip option",
            "Blog, dark mode and quick WhatsApp contact",
        ],
        "results": [
            "Live website for a licensed tour operator",
        ],
    },
    {
        "slug": "evraah-ev-charger-locator",
        "name": "EVRAAH",
        "short": "EVRAAH",
        "kind": "EV charger locator & route planner",
        "tag": "Personal product",
        "shot": "evraah",
        "url": "https://evraah.com/",
        "c": ("#123e66", "#03070d"),
        "title": "EVRAAH: EV Charger Map & Route Planner for Pakistan",
        "desc": "EVRAAH maps 69 EV charging stations in 12 Pakistani cities and plans charging stops for your car. See what it does and how its founder built it.",
        "lead": "My own product: Pakistan's EV charger locator and route planner. Drivers find compatible public charging stations, compare networks and plan charging stops before they set off.",
        "client": "Personal project",
        "role": "Founder & full-stack developer",
        "industry": "Mobility / EV",
        "stack": ["Full-Stack", "React", "Node.js", "Maps", "Route Planning"],
        "overview": [
            "Electric cars are new in Pakistan and public chargers are spread across different networks. EVRAAH brings them into one map and adds a route planner that accounts for the car and its battery.",
            "I designed and built it end to end, from data collection and the station database to the map, route planner and UI.",
        ],
        "built": [
            "Charger map of stations across Pakistan, tracked by hand",
            "Route planner that takes origin, destination, EV model, battery level and connector type",
            "Filters by network, city and connector (for example CCS2)",
            "Responsive web app, with Android and iOS apps on the way",
        ],
        "features": [
            "69 stations, 6 networks, 12 cities, 3 provinces",
            "Route planning by EV model, battery and connector",
            "Network comparison",
            "City guides",
        ],
        "results": [
            "Live at evraah.com",
            "Covers 69 stations across 12 cities",
        ],
    },
]

# --------------------------------------------------------------------------------------
# Service pages
# --------------------------------------------------------------------------------------
SERVICES = [
    {
        "slug": "hire-full-stack-developer",
        "nav": "Full-Stack",
        "name": "Full-Stack Web Development",
        "title": "Hire a Remote Full-Stack Developer in Pakistan | Shams Baig",
        "desc": "Hire full-stack developer Shams Ullah Baig (Islamabad, Pakistan) for React, Node.js and NestJS web apps, SaaS, APIs and dashboards. Remote or freelance.",
        "eyebrow": "Service · Full-Stack Developer",
        "h1": "Hire a Full-Stack Developer in Pakistan",
        "lead": "I build complete web applications end to end, from database and API to a fast React front end and cloud deployment. 3+ years shipping production systems for government, healthcare, SaaS and retail clients. Available remotely worldwide.",
        "offer_title": "What I build",
        "offer": [
            ("SaaS & multi-tenant platforms", "Products where many customers share one platform with separate data, like UXL POS."),
            ("Business systems & dashboards", "Admin panels, internal tools and data-heavy dashboards, like PROMIS and IMS."),
            ("Government & enterprise portals", "Secure portals with applications, approvals and payments, like the DTS Gilgit-Baltistan portal."),
            ("REST APIs & integrations", "NestJS/Express APIs, JWT authentication, third-party APIs and payment gateways."),
            ("Websites that convert", "Fast, responsive, SEO-ready sites, like Exploria.pk (moved from WordPress to custom Next.js) and Elham Asia."),
            ("Performance & security fixes", "Speeding up and hardening existing React/Node apps."),
        ],
        "stack": ["React", "Next.js", "TypeScript", "JavaScript", "Node.js", "NestJS", "Express", "Python", "MongoDB", "PostgreSQL", "MySQL", "REST APIs", "JWT", "AWS (EC2, S3)", "Azure", "Docker", "Git & CI/CD"],
        "process": [
            ("Discover", "A short call to understand the goal, users and must-haves. You get a clear scope and estimate."),
            ("Design the system", "Data model, API plan and screens agreed before code, so there are no surprises."),
            ("Build in sprints", "Working software every week or two, with demos, code on GitHub and async updates."),
            ("Launch & support", "Deployment on AWS or your host, handover docs and support after launch."),
        ],
        "projects": ["uxl-pos-point-of-sale", "promis-product-management-system", "dts-gilgit-baltistan-tourism-portal", "ims-ai-enterprise-platform"],
        "faq": [
            ("How much experience do you have as a full-stack developer?", "Over 3 years of professional full-stack work: at uExel Solutions (Pvt.) Ltd. (DTS, PROMIS, IMS and UXL POS), at ValourAI for an international client, and at Execudea. I hold a B.S. in Computer Science from SZABIST University, Islamabad."),
            ("Which stack do you use?", "Mainly React and TypeScript on the front end, Node.js with NestJS or Express on the back end, MongoDB or MySQL for data, and AWS for hosting. I pick what fits the project rather than forcing one stack."),
            ("Do you work remotely with clients outside Pakistan?", "Yes. I have worked remotely with an international client across time zones, using code reviews, async standups and agile sprints. I'm available for remote, freelance and full-time roles."),
            ("Can I hire you as a dedicated developer?", "Yes. I work as a dedicated remote developer on a monthly basis, joining your sprints, code reviews and standups, or on a fixed-scope project. See <a href=\"/custom-web-application-development/\">custom web application and SaaS development</a>."),
            ("Can you take over or improve an existing app?", "Yes. I regularly debug, refactor and speed up existing React and Node.js codebases, fix cross-browser issues and harden security."),
            ("Can you also add AI features?", f"Yes. I'm also an AI engineer and can add AI agents, chatbots or AI data processing to the same product. See <a href=\"/ai-agent-development/\">AI agent development</a>."),
            ("How much does it cost to hire a full-stack developer?", "It depends on the size of the project. After a short free call I give you a fixed quote for a defined scope, or a monthly or hourly rate for ongoing work, so you know the cost before any code is written."),
            ("How long does it take to build a web application?", "A simple website usually takes one to two weeks. A custom web application with logins, dashboards and payments usually takes one to three months, delivered in working pieces every week or two so you see progress early."),
            ("What should I check before hiring a web developer?", "Look at live projects they have actually built, ask who owns the code and hosting accounts, agree the scope and price in writing, and make sure you get regular demos. All my projects are live and listed on this site, and you own the code and accounts."),
            ("How do I start?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a> with a short description of what you need, and I'll reply with next steps."),
        ],
        "service_type": "Full-stack web development",
    },
    {
        "slug": "web-developer-islamabad",
        "nav": "Islamabad",
        "name": "Web Developer in Islamabad & Rawalpindi",
        "title": "Web Developer in Islamabad & Rawalpindi | Shams Ullah Baig",
        "desc": "Web developer in Islamabad and Rawalpindi building websites, web apps, online portals and POS systems for local businesses with React, Node.js and NestJS.",
        "eyebrow": "Service · Islamabad & Rawalpindi",
        "h1": "Web Developer in Islamabad & Rawalpindi",
        "lead": "I'm a freelance web developer based in Islamabad. I build websites and web applications for businesses in Islamabad and Rawalpindi, and I'm happy to meet in person to plan your project.",
        "offer_title": "What I build for local businesses",
        "offer": [
            ("Business websites", "Fast, mobile-friendly websites that show up on Google, like the Elham Asia tour operator site."),
            ("Custom web applications", "Booking systems, customer portals and admin dashboards built around how your business works."),
            ("Point-of-sale & inventory", "Sales, stock and invoicing for shops and multi-branch businesses, like UXL POS."),
            ("Online payments", "Payment gateway integration so customers can pay online."),
            ("AI chatbots", "A chatbot on your website that answers customer questions 24/7."),
            ("Fixes & improvements", "Speeding up, fixing or redesigning an existing website or app."),
        ],
        "stack": ["React", "Next.js", "Node.js", "NestJS", "TypeScript", "MongoDB", "MySQL", "PostgreSQL", "AWS", "Payment gateways"],
        "process": [
            ("Meet", "A call or an in-person meeting in Islamabad or Rawalpindi to understand what you need."),
            ("Quote", "A clear scope, timeline and fixed price before work starts."),
            ("Build", "Regular demos so you can see and test the site as it is built."),
            ("Launch", "Hosting, domain and Google setup, plus support after launch."),
        ],
        "projects": ["exploria-pakistan-tour-operator-website", "elham-asia-tour-operator-website", "uxl-pos-point-of-sale", "dts-gilgit-baltistan-tourism-portal"],
        "faq": [
            ("Are you based in Islamabad?", "Yes. I live and work in Islamabad, Pakistan, and work with businesses across Islamabad and Rawalpindi. I can meet in person when it helps."),
            ("How much does a website cost in Islamabad?", "It depends on what the site needs to do. A simple business website costs much less than a custom web app with logins and payments. Tell me what you need and I'll give you a fixed quote after a short free call."),
            ("How long does it take to make a website?", "A simple business website usually takes one to two weeks. Larger web applications usually take one to three months."),
            ("Will my website show on Google?", "Yes. I build sites to be fast and search-friendly, set up Google Search Console and submit your sitemap, so Google can find and index your pages."),
            ("Do you also work with clients outside Islamabad?", "Yes. I work remotely with clients anywhere in Pakistan and abroad."),
            ("How do I contact you?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a> at +92 317 929 2371."),
        ],
        "service_type": "Website and web application development",
    },
    {
        "slug": "custom-web-application-development",
        "nav": "Web Apps",
        "name": "Custom Web Application & SaaS Development",
        "title": "Custom Web Application & SaaS Development | Shams Ullah Baig",
        "desc": "Custom web application and SaaS development services: dashboards, portals, multi-tenant SaaS and APIs in React, Next.js, Node.js and NestJS.",
        "eyebrow": "Service · Web Apps & SaaS",
        "h1": "Custom Web Application & SaaS Development Services",
        "lead": "I design and build custom web applications and SaaS products end to end: the database, the Node.js or NestJS API, the React or Next.js front end and the cloud deployment. I have shipped a multi-tenant POS SaaS, an AI-integrated enterprise platform, a product management system for a diagnostics company and a government licensing portal.",
        "offer_title": "What I build",
        "offer": [
            ("SaaS products", "Multi-tenant platforms with sign-up, subscriptions, roles and separate data per customer, like UXL POS."),
            ("Custom business software", "Internal systems built around how your team works: orders, inventory, approvals and reporting, like PROMIS and IMS."),
            ("Customer & partner portals", "Secure portals where customers apply, pay, upload documents and track status, like the DTS Gilgit-Baltistan portal."),
            ("Dashboards & admin panels", "Real-time dashboards, data tables, exports and role-based admin tools."),
            ("APIs & integrations", "Node.js and NestJS REST APIs, payment gateways, third-party APIs and webhooks."),
            ("AI inside your app", "AI data processing, search, summaries and agents added to the same product. See AI agent development."),
            ("Rescue & modernize", "Taking over, fixing and speeding up an existing web app, or moving it off an old stack."),
        ],
        "stack": ["React", "Next.js", "TypeScript", "Node.js", "NestJS", "Express", "PostgreSQL", "MySQL", "MongoDB", "REST APIs", "JWT", "Stripe & payment gateways", "AWS", "Azure", "Docker", "Git & CI/CD"],
        "process": [
            ("Scope", "A short call, then a written scope: users, core features, data and integrations, with a fixed quote."),
            ("Design the system", "Data model, API plan and key screens agreed before code, so the product can grow without a rewrite."),
            ("Build in sprints", "Working software every week or two that you can log into and test, with code in your own GitHub."),
            ("Launch & grow", "Deployment on AWS or your cloud, monitoring, handover docs and ongoing features after launch."),
        ],
        "projects": ["uxl-pos-point-of-sale", "ims-ai-enterprise-platform", "promis-product-management-system", "dts-gilgit-baltistan-tourism-portal"],
        "faq": [
            ("What is custom web application development?", "Building web software designed around your business, such as a portal, dashboard, booking system or SaaS product, instead of adapting an off-the-shelf tool. You own the code and it does exactly what your workflow needs."),
            ("Do you offer SaaS development services?", "Yes. I build SaaS products end to end, including multi-tenant data, sign-up and roles, subscriptions and payments, admin dashboards and cloud deployment. UXL POS is a multi-tenant SaaS I built with React and NestJS."),
            ("Custom software or an off-the-shelf tool: which should I choose?", "Use an off-the-shelf tool when it fits your process with small changes. Build custom software when your process is your advantage, when you are paying for many tools that do not talk to each other, or when you are building a product to sell."),
            ("Which industries have you built web apps for?", "Diagnostics and healthcare (PROMIS for Precipio Diagnostics), security services (IMS, incident management for USS Group), retail (UXL POS), government (the DTS tourism licensing portal), tourism, education and AI products."),
            ("How much does a custom web application cost?", "It depends on the number of user types, features and integrations. After a short free call I give a fixed quote for a defined first version, so you know the cost before any code is written."),
            ("How long does it take to build a web app or SaaS MVP?", "A focused first version (MVP) usually takes six to twelve weeks. It is delivered in working pieces every week or two, so you can show it to users early."),
            ("Who owns the code?", "You do. The code lives in your GitHub, and the hosting, domain and third-party accounts are in your name."),
            ("Can I hire you as a dedicated developer for my product?", "Yes. Besides fixed-scope projects, I work as a dedicated remote developer on a monthly basis, joining your sprints, code reviews and standups."),
            ("How do I start?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a> with what your app should do, and I'll reply with next steps."),
        ],
        "service_type": "Custom web application and SaaS development",
    },
    {
        "slug": "hire-react-nextjs-developer",
        "nav": "React",
        "name": "React, Next.js & Node.js Development",
        "title": "Hire a React & Next.js Developer (MERN) | Shams Ullah Baig",
        "desc": "Hire Shams Ullah Baig, a React, Next.js and Node.js developer with 3+ years of production experience: MERN, NestJS, TypeScript, AWS. Remote or freelance.",
        "eyebrow": "Service · React & Node.js Developer",
        "h1": "Hire a React & Next.js Developer",
        "lead": "I build fast, maintainable front ends in React, Next.js and TypeScript, backed by Node.js and NestJS APIs. 3+ years of production work on government, healthcare, SaaS and retail platforms.",
        "offer_title": "What I can do for your team",
        "offer": [
            ("React & Next.js front ends", "Responsive interfaces with reusable components, built in TypeScript."),
            ("Node.js & NestJS back ends", "REST APIs with authentication, validation and clean structure."),
            ("Full MERN stack", "MongoDB, Express, React and Node.js, from database design to deployment."),
            ("Join your existing team", "Pick up tickets in your codebase, follow your conventions and take part in code reviews."),
            ("Performance work", "Faster page loads and API responses, as on ValourAI where APIs got about 35% faster."),
            ("Migrations & refactors", "Moving older JavaScript code to TypeScript, React or Next.js step by step."),
        ],
        "stack": ["React", "Next.js", "TypeScript", "JavaScript", "Node.js", "NestJS", "Express", "MongoDB", "PostgreSQL", "MySQL", "REST APIs", "JWT", "Git", "AWS", "Docker"],
        "process": [
            ("Intro call", "We talk about your product, codebase and what you need from a developer."),
            ("Trial task", "If you like, I start with a small, paid task so you can judge my work."),
            ("Regular delivery", "Pull requests, demos and async updates that fit your team's process."),
            ("Long-term support", "Ongoing development, maintenance and on-call fixes."),
        ],
        "projects": ["promis-product-management-system", "uxl-pos-point-of-sale", "agentra-ai-agents", "dts-gilgit-baltistan-tourism-portal"],
        "faq": [
            ("How many years of React experience do you have?", "I have used React professionally for over 3 years, at Execudea, at ValourAI with an international client, and at uExel Solutions (Pvt.) Ltd. on the DTS, PROMIS, IMS and UXL POS platforms."),
            ("Are you a MERN stack developer?", "Yes. I work across the MERN stack (MongoDB, Express, React, Node.js), and I also use NestJS, Next.js, TypeScript, MySQL and PostgreSQL."),
            ("Do you offer Node.js development services?", "Yes. I build Node.js back ends with NestJS or Express: REST APIs, authentication, payments, real-time features and integrations, deployed on AWS or Azure."),
            ("Can you join our team remotely?", "Yes. I have worked in a remote team across time zones, using code reviews, async standups and agile sprints. I'm open to freelance, contract and full-time remote roles."),
            ("Do you write TypeScript?", "Yes. My recent React and NestJS work is written in TypeScript."),
            ("How do I hire you?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a>. You can also <a href=\"/assets/Shams_Ullah_Baig_CV.pdf\">download my CV</a>."),
        ],
        "service_type": "React, Next.js and Node.js development",
    },
    {
        "slug": "ai-agent-development",
        "nav": "AI Agents",
        "name": "AI Agent & Chatbot Development",
        "title": "AI Agent Development Services in Pakistan | Shams Ullah Baig",
        "desc": "AI agent development services by AI engineer Shams Ullah Baig: agentic AI, RAG and LLM agents (OpenAI, Claude, LangChain) that answer and book 24/7.",
        "eyebrow": "Service · AI Engineer",
        "h1": "AI Agent Development Services for Your Business",
        "lead": "I'm an AI engineer who builds AI agents trained on your own documents. They answer customers, qualify leads and book appointments 24/7, and they plug into the software you already run.",
        "offer_title": "What I build",
        "offer": [
            ("Customer-service AI agents", "Agents that answer questions about your services, prices, hours and policies, trained on your own documents."),
            ("Lead qualification & booking", "Agents that screen prospects and book appointments directly into your calendar, like Agentra."),
            ("AI chatbots for websites", "On-brand chat widgets that hand off to a human when needed."),
            ("RAG systems & document Q&A", "Retrieval-augmented generation with LangChain or LlamaIndex over vector databases (Pinecone, FAISS, Chroma), so answers come from your own data."),
            ("AI data processing", "Turning documents, forms and messages into structured data, which cut manual entry by about 30% on IMS."),
            ("AI inside your product", "LLM features added to an existing React/Node.js app: search, summaries, drafting and automation."),
            ("Workflow automation", "Connecting AI to your CRM, calendar, email and internal tools."),
        ],
        "stack": ["OpenAI", "Claude", "LangChain", "LlamaIndex", "RAG", "Pinecone", "FAISS", "Chroma", "AI Agents", "Prompt Engineering", "Python", "Node.js", "NestJS", "Next.js", "React", "TypeScript", "AWS", "Azure", "Docker"],
        "process": [
            ("Map the conversations", "We list the questions and tasks the agent should handle, and when it should hand over to a person."),
            ("Load your knowledge", "Your documents (price lists, hours, policies, FAQs) become the agent's source of truth."),
            ("Build & connect", "The agent is built and connected to your website, calendar and tools, then tested on real questions."),
            ("Launch & improve", "Go live, review conversations and keep improving answers over time."),
        ],
        "projects": ["agentra-ai-agents", "ims-ai-enterprise-platform", "evraah-ev-charger-locator"],
        "faq": [
            ("What are AI agent development services?", "Designing, building and running AI agents for a business: deciding what the agent should do, training it on your documents, connecting it to your tools such as calendar and CRM, testing it on real questions and improving it after launch."),
            ("Do you offer agentic AI development?", "Yes. I build agentic AI systems that plan multi-step tasks, call tools and APIs, and check their own results, with a person in the loop for anything risky. See <a href=\"/blog/types-of-ai-agents/\">types of AI agents</a>."),
            ("What does an AI engineer like you actually build?", "AI agents and chatbots that work on top of large language models, trained on a business's own information, plus the full-stack software around them: the chat interface, the API, integrations with calendars and CRMs, and deployment."),
            ("Do you build RAG systems with LangChain or LlamaIndex?", "Yes. I build retrieval-augmented generation (RAG) pipelines with LangChain or LlamaIndex, store embeddings in vector databases such as Pinecone, FAISS or Chroma, and use OpenAI or Claude models, so the AI answers from your own documents."),
            ("Can the AI agent book appointments?", "Yes. On Agentra by Valour AI, agents check availability and book appointments directly into the business's calendar, alongside answering questions and capturing leads."),
            ("Will the agent make things up?", "The agent is grounded in your own documents and set up to say it doesn't know, or hand off to a person, when a question is outside that material."),
            ("Can you add AI to software we already have?", "Yes. As a full-stack developer I can add AI features to an existing React/Node.js or NestJS application, for example AI data processing like the IMS platform, where it reduced manual entry by about 30%."),
            ("Do you work with clients outside Pakistan?", "Yes. I work remotely across time zones and am open to freelance, contract and full-time roles."),
            ("How much does it cost to build an AI agent or chatbot?", "It depends on how many tasks the agent handles and which systems it connects to. A chatbot that answers questions from your documents is the simplest; agents that book appointments or update your CRM take more work. You also pay the AI provider (such as OpenAI) per use, which is usually small. I give a fixed quote after a short free call."),
            ("How long does it take to build an AI chatbot?", "A chatbot that answers questions from your documents can often be live in one to two weeks. Agents with bookings and integrations usually take three to six weeks."),
            ("How do I start an AI project with you?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a> describing what you want the agent to do, and I'll suggest the simplest setup that works."),
        ],
        "service_type": "AI agent and chatbot development",
    },
    {
        "slug": "ai-chatbot-development",
        "nav": "Chatbots",
        "name": "AI Chatbot Development & ChatGPT Integration",
        "title": "AI Chatbot Development Services | Shams Ullah Baig",
        "desc": "AI chatbot development services: chatbots trained on your own documents, plus ChatGPT, OpenAI and Claude integration for your website or app.",
        "eyebrow": "Service · AI Chatbots",
        "h1": "AI Chatbot Development Services & ChatGPT Integration",
        "lead": "I build AI chatbots that answer your customers from your own documents, and I add ChatGPT-style features (OpenAI or Claude) to websites and apps you already have.",
        "offer_title": "What I build",
        "offer": [
            ("Website chatbot", "A chat widget on your site that answers questions about your services, prices and policies, day and night."),
            ("Chatbot trained on your documents", "Upload PDFs, FAQs and price lists; the bot answers only from them using RAG."),
            ("ChatGPT / OpenAI integration", "Add AI features to your own app with the OpenAI or Claude API: summaries, drafting, search and Q&A."),
            ("Internal knowledge assistant", "A private assistant that helps your team find answers in company documents."),
            ("Hand-off to a human", "The bot passes the chat to a person, or collects contact details, when it can't help."),
        ],
        "stack": ["OpenAI", "ChatGPT API", "Claude", "LangChain", "LlamaIndex", "RAG", "Pinecone", "FAISS", "Chroma", "Python", "Node.js", "React", "Next.js"],
        "process": [
            ("Pick the questions", "We list what customers ask most and what the bot should never answer."),
            ("Add your content", "Your documents become the bot's knowledge, kept up to date as they change."),
            ("Test on real questions", "We try the bot with real customer questions and fix weak answers before launch."),
            ("Launch & review", "Go live on your site or app and review conversations to keep improving it."),
        ],
        "projects": ["agentra-ai-agents", "ims-ai-enterprise-platform"],
        "faq": [
            ("Can you build a chatbot like ChatGPT for my business?", "Yes. I build chatbots on the same models behind ChatGPT (OpenAI) or on Claude, trained on your business's own information so the answers are about your services, not general knowledge."),
            ("Can you add ChatGPT to my existing website or app?", "Yes. I integrate the OpenAI or Claude API into existing websites and React, Node.js or NestJS applications."),
            ("Will the chatbot give wrong answers?", "The bot is set up to answer only from your documents and to say it doesn't know, or hand over to a person, when the answer isn't there."),
            ("How much does an AI chatbot cost?", "A chatbot that answers from your documents is the simplest and quickest to build. Cost grows with integrations such as bookings or CRM updates. AI usage fees are paid to the provider and are usually small. I give a fixed quote after a short free call."),
            ("Is my data safe?", "Your documents are used only to answer questions for your business. I use the providers' business APIs and can keep data in your own cloud account."),
            ("How do I get started?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a> with what you want the chatbot to do."),
        ],
        "service_type": "AI chatbot development",
    },
    {
        "slug": "tourism-website-development",
        "nav": "Tourism",
        "name": "Tourism Websites & AI Agents for Tour Operators",
        "title": "Tourism Website Development & AI Agents | Shams Ullah Baig",
        "desc": "Move your tour company off WordPress to a fast custom website, and add AI agents that answer travellers and capture bookings 24/7. Built Exploria.pk.",
        "eyebrow": "Service · Tourism & Travel",
        "h1": "Tourism Websites & AI Agents for Tour Operators",
        "lead": "Running a tour company on WordPress? I rebuild tourism websites as fast, custom-coded sites that rank on Google and turn visitors into enquiries, and I add AI agents that answer travellers' questions day and night. I did this for Exploria.pk, and I have built tourism sites and portals for Elham Asia and the Gilgit-Baltistan tourism department.",
        "offer_title": "What I build for tour operators",
        "offer": [
            ("WordPress to custom code", "Your site rebuilt in Next.js with no theme or plugin stack to update, patch or slow it down. Your pages, URLs and Google rankings are carried over."),
            ("Trip catalogue & trip finder", "Tours, treks and day trips with itineraries, prices and filters by style, season and length."),
            ("Group departures & enquiries", "Fixed-date departures with prices and booking status, plus WhatsApp and enquiry forms on every page."),
            ("AI travel agent", "An AI agent trained on your trips, prices, seasons and visa info that answers travellers 24/7 and passes warm leads to your team."),
            ("SEO & AI search", "Fast pages, structured data and llms.txt, so you show up on Google and in ChatGPT, Perplexity and Google's AI answers."),
            ("Travel guides & content", "Destination and season guides that bring in travellers searching what to do and when to go."),
        ],
        "stack": ["Next.js", "React", "Node.js", "NestJS", "TypeScript", "Technical SEO", "Schema.org", "AI Agents", "OpenAI", "Claude", "RAG", "WhatsApp", "AWS", "Vercel"],
        "process": [
            ("Audit your current site", "I review your WordPress site, its pages, rankings and enquiries, and list what to keep, fix and add."),
            ("Plan the new site", "Trip structure, pages and enquiry flow agreed first, with a redirect plan so no ranking or link is lost."),
            ("Build & move content", "The custom site is built and your trips, guides and images moved over, with demos as it takes shape."),
            ("Launch, then add AI", "Go live with redirects and Search Console checks, then add an AI agent trained on your trips."),
        ],
        "projects": ["exploria-pakistan-tour-operator-website", "elham-asia-tour-operator-website", "dts-gilgit-baltistan-tourism-portal", "agentra-ai-agents"],
        "faq": [
            ("Why move a tourism website from WordPress to custom code?", "WordPress tour sites usually depend on a heavy theme and many plugins that need constant updates, slow the site down and break. A custom-coded site loads faster, is more secure, has no plugin bills and is built around how your travellers actually search and book. Faster pages also help Google rankings and enquiries."),
            ("Will I lose my Google rankings if I leave WordPress?", "Not if the move is planned. I keep your best URLs, set 301 redirects for any that change, carry over titles and content, and check everything in Google Search Console after launch."),
            ("Can my team still add tours and change prices?", "Yes. I can add a simple admin panel or headless CMS so your team edits trips, dates, prices and guides without touching code."),
            ("What can an AI agent do for a tour company?", "It answers travellers' common questions about trips, prices, best seasons, visas and safety at any hour, recommends suitable tours, and collects names, dates and WhatsApp numbers so your team follows up with warm leads instead of missed messages."),
            ("Can you add an AI agent without rebuilding my whole site?", f"Yes. An AI agent or chatbot can be added to an existing WordPress or custom site. See <a href=\"/ai-chatbot-development/\">AI chatbot development</a>."),
            ("Which tourism projects have you built?", "Exploria.pk (WordPress to custom Next.js, with AI agents being added), the Elham Asia tour operator website, and the React front end of the Gilgit-Baltistan government tourism licensing portal (DTS)."),
            ("How much does a tour operator website cost?", "It depends on the number of trips, languages and features such as group departures, online payments or an AI agent. After a short free call I give you a fixed quote for a defined scope."),
            ("How long does a WordPress to custom migration take?", "A typical tour operator site takes about three to six weeks, depending on how many trips and guides need moving. Adding an AI agent usually takes one to two weeks more."),
            ("How do I start?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a> with your current website link and I'll reply with what I'd change."),
        ],
        "service_type": "Tourism website development",
    },
    {
        "slug": "mobile-app-development",
        "nav": "Mobile Apps",
        "name": "Android & iOS App Development",
        "title": "Custom Android & iOS App Development | Shams Ullah Baig",
        "desc": "iOS and Android app development services: custom cross-platform mobile apps with their back end, APIs and AI features, published to both app stores.",
        "eyebrow": "Service · Mobile Apps",
        "h1": "Android & iOS App Development",
        "lead": "I build mobile apps for Android and iOS together with the back end, APIs and web platform behind them, and take them all the way to Google Play and the App Store. I launched the LevelUp Android and iOS apps for LevelUpSkills.io, an AI-powered learning platform.",
        "offer_title": "What I build",
        "offer": [
            ("Custom iOS & Android apps", "One custom app on both platforms, so your users get the same experience on any phone."),
            ("App + web platform", "A mobile app that shares accounts, data and APIs with your website or web app, like LevelUp."),
            ("Back end & APIs", "Node.js and NestJS APIs, authentication, databases and cloud hosting behind the app."),
            ("AI features", "AI chat, recommendations and personalized content inside the app, using OpenAI or Claude."),
            ("Store publishing", "Google Play and App Store listings, builds, review submission and updates."),
            ("Maintenance & updates", "New features, OS updates and fixes after launch."),
        ],
        "stack": ["Android", "iOS", "Cross-platform apps", "React", "TypeScript", "Node.js", "NestJS", "REST APIs", "AWS", "Google Play Console", "App Store Connect", "OpenAI", "Claude"],
        "process": [
            ("Plan the app", "Who uses it, the core screens and what must work offline or in real time. You get a clear scope and estimate."),
            ("Design & prototype", "Screens and user flows agreed before code, tested on real phones."),
            ("Build in sprints", "Working builds you can install every week or two, plus the back end and APIs."),
            ("Launch & support", "Store listings, review submission, release and updates after launch."),
        ],
        "projects": ["levelupskills-ai-learning-platform", "agentra-ai-agents", "uxl-pos-point-of-sale"],
        "faq": [
            ("Do you build apps for both Android and iOS?", "Yes. I build apps for both platforms and publish them to Google Play and the App Store, as I did for LevelUpSkills.io."),
            ("Do you offer custom iOS app development services?", "Yes. I build custom iOS apps together with the Android version, the back end and the App Store listing, from first version to updates after launch."),
            ("Are you a mobile app development company?", "I'm an independent full-stack developer, so you work directly with the person building your app, its back end and its web platform, without agency layers. For larger projects I can bring in designers and testers."),
            ("Do you offer cross-platform app development services?", "Yes. I build cross-platform apps that share one codebase across Android and iOS, together with the APIs and web platform behind them."),
            ("Do I need separate Android and iOS apps?", "Usually not. A cross-platform app shares most of its code between Android and iOS, which saves time and cost and keeps both versions in step."),
            ("Can you build the back end and website too?", "Yes. As a full-stack developer I build the APIs, database, admin panel and web platform the app connects to, so one developer handles the whole product."),
            ("Can you add AI to a mobile app?", 'Yes: AI chat, recommendations, search and personalized learning or content. See <a href="/ai-agent-development/">AI agent development</a>.'),
            ("Do you publish the app to the stores?", "Yes. I prepare the builds, store listings and screenshots and handle review submissions for Google Play and the App Store. The developer accounts should be in your name."),
            ("How long does it take to build a mobile app?", "A focused first version usually takes about two to four months, depending on the number of screens, integrations and whether the back end already exists. It is delivered in working builds along the way."),
            ("How much does a mobile app cost?", "It depends on the features, integrations and whether a back end is needed. After a short free call I give you a fixed quote for a defined first version."),
            ("How do I start?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a> with what your app should do."),
        ],
        "service_type": "Mobile app development",
    },
    {
        "slug": "seo-aeo-services",
        "nav": "SEO & AEO",
        "name": "SEO & AEO: Rank on Google and in AI Answers",
        "title": "SEO & AEO Services in Islamabad, Pakistan | Shams Ullah Baig",
        "desc": "SEO and AEO services from Islamabad: SEO audits, technical fixes, schema and llms.txt so you rank on Google and get cited by ChatGPT and Google AI.",
        "eyebrow": "Service · SEO & AEO",
        "h1": "SEO & AEO: Rank on Google and in AI Answers",
        "lead": "People now find businesses two ways: on Google, and by asking AI assistants like ChatGPT, Perplexity, Claude and Google's AI Overviews. I do both. SEO gets your pages ranking on Google; AEO (answer engine optimization) makes your business the answer AI tools quote and recommend. As a developer, I fix the code, not just the keywords.",
        "offer_title": "What I do",
        "offer": [
            ("Technical SEO audit & fixes", "Titles, meta descriptions, headings, canonicals, redirects, sitemaps, robots.txt, Core Web Vitals and mobile issues, fixed in the code itself."),
            ("Structured data (schema)", "Organization, Person, Service, Product, FAQ, Breadcrumb and tour or local business markup, so Google and AI tools understand who you are and what you offer."),
            ("AEO for ChatGPT, Perplexity & AI Overviews", "Answer-first content, clear FAQs, llms.txt and AI-crawler access, so AI assistants can read, quote and recommend your business."),
            ("Search Console & indexing", "Google Search Console and Bing Webmaster setup, IndexNow, and fixing errors like 404s, duplicate canonicals and pages not indexed."),
            ("Content that answers questions", "Service pages, case studies and FAQs written around what your customers actually search and ask AI."),
            ("SEO-safe site migrations", "Moving from WordPress or to a new domain with 301 redirects and canonicals, so rankings carry over."),
        ],
        "stack": ["Technical SEO", "AEO", "GEO", "Schema.org / JSON-LD", "llms.txt", "Google Search Console", "Bing Webmaster Tools", "IndexNow", "Core Web Vitals", "Next.js", "React", "Cloudflare"],
        "process": [
            ("Audit", "I crawl your site and check Search Console, then list every issue by impact: what is stopping you ranking or being quoted by AI."),
            ("Fix the foundations", "Technical fixes, redirects, speed and structured data, done directly in your site's code."),
            ("Answer-first content", "Service pages and FAQs that answer real questions in a way Google snippets and AI assistants can quote."),
            ("Index & monitor", "Submit to Google and Bing, request indexing, fix new Search Console issues and track progress."),
        ],
        "projects": ["exploria-pakistan-tour-operator-website", "elham-asia-tour-operator-website", "evraah-ev-charger-locator", "agentra-ai-agents"],
        "faq": [
            ("What is AEO (answer engine optimization)?", "AEO is optimizing a website so AI answer engines such as ChatGPT, Perplexity, Claude, Gemini and Google AI Overviews can find, understand and quote it. It uses clear answer-first content, FAQs, structured data, llms.txt and open access for AI crawlers. It is also called GEO (generative engine optimization)."),
            ("Are you an SEO company in Islamabad?", "I'm an independent SEO specialist and web developer based in Islamabad, Pakistan, working with clients in Pakistan and abroad. Because I also build websites, I handle web design and SEO together and fix issues directly in the code."),
            ("Do you do SEO audits?", "Yes. An SEO audit is my first step: I check indexing, technical health, speed, content, schema, links and AI readiness, then fix the issues. See <a href=\"/blog/what-is-an-seo-audit/\">what an SEO audit covers</a>."),
            ("What is the difference between AEO, GEO and SEO?", "SEO ranks your pages in search results, AEO makes your content the direct answer, and GEO gets you cited in answers written by generative AI. AEO and GEO are nearly the same work and both build on SEO. See <a href=\"/blog/geo-vs-aeo-vs-seo/\">GEO vs AEO vs SEO</a>."),
            ("What is the difference between SEO and AEO?", "SEO aims to rank your pages in Google's list of results. AEO aims to make your business the answer an AI assistant gives or cites. They overlap: a fast, well-structured site with clear content helps both, so I work on them together."),
            ("How do I get my business recommended by ChatGPT?", "Make sure AI crawlers are allowed in robots.txt, publish clear pages that state who you are, what you do and where, add FAQs that answer real customer questions, add structured data and an llms.txt file, and be mentioned consistently on other sites. I set up all of the on-site parts."),
            ("Can you fix Google Search Console errors?", "Yes. I fix 404s, redirect chains, duplicate or wrong canonicals, pages crawled but not indexed, sitemap problems and Cloudflare-related issues, then validate the fixes in Search Console."),
            ("Do you do SEO for WordPress or only custom sites?", "Both. I can optimize an existing WordPress site, or move it to a faster custom-coded site, as I did for Exploria.pk, without losing rankings."),
            ("How long does SEO take to show results?", "Technical fixes are often picked up within days to weeks once pages are re-crawled. Ranking for competitive searches usually takes a few months and depends on your competition and content. Anyone who guarantees the number one spot is not being honest."),
            ("What does this portfolio show about your SEO work?", "This site itself: answer-first pages, FAQ and Person schema, llms.txt for AI assistants, IndexNow, and Search Console fixes. The Exploria.pk rebuild also shipped with an SEO-ready structure and an llms.txt guide for AI assistants."),
            ("How do I start?", f"Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or message me on <a href=\"{WHATSAPP}\">WhatsApp</a> with your website link, and I'll send you the top issues I find."),
        ],
        "service_type": "Search engine optimization and answer engine optimization",
    },
]

PROJ = {p["slug"]: p for p in PROJECTS}

for _s in SERVICES:  # merge long-form extras (sections, FAQs, reading list) from service_extra.py
    _e = EXTRA.get(_s["slug"], {})
    _s["sections"] = _e.get("sections", "")
    _s["reading"] = _e.get("reading", [])
    if _e.get("faq"):
        _s["faq"] = _s["faq"][:-1] + _e["faq"] + _s["faq"][-1:]


# --------------------------------------------------------------------------------------
# HTML helpers
# --------------------------------------------------------------------------------------
def head(title, desc, path, image, ld, og_type="website", image_alt="Shams Ullah Baig, Full-Stack Developer and AI Engineer"):
    url = f"{SITE}{path}"
    ld_json = json.dumps(ld, indent=2, ensure_ascii=False).replace("<", "\\u003c")  # no raw "<" inside <script>
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="author" content="Shams Ullah Baig">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#03070d">
<link rel="canonical" href="{url}">
<link rel="describedby" type="text/plain" title="LLM-friendly summary (llms.txt)" href="{SITE}/llms.txt">
<link rel="alternate" type="application/rss+xml" title="Shams Ullah Baig blog" href="{SITE}/feed.xml">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="Shams Ullah Baig">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:alt" content="{escape(image_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{escape(image_alt)}">
<meta name="twitter:site" content="@Shamsullah999">
<meta name="twitter:creator" content="@Shamsullah999">
<link rel="icon" href="/favicon.ico?v=3" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=3">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png?v=3">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=3">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/anton-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v=9">
<script type="application/ld+json">
{ld_json}
</script>
</head>
<body>
<!--email_off-->
"""


def topbar(active=""):
    def link(href, label, key):
        cls = ' class="active"' if key == active else ""
        return f'<li><a href="{href}"{cls}>{label}</a></li>'
    return f"""<nav class="nav" aria-label="Main">
    <ul>
      {link("/", "Home", "home")}
      {link("/about/", "About", "about")}
      {link("/#projects", "Projects", "projects")}
      {link("/hire-full-stack-developer/", "Full-Stack", "hire-full-stack-developer")}
      {link("/ai-agent-development/", "AI Agents", "ai-agent-development")}
      {link("/blog/", "Blog", "blog")}
      {link("/claude-skills/", "Claude Skills", "claude-skills")}
      {link("/#contact", "Contact", "contact")}
    </ul>
</nav>
"""


def footer():
    projects = "".join(f'<li><a href="/projects/{p["slug"]}/">{escape(p["short"])}</a></li>' for p in PROJECTS)
    services = "".join(f'<li><a href="/{x["slug"]}/">{escape(x["name"])}</a></li>' for x in SERVICES)
    guides_li = "".join(f'        <li><a href="/guides/{g["slug"]}/">{escape(g["title"].split(":")[0])}</a></li>\n' for g in GUIDES)
    return f"""<footer>
  <div class="foot">
    <div>
      <h2>Shams Ullah Baig</h2>
      <p>Full-Stack Developer &amp; AI Engineer in Islamabad, Pakistan. Available for remote, freelance and full-time work.</p>
    </div>
    <div>
      <h2>Services</h2>
      <ul>
{services}
        <li><a href="/about/">About Shams Ullah Baig</a></li>
        <li><a href="/blog/">Blog: SEO, AEO, AI &amp; web development</a></li>
{guides_li}
      </ul>
    </div>
    <div>
      <h2>Projects</h2>
      <ul>{projects}</ul>
    </div>
    <div>
      <h2>Contact</h2>
      <ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp +92 317 929 2371</a></li>
        <li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li>
        <li><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></li>
        <li><a href="{X_URL}" target="_blank" rel="noopener">X (Twitter)</a></li>
        <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></li>
      </ul>
    </div>
  </div>
  <p class="copy">© SHAMS ULLAH BAIG · FULL-STACK DEVELOPER &amp; AI ENGINEER · ISLAMABAD</p>
</footer>
<script src="/assets/mail.js?v=1" defer></script>
<!--/email_off-->
</body>
</html>
"""


def crumbs(items):
    parts = []
    for i, (label, href) in enumerate(items):
        if href and i < len(items) - 1:
            parts.append(f'<a href="{href}">{escape(label)}</a>')
        else:
            parts.append(f'<span aria-current="page" style="margin:0;opacity:1">{escape(label)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span>/</span>'.join(parts) + "</nav>"


def breadcrumb_ld(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": label, "item": f"{SITE}{href}"}
            for i, (label, href) in enumerate(items)
        ],
    }


def thumb(p):
    if p["shot"]:
        return f'<img loading="lazy" decoding="async" src="/assets/shots/{p["shot"]}-640.webp" srcset="/assets/shots/{p["shot"]}-640.webp 640w, /assets/shots/{p["shot"]}.webp 1280w" sizes="(max-width:640px) 92vw, 400px" alt="{escape(p["name"])} screenshot" width="1280" height="860">'
    return escape(p["short"])


def card(p):
    return (f'<a class="card" href="/projects/{p["slug"]}/" style="--c1:{p["c"][0]};--c2:{p["c"][1]}">'
            f'<div class="thumb">{thumb(p)}</div>'
            f'<div class="body"><strong>{escape(p["name"])}</strong><small>{escape(p["kind"])}</small></div></a>')


def ul(items):
    return "<ul>" + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>"


STAMP = re.compile(r'"dateModified": "[^"]*"')


def page_file(path):
    return os.path.join(ROOT, path.strip("/").replace("/", os.sep), "index.html")


def modified(path):
    """dateModified stored in a page, or None."""
    try:
        m = STAMP.search(open(page_file(path), encoding="utf-8").read())
    except FileNotFoundError:
        return None
    return m.group(0).split('"')[3] if m else None


LOGO = ('<a class="logo" href="/" aria-label="Shams Ullah Baig, home">'
        '<img src="/assets/logo-92.webp" alt="" width="46" height="46"></a>')


def frame(html):
    """Lay out <main> like the homepage: a hero slide, a content slide and a call-to-action slide."""
    m = re.search(r"<main>(.*?)</main>", html, re.S)
    if not m:
        return html
    inner = m.group(1)
    crumbs_m = re.search(r'\s*(<nav class="crumbs".*?</nav>)', inner, re.S)
    hero_m = re.search(r'<section class="hero">(.*?)</section>', inner, re.S)
    assert crumbs_m and hero_m, "page needs crumbs and a hero section"
    rest = inner[hero_m.end():]
    band = ""
    band_m = re.search(r'<section class="band">(.*?)</section>', rest, re.S)
    if band_m:
        band = f'\n  <section class="slide band">\n    {LOGO}{band_m.group(1)}</section>'
        rest = rest[:band_m.start()] + rest[band_m.end():]
    out = (f'\n  <section class="slide hero-slide">\n    {LOGO}\n    {crumbs_m.group(1)}\n'
           f'    <div class="hero">{hero_m.group(1)}</div>\n  </section>'
           f'\n  <section class="slide body-slide">\n    {LOGO}{rest.rstrip()}\n  </section>{band}\n')
    return html[:m.start()] + "<main>" + out + "</main>" + html[m.end():]


def write(path, html):
    """Write a page, but keep the old file (and its dateModified) when nothing but the timestamp changed,
    so sitemap lastmod and schema dates only move when content does."""
    html = frame(html)
    full = page_file(path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if os.path.exists(full):
        old = open(full, encoding="utf-8").read()
        if STAMP.sub("", old) == STAMP.sub("", html):
            return path
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return path


# --------------------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------------------
def domain(url):
    return url.split("//", 1)[-1].split("/", 1)[0].removeprefix("www.")


def join_and(items):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def project_service(p):
    if p["tag"] in ("Travel", "Travel + AI"):
        return "tourism-website-development", "tourism website and AI agent"
    if p["tag"] == "EdTech + Mobile":
        return "mobile-app-development", "Android and iOS app development"
    if p["tag"] in ("AI", "Security + AI"):
        return "ai-agent-development", "AI agent development"
    if p["tag"] in ("SaaS", "HealthTech"):
        return "custom-web-application-development", "custom web application and SaaS development"
    return "hire-full-stack-developer", "full-stack development"


def lower_first(s):
    """Lowercase the first letter for use mid-sentence, unless the first word is a name or acronym."""
    word = s.split()[0]
    if word in ("React", "Android", "LevelUp") or any(c.isupper() for c in word[1:]):
        return s
    return s[0].lower() + s[1:]


def project_summary(p):
    """One self-contained, quotable sentence pair: what it is, who for, Shams's role, stack, where it lives."""
    kind = p["kind"] if p["kind"][:2].isupper() else p["kind"][0].lower() + p["kind"][1:]
    article = "an" if kind[0].lower() in "aeio" else "a"
    return (f"{p['name']} is {article} {kind}. Client: {p['client']}. Shams Ullah Baig's role: {p['role']}. "
            f"Built with {join_and(p['stack'])}. Live at {domain(p['url'])}.")


def project_faq(p):
    """FAQ built only from the facts already stated for the project (no new claims)."""
    service, label = project_service(p)
    return [
        (f"What is {p['name']}?", escape(p["lead"])),
        (f"What did Shams Ullah Baig do on {p['short']}?",
         escape(f"His role was {p['role']}. He worked on: " + "; ".join(lower_first(b) for b in p["built"]) + ".")),
        (f"What technology is {p['short']} built with?", escape(join_and(p["stack"]) + ".")),
        (f"What results did {p['short']} achieve?", escape(" ".join(r.rstrip(".") + "." for r in p["results"]))),
        (f"Can Shams Ullah Baig build something similar for me?",
         f'Yes. He takes on similar projects remotely or in Islamabad. See his <a href="/{service}/">{label}</a> '
         f'service or <a href="/#contact">get in touch</a>.'),
    ]


def project_page(p):
    employer = (f'<div><dt>Built at</dt><dd><a href="{UEXEL_TEAM}" target="_blank" rel="noopener">uExel</a>, as an employee</dd></div>\n          '
                if p["slug"] in UEXEL_PROJECTS else "")
    path = f"/projects/{p['slug']}/"
    image = f"{SITE}/assets/shots/{p['shot']}.jpg" if p["shot"] else f"{SITE}/assets/og.jpg"
    trail = [("Home", "/"), ("Projects", "/#projects"), (p["name"], path)]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CreativeWork",
                "@id": f"{SITE}{path}#work",
                "name": p["name"],
                "headline": p["title"],
                "description": p["desc"],
                "url": f"{SITE}{path}",
                "image": image,
                "genre": p["kind"],
                "keywords": ", ".join(p["stack"]),
                "creator": {"@id": PERSON_ID, "@type": "Person", "name": "Shams Ullah Baig", "url": f"{SITE}/"},
                "author": {"@id": PERSON_ID},
                "contributor": {"@id": PERSON_ID},
                "sourceOrganization": {"@type": "Organization", "name": p["client"]},
                "inLanguage": "en",
                "isPartOf": {"@id": f"{SITE}/#website"},
                "mainEntityOfPage": f"{SITE}{path}",
                "sameAs": p["url"],
                "dateModified": NOW,
            },
            {
                "@type": "FAQPage",
                "@id": f"{SITE}{path}#faq",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
                    for q, a in project_faq(p)
                ],
            },
            breadcrumb_ld(trail),
        ],
    }
    others = [q for q in PROJECTS if q["slug"] != p["slug"]][:3]
    service, service_label = project_service(p)
    shot = (f'<img fetchpriority="high" src="/assets/shots/{p["shot"]}.webp" srcset="/assets/shots/{p["shot"]}-640.webp 640w, /assets/shots/{p["shot"]}.webp 1280w" sizes="(max-width:860px) 100vw, 800px" alt="Screenshot of {escape(p["name"])}, a {escape(p["kind"])} by Shams Ullah Baig" width="1280" height="860">'
            if p["shot"] else f'<div class="ph">{escape(p["short"])}</div>')
    body = f"""{topbar("projects")}
<main>
  {crumbs(trail)}
  <section class="hero">
    <span class="eyebrow">{escape(p["tag"])} · Case study</span>
    <h1 class="title-font metal">{escape(p["name"])}</h1>
    <p class="lead">{escape(p["lead"])}</p>
    <div class="cta-row">
      <a class="btn primary" href="{p["url"]}" target="_blank" rel="noopener">Visit live site ↗</a>
      <a class="btn ghost" href="/#contact">Hire me for a similar project</a>
    </div>
  </section>

  <div class="shot" style="--c1:{p["c"][0]};--c2:{p["c"][1]}">{shot}</div>

  <div class="grid">
    <article class="content">
      <p class="summary"><strong>At a glance:</strong> {escape(project_summary(p))}</p>
      <h2>Overview</h2>
      {"".join(f"<p>{escape(x)}</p>" for x in p["overview"])}
      <h2>What I built</h2>
      {ul(p["built"])}
      <h2>Key features</h2>
      {ul(p["features"])}
      <h2>Results</h2>
      {ul(p["results"])}
      <p>Need something like this? See my <a href="/{service}/">{service_label}</a> service, or <a href="/#contact">get in touch</a>.</p>
      <h2>{escape(p["short"])} FAQ</h2>
      {"".join(f'<details class="faq"{" open" if i == 0 else ""}><summary><h3>{escape(q)}</h3></summary><p>{a}</p></details>' for i, (q, a) in enumerate(project_faq(p)))}
    </article>
    <aside class="side">
      <div class="box">
        <h2>Project facts</h2>
        <dl class="facts">
          <div><dt>Client</dt><dd>{escape(p["client"])}</dd></div>
          {employer}<div><dt>My role</dt><dd>{escape(p["role"])}</dd></div>
          <div><dt>Industry</dt><dd>{escape(p["industry"])}</dd></div>
          <div><dt>Type</dt><dd>{escape(p["kind"])}</dd></div>
        </dl>
      </div>
      <div class="box">
        <h2>Tech stack</h2>
        <div class="chips">{"".join(f"<span>{escape(t)}</span>" for t in p["stack"])}</div>
      </div>
      <div class="box">
        <h2>Work with me</h2>
        <p>Full-Stack Developer &amp; AI Engineer, available remotely.</p>
        <a class="btn primary" href="mailto:{EMAIL}">Email me</a>
      </div>{related_posts_box(None, p.get("reading", []))}
    </aside>
  </div>

  <section class="content" style="margin-top:46px">
    <h2>More projects</h2>
    <div class="cards">{"".join(card(q) for q in others)}</div>
    <p><a href="/#projects">See all projects →</a></p>
  </section>
</main>
"""
    return write(path, head(p["title"], p["desc"], path, image, ld, og_type="article",
                            image_alt=f"Screenshot of {p['name']}, {p['kind']}") + body + footer())


def service_page(s):
    path = f"/{s['slug']}/"
    trail = [("Home", "/"), (s["name"], path)]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": f"{SITE}{path}#service",
                "name": s["name"],
                "serviceType": s["service_type"],
                "description": s["desc"],
                "url": f"{SITE}{path}",
                "provider": {"@id": PERSON_ID, "@type": "Person", "name": "Shams Ullah Baig", "url": f"{SITE}/",
                             "jobTitle": ["Software Engineer", "Full-Stack Developer", "AI Engineer"]},
                "areaServed": [{"@type": "Country", "name": "Pakistan"}, {"@type": "Place", "name": "Worldwide (remote)"}],
                "availableChannel": {"@type": "ServiceChannel", "serviceUrl": f"{SITE}/#contact"},
            },
            {"@type": "WebPage", "@id": f"{SITE}{path}#page", "url": f"{SITE}{path}", "name": s["title"],
             "dateModified": NOW, "about": {"@id": f"{SITE}{path}#service"}, "isPartOf": {"@id": f"{SITE}/#website"}},
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
                    for q, a in s["faq"]
                ],
            },
            breadcrumb_ld(trail),
        ],
    }
    offers = "".join(
        f'<div class="step offer"><strong>{escape(t)}</strong><span>{escape(d)}</span></div>'
        for t, d in s["offer"])
    steps = "".join(f'<div class="step"><strong>{escape(t)}</strong><span>{escape(d)}</span></div>' for t, d in s["process"])
    faqs = "".join(
        f'<details class="faq"{" open" if i == 0 else ""}><summary><h3>{escape(q)}</h3></summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(s["faq"]))
    body = f"""{topbar(s["slug"])}
<main>
  {crumbs(trail)}
  <section class="hero">
    <span class="eyebrow">{escape(s["eyebrow"])}</span>
    <h1 class="title-font metal">{escape(s["h1"])}</h1>
    <p class="lead">{escape(s["lead"])}</p>
    <div class="cta-row">
      <a class="btn primary" href="mailto:{EMAIL}">Start a project</a>
      <a class="btn ghost" href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp me</a>
      <a class="btn ghost" href="/assets/Shams_Ullah_Baig_CV.pdf" download>Download CV</a>
    </div>
  </section>

  <div class="grid">
    <article class="content">
      <h2>{escape(s["offer_title"])}</h2>
      <div class="steps">{offers}</div>
      <h2>How we'll work</h2>
      <div class="steps">{steps}</div>
      {s.get("sections", "")}
      <h2>Projects I've delivered</h2>
      <div class="cards">{"".join(card(PROJ[x]) for x in s["projects"])}</div>
      <h2>Frequently asked questions</h2>
      {faqs}
    </article>
    <aside class="side">
      <div class="box">
        <h2>Tech I use</h2>
        <div class="chips">{"".join(f"<span>{escape(t)}</span>" for t in s["stack"])}</div>
      </div>
      {related_posts_box(s["slug"], s.get("reading", []))}
      <div class="box">
        <h2>At a glance</h2>
        <dl class="facts">
          <div><dt>Experience</dt><dd>3+ years</dd></div>
          <div><dt>Live platforms</dt><dd>{len(PROJECTS)}</dd></div>
          <div><dt>Based in</dt><dd>Islamabad, PK</dd></div>
          <div><dt>Work</dt><dd>Remote · Freelance · Full-time</dd></div>
        </dl>
      </div>
      <div class="box">
        <h2>Talk to me</h2>
        <p>Tell me what you want to build and I'll reply with next steps.</p>
        <a class="btn primary" href="mailto:{EMAIL}">Email me</a>
      </div>
    </aside>
  </div>

  <section class="band">
    <h2 class="title-font metal">Let's build it</h2>
    <p>Full-Stack Developer &amp; AI Engineer · Islamabad, Pakistan · Remote worldwide</p>
    <div class="cta-row">
      <a class="btn primary" href="mailto:{EMAIL}">{EMAIL}</a>
      <a class="btn ghost" href="/">View portfolio</a>
    </div>
  </section>
</main>
"""
    return write(path, head(s["title"], s["desc"], path, f"{SITE}/assets/og.jpg", ld) + body + footer())


# Projects done as a uExel employee; the case study pages say so.
UEXEL_TEAM = "https://uexel.com/company/team"
UEXEL_PROJECTS = {
    "dts-gilgit-baltistan-tourism-portal", "promis-product-management-system",
    "levelupskills-ai-learning-platform", "ims-ai-enterprise-platform", "uxl-pos-point-of-sale",
}

ABOUT_FAQ = [
    ("Who is Shams Ullah Baig?",
     "Shams Ullah Baig is a Full-Stack Developer and AI Engineer based in Islamabad, Pakistan. He has 3+ years of experience building web applications with React, Node.js and NestJS, and AI agents, chatbots and RAG systems with LangChain, OpenAI and Claude."),
    ("Where does Shams Ullah Baig work?",
     f"He works as a Software Engineer at uExel Solutions (Pvt.) Ltd. in Islamabad and is listed on the <a href=\"{UEXEL_TEAM}\" target=\"_blank\" rel=\"noopener\">uExel team page</a>. As an employee there he has worked on the DTS, PROMIS, LevelUpSkills.io, IMS and UXL POS projects. Before that he was a Full-Stack Developer at ValourAI, working remotely for an international client, and a Front-End Developer at Execudea in Rawalpindi."),
    ("What does Shams Ullah Baig do?",
     "He builds complete web applications, from database and REST API to React front end and AWS deployment, and adds AI features on top: AI agents that answer customers and book appointments, chatbots trained on a company's documents, and AI data processing."),
    ("Where did Shams Ullah Baig study?",
     "He holds a B.S. in Computer Science from SZABIST University, Islamabad (2021 to 2025)."),
    ("Is Shams Ullah Baig available for hire?",
     f"Yes. He is open to remote, freelance and full-time work. Contact him at <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or on <a href=\"{WHATSAPP}\">WhatsApp</a>."),
]

EXPERIENCE = [
    ("Software Engineer", "uExel Solutions (Pvt.) Ltd.", "Islamabad, Pakistan", "Jun 2025 to present",
     "React and NestJS features across the DTS, PROMIS, IMS and UXL POS platforms, web and mobile app work on LevelUpSkills.io, payment-gateway integration and AWS deployment."),
    ("Full-Stack Developer", "ValourAI", "Remote, international client", "Mar 2022 to Jan 2025",
     "Automated trading platform from database design to deployed REST API, NestJS/Node.js API optimisation, and work on the Agentra AI agents product."),
    ("Front-End Developer", "Execudea", "Rawalpindi, Pakistan", "Sep 2021 to Feb 2022",
     "Responsive UI components with HTML, CSS and JavaScript, and cross-browser bug fixing."),
]


def about_page():
    path = "/about/"
    trail = [("Home", "/"), ("About", path)]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "ProfilePage",
                "@id": f"{SITE}{path}#page",
                "url": f"{SITE}{path}",
                "name": "About Shams Ullah Baig",
                "dateModified": NOW,
                "mainEntity": {"@id": PERSON_ID},
                "isPartOf": {"@id": f"{SITE}/#website"},
            },
            {
                "@type": "Person",
                "@id": PERSON_ID,
                "name": "Shams Ullah Baig",
                "url": f"{SITE}/",
                "image": f"{SITE}/assets/shams.jpg",
                "jobTitle": ["Software Engineer", "Full-Stack Developer", "AI Engineer"],
                "worksFor": {"@type": "Organization", "name": "uExel Solutions (Pvt.) Ltd.", "url": "https://uexel.com/"},
                "alumniOf": {"@type": "CollegeOrUniversity", "name": "SZABIST University, Islamabad"},
                "address": {"@type": "PostalAddress", "addressLocality": "Islamabad", "addressCountry": "PK"},
                "knowsLanguage": ["English", "Urdu", "Shina"],
                "sameAs": [GITHUB, LINKEDIN, X_URL, INSTAGRAM],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
                    for q, a in ABOUT_FAQ
                ],
            },
            breadcrumb_ld(trail),
        ],
    }
    jobs = "".join(
        f'<div class="step offer"><strong>{escape(t)}, {escape(c)}</strong>'
        f'<span>{escape(when)} · {escape(where)}<br>{escape(d)}</span></div>'
        for t, c, where, when, d in EXPERIENCE)
    faqs = "".join(
        f'<details class="faq"{" open" if i == 0 else ""}><summary><h3>{escape(q)}</h3></summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(ABOUT_FAQ))
    body = f"""{topbar("about")}
<main>
  {crumbs(trail)}
  <section class="hero">
    <span class="eyebrow">About</span>
    <h1 class="title-font metal">Who is Shams Ullah Baig?</h1>
    <p class="lead"><strong>Shams Ullah Baig is a Full-Stack Developer and AI Engineer in Islamabad, Pakistan.</strong> He has 3+ years of experience building web applications with React, Node.js and NestJS, and AI agents, chatbots and RAG systems with LangChain, OpenAI and Claude. He works at uExel Solutions (Pvt.) Ltd. (<a href="{UEXEL_TEAM}" target="_blank" rel="noopener">see the team page</a>) and is available for remote, freelance and full-time work.</p>
    <div class="cta-row">
      <a class="btn primary" href="mailto:{EMAIL}">Email me</a>
      <a class="btn ghost" href="/assets/Shams_Ullah_Baig_CV.pdf" download>Download CV</a>
      <a class="btn ghost" href="/#projects">See projects</a>
    </div>
  </section>

  <div class="grid">
    <article class="content">
      <h2>What I do</h2>
      <p>I build complete web applications end to end: database design, REST APIs with authentication, responsive React and Next.js front ends, payment-gateway integration and deployment on AWS. On top of that I build the AI layer: AI agents that answer customers and book appointments, chatbots trained on a company's own documents, and AI data processing inside business systems.</p>
      <p>My work has gone into government, healthcare, fintech, retail and tourism products, including a Gilgit-Baltistan government tourism portal, a diagnostics platform, a multi-tenant point-of-sale system and the Agentra AI agents platform.</p>

      <h2>Experience</h2>
      <div class="steps">{jobs}</div>

      <h2>Skills</h2>
      <ul>
        <li><strong>Front end:</strong> React, Next.js, TypeScript, JavaScript, HTML, CSS</li>
        <li><strong>Back end:</strong> Node.js, NestJS, Express, REST APIs, JWT authentication, payment gateways</li>
        <li><strong>AI / LLM:</strong> OpenAI, Claude, LangChain, LlamaIndex, RAG, vector databases (Pinecone, FAISS, Chroma), AI agents, chatbots</li>
        <li><strong>Databases:</strong> MongoDB, PostgreSQL, MySQL</li>
        <li><strong>Cloud and tools:</strong> AWS (EC2, S3), Azure, Docker, Git, GitHub, CI/CD</li>
      </ul>

      <h2>Education</h2>
      <p>B.S. Computer Science, SZABIST University, Islamabad (2021 to 2025).</p>

      <h2>Selected projects</h2>
      <div class="cards">{"".join(card(p) for p in PROJECTS[:6])}</div>

      <h2>Questions about Shams Ullah Baig</h2>
      {faqs}
    </article>
    <aside class="side">
      <div class="box">
        <h2>Quick facts</h2>
        <dl class="facts">
          <div><dt>Name</dt><dd>Shams Ullah Baig</dd></div>
          <div><dt>Role</dt><dd>Full-Stack Developer &amp; AI Engineer</dd></div>
          <div><dt>Location</dt><dd>Islamabad, Pakistan</dd></div>
          <div><dt>Experience</dt><dd>3+ years</dd></div>
          <div><dt>Current job</dt><dd><a href="{UEXEL_TEAM}" target="_blank" rel="noopener">uExel Solutions (Pvt.) Ltd.</a></dd></div>
          <div><dt>Education</dt><dd>B.S. CS, SZABIST</dd></div>
          <div><dt>Languages</dt><dd>English, Urdu, Shina</dd></div>
          <div><dt>Work type</dt><dd>Remote · Freelance · Full-time</dd></div>
        </dl>
      </div>
      <div class="box">
        <h2>Find me online</h2>
        <div class="chips">
          <a href="{GITHUB}" target="_blank" rel="noopener me"><span>GitHub</span></a>
          <a href="{LINKEDIN}" target="_blank" rel="noopener me"><span>LinkedIn</span></a>
          <a href="{X_URL}" target="_blank" rel="noopener me"><span>X</span></a>
          <a href="{INSTAGRAM}" target="_blank" rel="noopener me"><span>Instagram</span></a>
        </div>
      </div>
      <div class="box">
        <h2>Services</h2>
        <p><a href="/hire-full-stack-developer/">Hire a full-stack developer</a><br><a href="/ai-agent-development/">AI agents &amp; chatbots</a><br><a href="/claude-skills/">Claude skills I recommend</a></p>
      </div>
    </aside>
  </div>
</main>
"""
    title = "About Shams Ullah Baig | Full-Stack Developer & AI Engineer"
    desc = ("Who is Shams Ullah Baig (Shams Ullah)? A Full-Stack Developer and AI Engineer in Islamabad, Pakistan "
            "building React and NestJS apps and AI agents.")
    return write(path, head(title, desc, path, f"{SITE}/assets/og.jpg", ld) + body + footer())


# --------------------------------------------------------------------------------------
# Claude skills directory
# --------------------------------------------------------------------------------------
SKILLS_CSS = """<style>
.sk-tools{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:6px 0 18px}
.sk-tabs{display:flex;gap:6px}
.sk-tabs button{font:600 12px Montserrat,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#c3cdd9;background:rgba(11,22,38,.6);border:1px solid var(--line);border-radius:999px;padding:8px 14px;cursor:pointer}
.sk-tabs button[aria-selected=true]{background:#cfe6ff;color:#03070d;border-color:#cfe6ff}
.sk-search{flex:1;min-width:200px;font:14px Montserrat,sans-serif;color:#e8eef5;background:rgba(11,22,38,.75);border:1px solid var(--line);border-radius:999px;padding:9px 16px}
.vols{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px;margin:0 0 30px}
.vol{position:relative;display:flex;flex-direction:column;aspect-ratio:3/4;text-decoration:none;color:#fff;border-radius:4px 10px 10px 4px;padding:16px 14px 14px 24px;overflow:hidden;background:var(--pat),linear-gradient(155deg,var(--c1),var(--c2));background-size:28px 28px,cover;box-shadow:0 10px 22px rgba(0,0,0,.45),inset 0 0 0 1px rgba(255,255,255,.08);transition:transform .2s,box-shadow .2s}
.vol::before{content:"";position:absolute;left:0;top:0;bottom:0;width:10px;background:linear-gradient(90deg,rgba(0,0,0,.45),rgba(255,255,255,.12) 70%,rgba(0,0,0,.25))}
.vol::after{content:"";position:absolute;left:10px;top:0;bottom:0;width:1px;background:rgba(255,255,255,.18)}
.vol:hover{transform:translateY(-4px) rotate(-.6deg);box-shadow:0 16px 30px rgba(0,0,0,.55),inset 0 0 0 1px rgba(255,255,255,.2)}
.vol.on{box-shadow:0 0 0 2px #cfe6ff,0 16px 30px rgba(0,0,0,.55)}
.vol small{font:600 10px Montserrat,sans-serif;letter-spacing:.2em;opacity:.85}
.vol .art{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;transition:transform .35s}
.vol:hover .art{transform:scale(1.04)}
.vol .shade{position:absolute;inset:0;z-index:0;background:linear-gradient(to top,rgba(3,7,13,.92) 0,rgba(3,7,13,.55) 30%,transparent 55%),linear-gradient(to bottom,rgba(3,7,13,.45),transparent 22%)}
.vol>small,.vol>strong,.vol>em,.vol>b{position:relative;z-index:1}
.vol>strong{margin-top:auto}
.vol>strong.long{font-size:14px}
.vol::before,.vol::after{z-index:2}
.vol strong{font-family:Oswald,sans-serif;font-weight:500;font-size:18px;line-height:1.15;letter-spacing:.03em;text-transform:uppercase;text-shadow:0 1px 6px rgba(0,0,0,.4)}
.vol em{font-style:normal;font-size:12px;opacity:.85;margin-top:4px}
.vol b{font:600 8.5px Montserrat,sans-serif;letter-spacing:.18em;text-transform:uppercase;opacity:.7;margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.25)}
.sk-col{scroll-margin-top:80px}
.sk-col h2 small{display:block;font:600 11px Montserrat,sans-serif;letter-spacing:.16em;color:var(--glow);margin-bottom:4px}
.skill-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin:14px 0 26px}
.skill{background:rgba(11,22,38,.6);border-radius:10px;padding:16px;box-shadow:inset 0 0 0 1px var(--line);display:flex;flex-direction:column;gap:8px}
.skill h3{font-family:Oswald,sans-serif;font-weight:500;letter-spacing:.03em;font-size:17px;margin:0}
.skill h3 a{color:inherit;text-decoration:none}
.skill small{font-size:12px;color:var(--muted)}
.skill p{font-size:14px;color:#c3cdd9;margin:0}
.skill code,.content code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;background:rgba(159,201,245,.08);border:1px solid rgba(159,201,245,.18);border-radius:6px;padding:6px 8px;display:block;white-space:pre-line;overflow-wrap:anywhere;color:#d7e7fa}
.content p code,.content li code,.step code{display:inline;padding:1px 5px;white-space:normal}
.sk-empty{display:none;color:var(--muted)}
[hidden]{display:none!important}
</style>"""

SKILLS_JS = """<script>
(function(){
  var cols=[].slice.call(document.querySelectorAll('.sk-col')), vols=[].slice.call(document.querySelectorAll('.vol')),
      tabs=[].slice.call(document.querySelectorAll('.sk-tabs button')), q=document.getElementById('sk-q'),
      grid=document.getElementById('sk-vols'), empty=document.getElementById('sk-empty'), topic='';
  function apply(){
    var term=(q.value||'').trim().toLowerCase(), shown=0;
    cols.forEach(function(c){
      var on=!topic||c.id===topic, n=0;
      [].forEach.call(c.querySelectorAll('.skill'),function(s){
        var m=!term||s.textContent.toLowerCase().indexOf(term)>-1; s.hidden=!m; if(m)n++;});
      c.hidden=!(on&&n); if(!c.hidden)shown+=n;});
    vols.forEach(function(v){v.classList.toggle('on',v.dataset.topic===topic);});
    empty.style.display=shown?'none':'block';
  }
  function setTopic(t,scroll){
    topic=t; apply();
    var u=new URL(location.href); if(t)u.searchParams.set('topic',t); else u.searchParams.delete('topic');
    history.replaceState(null,'',u.pathname+u.search+'#browse');
    if(scroll)document.getElementById(t||'browse').scrollIntoView({behavior:'smooth'});
  }
  vols.forEach(function(v){v.addEventListener('click',function(e){e.preventDefault();setTopic(v.dataset.topic,true);});});
  tabs.forEach(function(b){b.addEventListener('click',function(){
    tabs.forEach(function(x){x.setAttribute('aria-selected',x===b);});
    var all=b.dataset.tab==='all'; grid.hidden=all; if(all)setTopic('',false); else apply();});});
  q.addEventListener('input',apply);
  var t=new URLSearchParams(location.search).get('topic');
  if(t&&document.getElementById(t))setTopic(t,false);
})();
</script>"""


def skill_card(x):
    return (f'<div class="skill"><h3><a href="{x["url"]}" target="_blank" rel="noopener">{escape(x["name"])}</a></h3>'
            f'<small>{escape(x["repo"])} · {escape(x["license"])}</small>'
            f'<p>{escape(x["what"])}</p>'
            f'<p><strong>Best for:</strong> {escape(x["best"])}</p>'
            f'<code>{escape(x["install"])}</code></div>')


def skills_page():
    path = "/claude-skills/"
    trail = [("Home", "/"), ("Claude Skills", path)]
    skills = CS.all_skills()
    cols = CS.COLLECTIONS
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": f"{SITE}{path}#page",
                "url": f"{SITE}{path}",
                "name": "Claude Skills Collections",
                "description": f"{len(skills)} tested Claude skills in {len(cols)} collections: web design, video editing, marketing, writing, coding, SEO, sales, finance and more.",
                "inLanguage": "en",
                "dateModified": NOW,
                "author": {"@id": PERSON_ID},
                "isPartOf": {"@id": f"{SITE}/#website"},
                "hasPart": [{"@type": "ItemList", "@id": f"{SITE}{path}#{cid}", "name": f"{name} Claude skills",
                             "numberOfItems": len(items),
                             "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                                  "item": {"@type": "SoftwareSourceCode", "name": x["name"],
                                                           "codeRepository": x["url"], "description": x["what"]}}
                                                 for i, x in enumerate(items)]}
                            for cid, name, _, items in cols],
            },
            {
                "@type": "HowTo",
                "name": "How to install a Claude skill",
                "step": [
                    {"@type": "HowToStep", "position": 1, "name": "Check the source", "text": "Open the skill's GitHub repository and read SKILL.md and any scripts before installing."},
                    {"@type": "HowToStep", "position": 2, "name": "Install it", "text": "In Claude Code run the /plugin, npx skills or git clone command, or copy the folder into ~/.claude/skills/. In the Claude app upload the ZIP under Customize, Skills."},
                    {"@type": "HowToStep", "position": 3, "name": "Test it", "text": "Start a new chat and give Claude a small task the skill is meant for."},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
                    for q, a in CS.FAQ
                ],
            },
            breadcrumb_ld(trail),
        ],
    }
    pats = [
        "<circle cx='14' cy='14' r='1.6' fill='%23fff' fill-opacity='.14'/>",
        "<path d='M0 28L28 0' stroke='%23fff' stroke-opacity='.1' stroke-width='2'/>",
        "<circle cx='14' cy='14' r='9' fill='none' stroke='%23fff' stroke-opacity='.09'/>",
        "<path d='M0 .5H28M.5 0V28' stroke='%23fff' stroke-opacity='.08'/>",
        "<path d='M0 20Q7 12 14 20T28 20' fill='none' stroke='%23fff' stroke-opacity='.1' stroke-width='1.5'/>",
        "<path d='M14 6L22 20H6Z' fill='none' stroke='%23fff' stroke-opacity='.09'/>",
    ]

    def cover_style(i):
        h = round(i * 360 / len(cols) + 200) % 360
        pat = f'url("data:image/svg+xml,<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'28\' height=\'28\'>{pats[i % len(pats)]}</svg>")'
        return f"--c1:hsl({h} 55% 38%);--c2:hsl({(h + 35) % 360} 60% 14%);--pat:{pat}"
    vols = "".join(
        f'<a class="vol" href="?topic={cid}#{cid}" data-topic="{cid}" style="{escape(cover_style(i))}" aria-label="{escape(name)}: {len(items)} Claude skills">'
        f'<img class="art" src="/assets/skills/covers/{cid}.svg" alt="" width="300" height="400" loading="lazy" decoding="async"><i class="shade"></i>'
        f'<small>VOL. {i + 1:02d}</small>'
        f'<strong{" class=long" if len(name) > 20 else ""}>{escape(name)}</strong><em>{len(items)} skills</em><b>Claude Skills · Shams Ullah Baig</b></a>'
        for i, (cid, name, _, items) in enumerate(cols))
    sections = "".join(
        f'<section class="sk-col" id="{cid}"><h2><small>VOL. {i + 1:02d} · {len(items)} skills</small>{escape(name)} Claude skills</h2>'
        f'<p>{escape(intro)}</p><div class="skill-grid">{"".join(skill_card(x) for x in items)}</div></section>'
        for i, (cid, name, intro, items) in enumerate(cols))
    picks = "".join(f"<tr><td>{escape(a)}</td><td>{escape(b)}</td></tr>" for a, b in CS.PICKS)
    faqs = "".join(
        f'<details class="faq"{" open" if i == 0 else ""}><summary><h3>{escape(q)}</h3></summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(CS.FAQ))
    body = f"""{topbar("claude-skills")}
<main>
  {crumbs(trail)}
  <section class="hero">
    <span class="eyebrow">Free resource · {len(skills)} skills · {len(cols)} collections</span>
    <h1 class="title-font metal">Claude Skills Collections</h1>
    <p class="lead"><strong>Claude skills are folders of instructions and scripts that teach Claude a repeatable way to do one job.</strong> Here are {len(skills)} hand-picked skills in {len(cols)} collections, from web design and video editing to marketing, writing, coding, SEO, sales, finance and legal. Each one links to its GitHub source with its licence and install command, checked on {CS.CHECKED}. No sign-up, no unlock.</p>
    <div class="cta-row">
      <a class="btn primary" href="#browse">Browse collections</a>
      <a class="btn ghost" href="#install">How to install</a>
      <a class="btn ghost" href="/#contact">Hire me</a>
    </div>
  </section>

  <div class="grid">
    <article class="content">
      {SKILLS_CSS}
      <h2 id="browse">Browse the collections</h2>
      <div class="sk-tools">
        <div class="sk-tabs" role="tablist">
          <button type="button" role="tab" data-tab="cols" aria-selected="true">Collections {len(cols)}</button>
          <button type="button" role="tab" data-tab="all" aria-selected="false">All skills {len(skills)}</button>
        </div>
        <input id="sk-q" class="sk-search" type="search" placeholder="Search skills, e.g. captions, SEO, invoices" aria-label="Search Claude skills">
      </div>
      <div class="vols" id="sk-vols">{vols}</div>
      {sections}
      <p class="sk-empty" id="sk-empty">No skills match that search. Try a shorter word.</p>

      <h2 id="install">How do you install a Claude skill?</h2>
      <div class="steps">
        <div class="step"><strong>Check the source</strong><span>Open the GitHub repository and read <code>SKILL.md</code> and any scripts. Skills can run code on your machine.</span></div>
        <div class="step"><strong>Install it</strong><span>In Claude Code, run the command on the card, or copy the skill folder into <code>~/.claude/skills/</code>. In the Claude app, upload the ZIP under Customize → Skills.</span></div>
        <div class="step"><strong>Test it on a small task</strong><span>Start a new chat and ask for something the skill is meant for, such as “caption this video” or “audit my homepage SEO”.</span></div>
      </div>

      <h2 id="quick-pick">Which Claude skill should I use?</h2>
      <table>
        <thead><tr><th>Job</th><th>Skill to use</th></tr></thead>
        <tbody>{picks}</tbody>
      </table>

      <h2 id="safety">How do you check a skill is safe?</h2>
      <ul>
        <li>Prefer well-known publishers: Anthropic, Vercel, Remotion and maintainers with long public histories.</li>
        <li>Read every script and look for network calls, credential reads and <code>curl | sh</code> installs.</li>
        <li>Install only the skills you need, not whole collections of hundreds.</li>
        <li>Pin a version or commit so an update cannot change the skill silently.</li>
      </ul>
      <p>Fake skills carrying malware have already been found. My <a href="/blog/malicious-ai-agent-skills-mcp-security/">guide to malicious AI agent skills and MCP servers</a> covers how those attacks work.</p>

      <h2 id="faq">Questions about Claude skills</h2>
      {faqs}
      <p class="byline">Curated by <a href="/about/" rel="author">Shams Ullah Baig</a>. Skills belong to their authors and keep their own licences; this page only links to them. Not affiliated with Anthropic.</p>
      {SKILLS_JS}
    </article>
    <aside class="side">
      <div class="box">
        <h2>Jump to a collection</h2>
        <p>{"<br>".join(f'<a href="?topic={cid}#{cid}">{escape(name)}</a> ({len(items)})' for cid, name, _, items in cols)}</p>
      </div>
      <div class="box">
        <h2>Want this done for you?</h2>
        <p>I design, build and audit websites and automations with Claude and these skills, then check every line myself.</p>
        <p><a href="/hire-react-nextjs-developer/">React &amp; Next.js development</a><br><a href="/ai-agent-development/">AI agents &amp; automation</a><br><a href="/seo-aeo-services/">SEO &amp; AEO services</a></p>
      </div>
      <div class="box">
        <h2>Read next</h2>
        <p><a href="/blog/best-claude-skills-for-website-design/">Best Claude skills for website design</a><br><a href="/blog/malicious-ai-agent-skills-mcp-security/">Fake AI agent skills: stay safe</a><br><a href="/blog/claude-opus-5-6-for-coding/">Claude Opus 5.6 for coding</a></p>
      </div>
    </aside>
  </div>
</main>
"""
    title = f"Claude Skills Collections: {len(skills)} Free Tested Skills"
    desc = (f"{len(skills)} free Claude skills in {len(cols)} collections: web design, video editing, marketing, "
            "writing, coding, SEO, sales, finance and more, with install commands.")
    return write(path, head(title, desc, path, f"{SITE}/assets/og.jpg", ld) + body + footer())


# --------------------------------------------------------------------------------------
# Blog
# --------------------------------------------------------------------------------------
SERVICE = {x["slug"]: x for x in SERVICES}


def reading_minutes(html):
    return max(1, round(len(strip_tags(html).split()) / 220))


def nice_date(iso):
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%-d %B %Y")


def related_posts_box(service_slug, reading=()):
    posts = [x for x in POSTS if x["service"] == service_slug]
    posts += [POST[r] for r in reading if POST[r] not in posts]
    if not posts:
        return ""
    items = "".join(f'<li><a href="/blog/{x["slug"]}/">{escape(x["h1"])}</a></li>' for x in posts)
    return f'<div class="box"><h2>Related articles</h2><ul class="links">{items}</ul></div>'


CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"


def picture(slug, alt, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source srcset="/assets/blog/{slug}.webp" type="image/webp">'
            f'<img src="/assets/blog/{slug}.jpg" alt="{escape(alt)}" width="960" height="504" {load} decoding="async"></picture>')


def photo_figure(slug):
    alt, creator, src = PHOTOS[slug]
    return (f'<figure class="post-photo">{picture(slug, alt, eager=True)}'
            f'<figcaption>Photo: <a href="{src}" rel="nofollow noopener" target="_blank">{escape(creator)} / StockSnap</a> (CC0)</figcaption></figure>')


def diagram_figure(slug):
    d = blog_diagrams.DIAGRAMS[slug]
    return (f'<figure class="post-diagram"><a href="/assets/blog/{slug}-diagram.svg" target="_blank">'
            f'<img src="/assets/blog/{slug}-diagram.svg" alt="{escape(blog_diagrams.alt(slug))}" width="960" height="540" loading="lazy" decoding="async"></a>'
            f'<figcaption>{escape(d["title"])}</figcaption></figure>')


def with_diagram(slug, body):
    """Insert the diagram just before the article's second H2 (or at the end)."""
    body = body.strip()
    if slug not in blog_diagrams.DIAGRAMS:
        return body
    i = body.find("<h2>", body.find("<h2>") + 1)
    fig = diagram_figure(slug)
    return body + "\n" + fig if i < 0 else body[:i] + fig + "\n\n" + body[i:]


def post_images_ld(x):
    slug, imgs = x["slug"], []
    if slug in PHOTOS:
        alt, creator, src = PHOTOS[slug]
        imgs.append({"@type": "ImageObject", "url": f"{SITE}/assets/blog/{slug}.jpg", "width": 960, "height": 504,
                     "caption": alt, "creditText": f"{creator} / StockSnap", "license": CC0, "acquireLicensePage": src})
    if slug in blog_diagrams.DIAGRAMS:
        imgs.append({"@type": "ImageObject", "url": f"{SITE}/assets/blog/{slug}-diagram.svg", "width": 960, "height": 540,
                     "caption": blog_diagrams.DIAGRAMS[slug]["title"], "creator": {"@id": PERSON_ID}, "creditText": "Shams Ullah Baig"})
    return imgs or f"{SITE}/assets/og.jpg"


def slugify(text):
    text = unescape(strip_tags(text)).lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:60] or "section"


def add_heading_ids(html):
    """Give every <h2> a stable id and return (html, [(id, text)]) for the table of contents."""
    toc, seen = [], set()

    def sub(m):
        text = m.group(1)
        hid = slugify(text)
        while hid in seen:
            hid += "-2"
        seen.add(hid)
        toc.append((hid, unescape(strip_tags(text))))
        return f'<h2 id="{hid}">{text}</h2>'
    return re.sub(r"<h2>(.*?)</h2>", sub, html), toc


def toc_box(toc):
    if len(toc) < 3:
        return ""
    items = "".join(f'<li><a href="#{i}">{escape(t)}</a></li>' for i, t in toc)
    return f'<nav class="toc" aria-label="In this article"><strong>In this article</strong><ol>{items}</ol></nav>'


def takeaways_box(x):
    if not x.get("takeaways"):
        return ""
    items = "".join(f"<li>{escape(t)}</li>" for t in x["takeaways"])
    return f'<div class="takeaways"><strong>Key takeaways</strong><ul>{items}</ul></div>'


def sources_block(x):
    if not x.get("sources"):
        return ""
    items = "".join(f'<li><a href="{escape(u)}" rel="noopener" target="_blank">{escape(l)}</a></li>' for l, u in x["sources"])
    return f'<h2 id="sources">Sources and further reading</h2><ul class="sources">{items}</ul>'


def related_posts(x, n=3):
    """Posts sharing the most tags (then the same service), newest first."""
    tags = set(x["tags"])

    def score(o):
        return (len(tags & set(o["tags"])) + (1 if o["service"] == x["service"] else 0), o["date"])
    return sorted((o for o in POSTS if o["slug"] != x["slug"]), key=score, reverse=True)[:n]


def post_card(x):
    thumb = picture(x["slug"], PHOTOS[x["slug"]][0]) if x["slug"] in PHOTOS else ""
    return (f'<a class="post" href="/blog/{x["slug"]}/">{thumb}<small>{nice_date(x["date"])} · {" · ".join(escape(t) for t in x["tags"])}</small>'
            f'<strong>{escape(x["h1"])}</strong><span>{escape(x["desc"])}</span></a>')


def post_page(x):
    path = f"/blog/{x['slug']}/"
    trail = [("Home", "/"), ("Blog", "/blog/"), (x["h1"], path)]
    svc = SERVICE[x["service"]]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BlogPosting",
                "@id": f"{SITE}{path}#post",
                "headline": x["h1"],
                "name": x["title"],
                "description": x["desc"],
                "abstract": x["answer"],
                "url": f"{SITE}{path}",
                "mainEntityOfPage": f"{SITE}{path}",
                "image": post_images_ld(x),
                "datePublished": f"{x['date']}T09:00:00+05:00",
                "dateModified": NOW,
                "inLanguage": "en",
                "keywords": ", ".join(x["tags"]),
                "articleSection": x["tags"][0],
                **({"citation": [u for _, u in x["sources"]]} if x.get("sources") else {}),
                "wordCount": len(strip_tags(x["answer"] + x["body"]).split()),
                "author": {"@id": PERSON_ID, "@type": "Person", "name": "Shams Ullah Baig", "url": f"{SITE}/about/",
                           "jobTitle": "Full-Stack Developer & AI Engineer", "sameAs": [LINKEDIN, GITHUB, X_URL]},
                "publisher": {"@id": PERSON_ID},
                "isPartOf": {"@id": f"{SITE}/blog/#blog"},
                "about": {"@id": f"{SITE}/{svc['slug']}/#service"},
            },
            {
                "@type": "FAQPage",
                "@id": f"{SITE}{path}#faq",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": unescape(strip_tags(a))}}
                    for q, a in x["faq"]
                ],
            },
            breadcrumb_ld(trail),
        ],
    }
    faqs = "".join(
        f'<details class="faq"{" open" if i == 0 else ""}><summary><h3>{escape(q)}</h3></summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(x["faq"]))
    others = related_posts(x)
    article, toc = add_heading_ids(with_diagram(x["slug"], x["body"]))
    updated = x.get("updated")
    when = f'<time datetime="{x["date"]}">{nice_date(x["date"])}</time>'
    if updated and updated != x["date"]:
        when = f'Updated <time datetime="{updated}">{nice_date(updated)}</time>'
    body = f"""{topbar("blog")}
<main>
  {crumbs(trail)}
  <section class="hero">
    <span class="eyebrow">{" · ".join(escape(t) for t in x["tags"])}</span>
    <h1 class="title-font metal post-title">{escape(x["h1"])}</h1>
    <p class="byline">By <a href="/about/" rel="author">Shams Ullah Baig</a>, Full-Stack Developer &amp; AI Engineer · {when} · {reading_minutes(x["body"])} min read</p>
  </section>

  <div class="grid">
    <article class="content">
      <p class="summary"><strong>Short answer:</strong> {escape(x["answer"])}</p>
      {takeaways_box(x)}
      {photo_figure(x["slug"]) if x["slug"] in PHOTOS else ""}
      {toc_box(toc)}
      {article}
      <h2 id="faq">Frequently asked questions</h2>
      {faqs}
      {sources_block(x)}
      <p>Need help with this? See my <a href="/{svc["slug"]}/">{escape(svc["name"])}</a> service, or <a href="/#contact">get in touch</a>.</p>
    </article>
    <aside class="side">
      <div class="box">
        <h2>About the author</h2>
        <p><a href="/about/">Shams Ullah Baig</a> is a Full-Stack Developer and AI Engineer in Islamabad, Pakistan, with 3+ years building production web apps, AI agents and SEO/AEO-ready sites, including the <a href="/projects/dts-gilgit-baltistan-tourism-portal/">Gilgit-Baltistan tourism portal</a> and <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>. B.S. Computer Science, SZABIST.</p>
        <p class="author-links"><a href="{LINKEDIN}" rel="me noopener" target="_blank">LinkedIn</a> · <a href="{GITHUB}" rel="me noopener" target="_blank">GitHub</a> · <a href="/about/">Full profile</a></p>
        <a class="btn primary" href="mailto:{EMAIL}">Email me</a>
      </div>
      <div class="box">
        <h2>Related service</h2>
        <p><a href="/{svc["slug"]}/">{escape(svc["name"])}</a></p>
      </div>
      {guide_box(x)}
      <div class="box">
        <h2>Related articles</h2>
        <ul class="links">{"".join(f'<li><a href="/blog/{o["slug"]}/">{escape(o["h1"])}</a></li>' for o in others)}</ul>
      </div>
    </aside>
  </div>
</main>
"""
    og_img = f"{SITE}/assets/blog/{x['slug']}.jpg" if x["slug"] in PHOTOS else f"{SITE}/assets/og.jpg"
    og_alt = PHOTOS[x["slug"]][0] if x["slug"] in PHOTOS else "Shams Ullah Baig, Full-Stack Developer and AI Engineer"
    return write(path, head(x["title"], x["desc"], path, og_img, ld, og_type="article", image_alt=og_alt)
                 .replace("</head>", f'<meta property="article:published_time" content="{x["date"]}T09:00:00+05:00">\n'
                                     f'<meta property="article:author" content="{SITE}/about/">\n</head>', 1)
                 + body + footer())


POST = {x["slug"]: x for x in POSTS}
GUIDE_OF = {}
for _g in GUIDES:
    for _h, _i, _slugs in _g["steps"]:
        for _x in _slugs:
            assert _x in POST, f"guide {_g['slug']}: unknown post {_x}"
            assert _x not in GUIDE_OF, f"post {_x} is in two guides"
            GUIDE_OF[_x] = _g
_missing = [x["slug"] for x in POSTS if x["slug"] not in GUIDE_OF]
assert not _missing, f"posts not in any guide: {_missing}"


def guide_box(x):
    g = GUIDE_OF.get(x["slug"])
    if not g:
        return ""
    return (f'<div class="box"><h2>Part of a guide</h2><p><a href="/guides/{g["slug"]}/">{escape(g["h1"])}</a></p>'
            f'<p class="author-links">Read the articles in order, from basics to results.</p></div>')


def guide_page(g):
    path = f"/guides/{g['slug']}/"
    trail = [("Home", "/"), ("Blog", "/blog/"), (g["h1"], path)]
    svc = SERVICE[g["service"]]
    ordered = [POST[x] for _, _, slugs in g["steps"] for x in slugs]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": f"{SITE}{path}#page",
                "url": f"{SITE}{path}",
                "name": g["title"],
                "headline": g["h1"],
                "description": g["desc"],
                "inLanguage": "en",
                "dateModified": NOW,
                "author": {"@id": PERSON_ID},
                "isPartOf": {"@id": f"{SITE}/#website"},
                "about": {"@id": f"{SITE}/{svc['slug']}/#service"},
                "hasPart": [{"@id": f"{SITE}/blog/{x['slug']}/#post"} for x in ordered],
                "mainEntity": {
                    "@type": "ItemList",
                    "itemListOrder": "https://schema.org/ItemListOrderAscending",
                    "numberOfItems": len(ordered),
                    "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/blog/{x['slug']}/", "name": x["h1"]}
                                        for i, x in enumerate(ordered)],
                },
            },
            {
                "@type": "FAQPage",
                "@id": f"{SITE}{path}#faq",
                "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": unescape(strip_tags(a))}}
                               for q, a in g["faq"]],
            },
            breadcrumb_ld(trail),
        ],
    }
    toc = "".join(f'<li><a href="#step-{i + 1}">{escape(h)}</a></li>' for i, (h, _, _) in enumerate(g["steps"]))
    steps = "".join(
        f'<h2 id="step-{i + 1}">Step {i + 1}: {escape(h)}</h2><p>{escape(intro)}</p>'
        f'<div class="posts guide-posts">{"".join(post_card(POST[x]) for x in slugs)}</div>'
        for i, (h, intro, slugs) in enumerate(g["steps"]))
    faqs = "".join(
        f'<details class="faq"{" open" if i == 0 else ""}><summary><h3>{escape(q)}</h3></summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(g["faq"]))
    others = [o for o in GUIDES if o["slug"] != g["slug"]]
    body = f"""{topbar("blog")}
<main>
  {crumbs(trail)}
  <section class="hero">
    <span class="eyebrow">{escape(g["eyebrow"])}</span>
    <h1 class="title-font metal post-title">{escape(g["h1"])}</h1>
    <p class="byline">By <a href="/about/" rel="author">Shams Ullah Baig</a>, Full-Stack Developer &amp; AI Engineer · {len(ordered)} articles · {sum(reading_minutes(x["body"]) for x in ordered)} min total</p>
  </section>
  <div class="grid">
    <article class="content">
      {g["intro"]}
      <nav class="toc" aria-label="Steps in this guide"><strong>The reading path</strong><ol>{toc}</ol></nav>
      {steps}
      <h2 id="faq">Frequently asked questions</h2>
      {faqs}
      <p>Want this done for you? See my <a href="/{svc["slug"]}/">{escape(svc["name"])}</a> service, or <a href="/#contact">get in touch</a>.</p>
    </article>
    <aside class="side">
      <div class="box">
        <h2>About the author</h2>
        <p><a href="/about/">Shams Ullah Baig</a> is a Full-Stack Developer and AI Engineer in Islamabad, Pakistan, with 3+ years building production web apps, AI agents and SEO/AEO-ready sites.</p>
        <a class="btn primary" href="mailto:{EMAIL}">Email me</a>
      </div>
      <div class="box">
        <h2>Related service</h2>
        <p><a href="/{svc["slug"]}/">{escape(svc["name"])}</a></p>
      </div>
      <div class="box">
        <h2>Other guides</h2>
        <ul class="links">{"".join(f'<li><a href="/guides/{o["slug"]}/">{escape(o["h1"])}</a></li>' for o in others)}</ul>
      </div>
    </aside>
  </div>
</main>
"""
    return write(path, head(g["title"], g["desc"], path, f"{SITE}/assets/og.jpg", ld) + body + footer())


def blog_index():
    path = "/blog/"
    trail = [("Home", "/"), ("Blog", path)]
    posts = sorted(POSTS, key=lambda x: x["date"], reverse=True)
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Blog",
                "@id": f"{SITE}/blog/#blog",
                "name": "Shams Ullah Baig's Blog",
                "description": "Answers on SEO, AEO, AI agents and chatbots, and web development from Shams Ullah Baig.",
                "url": f"{SITE}{path}",
                "inLanguage": "en",
                "author": {"@id": PERSON_ID},
                "publisher": {"@id": PERSON_ID},
                "isPartOf": {"@id": f"{SITE}/#website"},
                "dateModified": NOW,
                "blogPost": [{"@id": f"{SITE}/blog/{x['slug']}/#post"} for x in posts],
            },
            {
                "@type": "ItemList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/blog/{x['slug']}/", "name": x["h1"]}
                    for i, x in enumerate(posts)
                ],
            },
            breadcrumb_ld(trail),
        ],
    }
    body = f"""{topbar("blog")}
<main>
  {crumbs(trail)}
  <section class="hero">
    <span class="eyebrow">Blog · Shams Ullah Baig</span>
    <h1 class="title-font metal">SEO, AEO, AI &amp; Web Development Answers</h1>
    <p class="lead">Straight answers to the questions businesses ask about ranking on Google and in AI answers, adding AI chatbots and agents, and building or hiring for web projects.</p>
    <p class="byline">New posts by RSS: <a href="/feed.xml">subscribe to the feed</a> · Free resource: <a href="/claude-skills/">Claude skills directory</a></p>
  </section>
  <h2 class="guides-title">Start here: reading guides</h2>
  <div class="guides">{"".join(f'<a class="guide" href="/guides/{g["slug"]}/"><small>{escape(g["eyebrow"])}</small><strong>{escape(g["h1"])}</strong><span>{sum(len(s[2]) for s in g["steps"])} articles in order</span></a>' for g in GUIDES)}</div>
  <h2 class="guides-title">All articles</h2>
  <div class="posts">{"".join(post_card(x) for x in posts)}</div>
</main>
"""
    return write(path, head("Blog: SEO, AEO, AI & Web Development | Shams Ullah Baig",
                            "Answers on SEO, AEO, AI chatbots and agents, WordPress vs custom sites and hiring developers, from Shams Ullah Baig in Islamabad.",
                            path, f"{SITE}/assets/og.jpg", ld) + body + footer())


def homepage_faq():
    import re
    with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as f:
        html = f.read()
    out = []
    for m in re.finditer(r'<details class="faq[^"]*".*?<h3[^>]*>(.*?)</h3>.*?</summary>(.*?)</details>', html, re.S):
        q = strip_tags(m.group(1)).strip()
        a = re.sub(r"\s+", " ", strip_tags(m.group(2))).strip()
        out.append((unescape(q), unescape(a)))
    return out


def latest_posts(n=3):
    """Newest posts first; posts sharing a date keep their order in POSTS, later ones counted as newer."""
    order = {x["slug"]: i for i, x in enumerate(POSTS)}
    return sorted(POSTS, key=lambda x: (x["date"], order[x["slug"]]), reverse=True)[:n]


def sync_home_posts():
    """Fill the homepage block between <!-- BLOG:START --> and <!-- BLOG:END --> with the latest posts.
    The homepage dateModified is bumped only when the block actually changes."""
    path = os.path.join(ROOT, "index.html")
    html = open(path, encoding="utf-8").read()
    cards = "".join(
        f'\n      <a href="/blog/{x["slug"]}/"><small>{escape(x["tags"][0])} · {reading_minutes(x["body"])} min read</small>'
        f'<h3>{escape(x["h1"])}</h3><span>{escape(x["desc"])}</span></a>'
        for x in latest_posts())
    block = (
        '<!-- BLOG:START -->\n  <div class="home-posts reveal">\n'
        '    <div class="home-posts-head"><h3>Latest Articles</h3><a href="/blog/">All articles &rarr;</a></div>\n'
        f'    <div class="home-posts-grid">{cards}\n    </div>\n  </div>\n  <!-- BLOG:END -->')
    new = re.sub(r"<!-- BLOG:START -->.*?<!-- BLOG:END -->", lambda m: block, html, flags=re.S)
    if new != html:
        new = STAMP.sub(f'"dateModified": "{NOW}"', new, count=1)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
        print("homepage: latest articles updated")


def rss_feed():
    """RSS 2.0 feed of all posts at /feed.xml (newest first). Rewritten only when it changes;
    lastBuildDate is the newest post date, so the file stays stable between builds."""
    from email.utils import format_datetime
    pkt = timezone(timedelta(hours=5))

    def when(iso):
        return format_datetime(datetime.strptime(iso, "%Y-%m-%d").replace(hour=9, tzinfo=pkt))

    posts = latest_posts(len(POSTS))
    items = ""
    for x in posts:
        url = f"{SITE}/blog/{x['slug']}/"
        img = ""
        if x["slug"] in PHOTOS:
            img = (f'\n      <enclosure url="{SITE}/assets/blog/{x["slug"]}.jpg" type="image/jpeg" '
                   f'length="{os.path.getsize(os.path.join(ROOT, "assets", "blog", x["slug"] + ".jpg"))}"/>')
        items += (f"\n    <item>\n      <title>{escape(x['h1'])}</title>\n      <link>{url}</link>\n"
                  f'      <guid isPermaLink="true">{url}</guid>\n      <pubDate>{when(x["date"])}</pubDate>\n'
                  f"      <dc:creator>Shams Ullah Baig</dc:creator>\n"
                  + "".join(f"      <category>{escape(t)}</category>\n" for t in x["tags"])
                  + f"      <description>{escape(x['answer'])}</description>{img}\n    </item>")
    xml = (f'<?xml version="1.0" encoding="UTF-8"?>\n'
           f'<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
           f"  <channel>\n    <title>Shams Ullah Baig: SEO, AEO, AI &amp; Web Development Answers</title>\n"
           f"    <link>{SITE}/blog/</link>\n"
           f'    <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>\n'
           f"    <description>Straight answers on ranking on Google and in AI answers, AI chatbots and agents, and building web and mobile apps, by Shams Ullah Baig, Full-Stack Developer and AI Engineer in Islamabad, Pakistan.</description>\n"
           f"    <language>en</language>\n    <lastBuildDate>{when(posts[0]['date'])}</lastBuildDate>\n"
           f"    <image><url>{SITE}/assets/og.jpg</url><title>Shams Ullah Baig</title><link>{SITE}/blog/</link></image>"
           f"{items}\n  </channel>\n</rss>\n")
    path = os.path.join(ROOT, "feed.xml")
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if xml != old:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(xml)
        print("feed.xml:", len(posts), "posts")


def sync_llms_blog():
    """Rewrite the '## Blog' section of the hand-written llms.txt from POSTS (newest first)."""
    path = os.path.join(ROOT, "llms.txt")
    txt = open(path, encoding="utf-8").read()
    block = "## Blog (answers by Shams Ullah Baig)\n\n" + "".join(
        f"- [{x['h1']}]({SITE}/blog/{x['slug']}/): {x['desc']}\n"
        for x in sorted(POSTS, key=lambda x: x["date"], reverse=True)) + "\n"
    txt = re.sub(r"## Blog \(answers by Shams Ullah Baig\)\n.*?(?=## Optional\n)", lambda m: block, txt, flags=re.S)
    guides = "## Guides (articles in reading order)\n\n" + "".join(
        f"- [{g['h1']}]({SITE}/guides/{g['slug']}/): {g['desc']}\n" for g in GUIDES) + "\n"
    if "## Guides (articles in reading order)" in txt:
        txt = re.sub(r"## Guides \(articles in reading order\)\n.*?(?=## Blog )", lambda m: guides, txt, flags=re.S)
    else:
        txt = txt.replace("## Blog (answers by Shams Ullah Baig)", guides + "## Blog (answers by Shams Ullah Baig)", 1)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)


def llms_full():
    """Plain-text dump of the whole site for AI crawlers, kept in sync with the pages."""
    with open(os.path.join(ROOT, "llms.txt"), encoding="utf-8") as f:
        base = f.read().rstrip()
    t = lambda s: unescape(strip_tags(s))
    parts = [base, "", "---", "", "# Full content", ""]
    parts += ["## About Shams Ullah Baig", f"URL: {SITE}/about/", ""]
    for q, a in ABOUT_FAQ:
        parts += [f"### {q}", t(a), ""]
    parts += ["### Experience"]
    for ti, c, where, when, d in EXPERIENCE:
        parts.append(f"- {ti}, {c} ({where}), {when}: {d}")
    parts.append("")
    parts += ["## Frequently asked questions (homepage)", f"URL: {SITE}/#faq", ""]
    for q, a in homepage_faq():
        parts += [f"### {q}", a, ""]
    for s in SERVICES:
        parts += [f"## Service: {s['name']}", f"URL: {SITE}/{s['slug']}/", "", s["lead"], "",
                  f"### {s['offer_title']}"]
        parts += [f"- {a}: {b}" for a, b in s["offer"]]
        parts += ["", "### How we'll work"] + [f"- {a}: {b}" for a, b in s["process"]]
        parts += ["", f"Tech: {', '.join(s['stack'])}", ""]
        if s.get("sections"):
            sec = re.sub(r"<h2>(.*?)</h2>", lambda m: "\n### " + m.group(1) + "\n", s["sections"])
            sec = re.sub(r"<li>", "- ", sec)
            sec = re.sub(r"</t[hd]>\s*<t[hd]>", " | ", sec)
            sec = re.sub(r"<tr>", "\n", sec)
            parts += [re.sub(r"\n{3,}", "\n\n", t(sec)).strip(), ""]
        parts += ["### FAQ"]
        for q, a in s["faq"]:
            parts += [f"Q: {q}", f"A: {t(a)}", ""]
    for p in PROJECTS:
        parts += [f"## Project: {p['name']}", f"Case study: {SITE}/projects/{p['slug']}/", f"Live site: {p['url']}",
                  f"Type: {p['kind']} · Client: {p['client']} · Role: {p['role']} · Industry: {p['industry']}",
                  f"Tech: {', '.join(p['stack'])}", "", p["lead"], ""]
        parts += p["overview"] + [""]
        parts += ["What he built:"] + [f"- {x}" for x in p["built"]]
        parts += ["Key features:"] + [f"- {x}" for x in p["features"]]
        parts += ["Results:"] + [f"- {x}" for x in p["results"]] + [""]
    parts += ["## Claude skills collections", f"URL: {SITE}/claude-skills/", f"Checked: {CS.CHECKED}", ""]
    for cid, h, intro, items in CS.CATEGORIES:
        parts += [f"### {h}", intro] + [f"- {x['name']} ({x['url']}, {x['license']}): {x['what']} Best for: {x['best']} Install: {x['install']}" for x in items] + [""]
    for g in GUIDES:
        parts += [f"## Guide: {g['h1']}", f"URL: {SITE}/guides/{g['slug']}/", "", t(g["intro"]).strip(), ""]
        for i, (h, intro, slugs) in enumerate(g["steps"]):
            parts += [f"Step {i + 1}: {h}. {intro}"] + [f"- {POST[x]['h1']}: {SITE}/blog/{x}/" for x in slugs]
        parts.append("")
    for x in sorted(POSTS, key=lambda x: x["date"], reverse=True):
        parts += [f"## Article: {x['h1']}", f"URL: {SITE}/blog/{x['slug']}/", f"By Shams Ullah Baig · {x['date']}", "",
                  f"Short answer: {x['answer']}", ""]
        body = re.sub(r"<h2>(.*?)</h2>", lambda m: "\n### " + m.group(1) + "\n", x["body"])
        body = re.sub(r"<li>", "- ", body)
        body = re.sub(r"</t[hd]>\s*<t[hd]>", " | ", body)
        body = re.sub(r"<tr>", "\n", body)
        if x.get("takeaways"):
            parts += ["Key takeaways:"] + [f"- {k}" for k in x["takeaways"]] + [""]
        parts += [re.sub(r"\n{3,}", "\n\n", t(body)).strip(), "", "### FAQ"]
        for q, a in x["faq"]:
            parts += [f"Q: {q}", f"A: {t(a)}", ""]
        if x.get("sources"):
            parts += ["Sources:"] + [f"- {l}: {u}" for l, u in x["sources"]] + [""]
    parts.append(f"Last updated: {TODAY}")
    with open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(parts) + "\n")


def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


def sitemap(paths):
    def lastmod(p):
        return (modified(p) or TODAY)[:10]
    urls = "".join(f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{lastmod(p)}</lastmod>\n  </url>\n" for p in ["/"] + paths)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")


if __name__ == "__main__":
    blog_diagrams.write_all()
    skill_covers.write_all()
    written = ([about_page()] + [project_page(p) for p in PROJECTS] + [service_page(s) for s in SERVICES]
               + [skills_page(), blog_index()] + [guide_page(g) for g in GUIDES] + [post_page(x) for x in POSTS])
    sync_home_posts()
    rss_feed()
    sitemap(written)
    sync_llms_blog()
    llms_full()
    for w in written:
        print("wrote", w)
    print("sitemap.xml:", len(written) + 1, "URLs")
