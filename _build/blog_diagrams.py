"""Original SVG diagrams for the blog, one per post, styled like the site.

Run: python3 _build/blog_diagrams.py  ->  writes assets/blog/<slug>-diagram.svg
Each entry in DIAGRAMS picks a template (grid, compare, flow, stack) and gives its text.
build_pages.py reads DIAGRAMS for the alt text and inserts the image into the post.
"""
import math
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "blog")

W, H = 960, 540
BG, CARD, LINE = "#0b1626", "#12233a", "#24405f"
ACCENT, LIGHT, MUTED, WHITE = "#2a8cff", "#9fc9f5", "#9fb0c3", "#ffffff"
HEAD_FONT = "Oswald, 'Arial Narrow', Arial, sans-serif"
BODY_FONT = "Montserrat, 'Helvetica Neue', Arial, sans-serif"
COL_COLORS = ["#1f6fb8", "#2a8cff", "#26a641", "#b8860b"]


def wrap(text, width, fs, ratio=0.55):
    per = max(6, int(width / (fs * ratio)))
    lines, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > per:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return lines


def text(x, y, s, fs, fill=WHITE, weight=400, font=BODY_FONT, anchor="start", width=None, lh=1.3, ratio=0.55):
    """Multi-line text; returns (svg, height used)."""
    lines = wrap(s, width, fs, ratio) if width else [s]
    tsp = "".join(f'<tspan x="{x:.1f}" dy="{0 if i == 0 else fs * lh:.1f}">{escape(l)}</tspan>' for i, l in enumerate(lines))
    svg = f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{fs}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{tsp}</text>'
    return svg, fs * lh * len(lines)


def frame(title, inner):
    head = text(40, 60, title.upper(), 27, WHITE, 600, HEAD_FONT, ratio=0.5)[0]
    foot = text(W - 40, H - 16, "shamsullahbaig.valour.ai", 12, "#5f7590", anchor="end")[0]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(title)}">'
            f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{ACCENT}"/></marker>'
            f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f2036"/><stop offset="1" stop-color="{BG}"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/>'
            f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{LINE}"/>'
            f'<rect x="40" y="74" width="56" height="3" fill="{ACCENT}"/>'
            + head + inner + foot + "</svg>")


def card(x, y, w, h, stroke=LINE, fill=CARD):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="8" fill="{fill}" stroke="{stroke}"/>'


def badge(cx, cy, label, check=False):
    fill = "#26a641" if check else ACCENT
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="15" fill="{fill}"/>'
            + text(cx, cy + 5.5, "✓" if check else str(label), 15, WHITE, 700, BODY_FONT, "middle")[0])


def grid(spec):
    items, cols = spec["items"], spec.get("cols", 2)
    rows = math.ceil(len(items) / cols)
    top, bottom, gap = 104, 500, 12
    cw = (W - 80 - (cols - 1) * gap) / cols
    ch = (bottom - top - (rows - 1) * gap) / rows
    out = ""
    for i, (head, sub) in enumerate(items):
        r, c = divmod(i, cols)
        x, y = 40 + c * (cw + gap), top + r * (ch + gap)
        out += card(x, y, cw, ch)
        out += badge(x + 26, y + ch / 2, i + 1, spec.get("check"))
        tx, tw = x + 52, cw - 66
        hs, hh = text(tx, 0, head, 18, WHITE, 600, BODY_FONT, width=tw)
        ss, sh = text(tx, 0, sub, 14.5, MUTED, 400, BODY_FONT, width=tw) if sub else ("", 0)
        block = hh + (sh + 2 if sub else 0)
        y0 = y + (ch - block) / 2 + 15
        out += hs.replace(f'y="0.0"', f'y="{y0:.1f}"', 1)
        if sub:
            out += ss.replace(f'y="0.0"', f'y="{y0 + hh + 1:.1f}"', 1)
    return out


def compare(spec):
    cols, labels = spec["cols"], spec.get("rows")
    n, nrows = len(cols), len(cols[0][1])
    top, bottom, gap = 104, 500, 10
    lw = 150 if labels else 0
    x0 = 40 + (lw + gap if labels else 0)
    cw = (W - 40 - x0 - (n - 1) * gap) / n
    hh = 46
    rh = (bottom - top - hh - gap - (nrows - 1) * gap) / nrows
    out = ""
    for j, (name, cells) in enumerate(cols):
        x = x0 + j * (cw + gap)
        col = spec.get("colors", COL_COLORS)[j % 4]
        out += f'<rect x="{x:.1f}" y="{top}" width="{cw:.1f}" height="{hh}" rx="8" fill="{col}"/>'
        out += text(x + cw / 2, top + 30, name.upper(), 20, WHITE, 600, HEAD_FONT, "middle", ratio=0.5)[0]
        for i, cell in enumerate(cells):
            y = top + hh + gap + i * (rh + gap)
            out += card(x, y, cw, rh)
            s, th = text(x + 16, 0, cell, 15.5, WHITE if not labels else "#dbe6f2", 400, BODY_FONT, width=cw - 30)
            out += s.replace('y="0.0"', f'y="{y + (rh - th) / 2 + 15:.1f}"', 1)
    if labels:
        for i, lab in enumerate(labels):
            y = top + hh + gap + i * (rh + gap)
            s, th = text(40, 0, lab.upper(), 14, LIGHT, 600, BODY_FONT, width=lw - 10)
            out += s.replace('y="0.0"', f'y="{y + (rh - th) / 2 + 12:.1f}"', 1)
    return out


def flow(spec):
    items = spec["items"]
    n = len(items)
    per_row = n if n <= 5 else math.ceil(n / 2)
    rows = math.ceil(n / per_row)
    top, bottom, gapx, gapy = 110, 500, 34, 44
    bw = (W - 80 - (per_row - 1) * gapx) / per_row
    bh = (bottom - top - (rows - 1) * gapy) / rows
    if rows == 1:
        bh = 260
        top = top + (bottom - top - bh) / 2
    out, centers = "", []
    for i, (head, sub) in enumerate(items):
        r, c = divmod(i, per_row)
        x, y = 40 + c * (bw + gapx), top + r * (bh + gapy)
        centers.append((x, y))
        out += card(x, y, bw, bh, stroke="#2f5a86")
        out += badge(x + 24, y + 26, i + 1)
        out += text(x + 16, y + 72, head, 18, WHITE, 600, BODY_FONT, width=bw - 26)[0]
        hs = len(wrap(head, bw - 26, 18)) * 18 * 1.3
        out += text(x + 16, y + 78 + hs, sub, 14.5, MUTED, 400, BODY_FONT, width=bw - 28)[0]
    for i in range(n - 1):
        (x1, y1), (x2, y2) = centers[i], centers[i + 1]
        if abs(y1 - y2) < 1:
            out += f'<line x1="{x1 + bw + 4:.1f}" y1="{y1 + bh / 2:.1f}" x2="{x2 - 6:.1f}" y2="{y2 + bh / 2:.1f}" stroke="{ACCENT}" stroke-width="2.5" marker-end="url(#ah)"/>'
        else:
            mid = y1 + bh + gapy / 2
            out += (f'<path d="M{x1 + bw / 2:.1f},{y1 + bh + 3:.1f} V{mid:.1f} H{x2 + bw / 2:.1f} V{y2 - 6:.1f}" fill="none" '
                    f'stroke="{ACCENT}" stroke-width="2.5" marker-end="url(#ah)"/>')
    return out


def stack(spec):
    blocks = spec["blocks"]
    top, bottom, gap = 104, 500, 8
    px, pw = 40, 400
    total = sum(b[2] for b in blocks)
    unit = (bottom - top - (len(blocks) - 1) * gap) / total
    out = card(px - 8, top - 8, pw + 16, bottom - top + 16, stroke="#2f5a86", fill="#0e1b2e")
    y = top
    for label, note, weight, kind in blocks:
        h = weight * unit
        fill = {"h1": "#1f6fb8", "answer": "#173a5e", "h2": CARD, "faq": "#143d24", "links": "#2a2412"}.get(kind, CARD)
        out += card(px, y, pw, h, fill=fill)
        out += text(px + 16, y + h / 2 + 6, label, 16, WHITE, 600, BODY_FONT, width=pw - 30)[0]
        cy = y + h / 2
        out += f'<line x1="{px + pw + 10}" y1="{cy:.1f}" x2="500" y2="{cy:.1f}" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="4 4"/>'
        out += f'<circle cx="500" cy="{cy:.1f}" r="4" fill="{ACCENT}"/>'
        s, th = text(516, 0, note, 16, "#dbe6f2", 400, BODY_FONT, width=400)
        out += s.replace('y="0.0"', f'y="{cy - th / 2 + 12:.1f}"', 1)
        y += h + gap
    return out


TEMPLATES = {"grid": grid, "compare": compare, "flow": flow, "stack": stack}

DIAGRAMS = {
    "what-is-aeo-answer-engine-optimization": dict(
        t="grid", title="8 steps to get cited by AI assistants", cols=2, items=[
            ("Allow AI crawlers", "robots.txt, CDN and firewall"), ("Get indexed", "Google and Bing, plus IndexNow"),
            ("State the basics", "Who, what, where, in plain text"), ("Answer first", "Question heading, direct answer"),
            ("Add FAQs", "Match how people prompt AI"), ("Add structured data", "JSON-LD schema"),
            ("Publish llms.txt", "A summary of your site for AI"), ("Be consistent off-site", "Same name and link everywhere")]),
    "what-is-llms-txt": dict(
        t="compare", title="robots.txt vs sitemap.xml vs llms.txt", rows=["Written for", "What it says", "Format"], cols=[
            ("robots.txt", ["All crawlers", "Which parts of the site may be crawled", "Plain-text rules"]),
            ("sitemap.xml", ["Search engines", "Which URLs exist and when they changed", "XML"]),
            ("llms.txt", ["AI assistants", "Who you are and your key pages", "Markdown"])]),
    "wordpress-vs-custom-website-tour-operators": dict(
        t="compare", title="WordPress vs custom website for tour operators", rows=["Launch cost", "Running cost", "Speed", "Editing", "AI features"], cols=[
            ("WordPress", ["Cheaper up front", "Hosting, premium plugins and upkeep", "Slowed by theme and plugins", "Familiar editor", "Chatbot add-ons"]),
            ("Custom (Next.js)", ["Costs more to build", "Low-cost hosting, little upkeep", "Usually clearly faster", "Admin panel or headless CMS", "Deep links to trips, enquiries and WhatsApp"])]),
    "add-ai-chatbot-trained-on-your-documents": dict(
        t="flow", title="How a chatbot trained on your documents works", items=[
            ("Collect", "FAQs, prices, policies, hours"), ("Chunk & embed", "Short passages turned into vectors"),
            ("Store", "Vector database: Pinecone, FAISS, Chroma"), ("Retrieve", "Find the passages closest to the question"),
            ("Generate", "The model answers only from those passages"), ("Act", "Capture a lead, book, or hand to a person")]),
    "hire-full-stack-developer-pakistan-checklist": dict(
        t="grid", title="Checklist: hiring a full-stack developer", cols=2, check=True, items=[
            ("Live work", "Production apps you can open"), ("Stack fit", "React/Next.js, Node.js, TypeScript"),
            ("Back-end depth", "Auth, databases, APIs, security"), ("Communication", "Weekly demos and updates"),
            ("Ownership", "Code, domain and hosting in your name"), ("Written scope", "Features, milestones, payments"),
            ("Small paid start", "A one or two week milestone"), ("After launch", "Bugs, hosting and changes agreed")]),
    "fix-search-console-canonical-cloudflare-404": dict(
        t="compare", title="Search Console issues and their fixes", rows=["Issue", "Cause", "Fix"], cols=[
            ("Duplicate canonical", ["Google chose different canonical than user", "Old domain, http or www versions still live", "301 every version to one URL; align canonicals, sitemap, links"]),
            ("404 email-protection", ["404 on /cdn-cgi/l/email-protection", "Cloudflare Email Obfuscation links", "Wrap pages in email_off or turn the feature off"]),
            ("Redirects to http://", ["Redirects point to http, not https", "Cloudflare SSL set to Flexible", "Set SSL to Full and enable Always Use HTTPS"])]),
    "ai-agent-vs-chatbot": dict(
        t="compare", title="AI agent vs chatbot", rows=["Main job", "Connections", "Example", "Worst case", "Build effort"], cols=[
            ("Chatbot", ["Answers questions", "Your content", "“What are your opening hours?”", "A wrong answer", "Quicker to build"]),
            ("AI agent", ["Answers and takes actions", "Your content plus calendar, CRM, booking", "“Book me in for Thursday afternoon”", "A wrong action, so it needs limits", "More work: each integration is tested"])]),
    "how-to-show-up-in-google-ai-overviews": dict(
        t="grid", title="Checklist: get cited in Google AI Overviews", cols=2, check=True, items=[
            ("Be indexed", "Check URL Inspection"), ("Don't block snippets", "No nosnippet on key pages"),
            ("Answer first", "Question heading, direct answer"), ("Cover follow-ups", "Answer the related questions"),
            ("Be specific", "Numbers, examples, first-hand facts"), ("Show who wrote it", "Authors, about page, schema"),
            ("Fast and mobile-friendly", "Good page experience"), ("Earn mentions", "Links from trusted sites")]),
    "schema-markup-for-small-businesses": dict(
        t="grid", title="Which schema goes on which page", cols=2, items=[
            ("Organization / LocalBusiness", "Homepage: name, logo, address, phone"), ("WebSite", "Homepage: your site name"),
            ("BreadcrumbList", "Inner pages: position in the site"), ("Service / Product", "Offer pages: what you sell"),
            ("Person", "About and author pages"), ("BlogPosting", "Blog posts: headline, author, dates"),
            ("FAQPage", "Pages with a visible FAQ"), ("Test it", "Rich Results Test and Schema Validator")]),
    "change-domain-without-losing-seo": dict(
        t="compare", title="Changing domain without losing SEO", cols=[
            ("1. Before", ["List every old URL", "Map each old URL to its new URL", "Verify the new domain in Search Console", "Record current traffic and queries"]),
            ("2. During", ["301 redirect page to page", "Update canonicals and internal links", "Publish a new-domain sitemap", "One HTTPS version, no chains"]),
            ("3. After", ["Use Change of Address", "Submit sitemap, request indexing", "Update profiles and directories", "Keep redirects a year or more"])]),
    "nextjs-vs-react-business-website": dict(
        t="compare", title="Next.js vs React for a business website", rows=["SEO & AI crawlers", "Speed", "Routing", "Hosting", "Complexity"], cols=[
            ("Next.js", ["Full HTML for every page", "Pre-built or server-rendered pages", "File-based routing built in", "Static export, Vercel, AWS or Node.js", "More concepts to learn"]),
            ("Plain React", ["Depends on crawlers running JavaScript", "Renders in the browser", "Needs a router library", "Static files, host anywhere", "Simpler for internal apps"])]),
    "ai-agents-for-tour-operators": dict(
        t="flow", title="How an AI agent handles a traveller's enquiry", items=[
            ("Traveller asks", "On your website or WhatsApp, any hour"), ("Answers from your trips", "Itineraries, prices, seasons, visas"),
            ("Recommends a tour", "Based on dates, interests and budget"), ("Captures the lead", "Name, dates, group size, WhatsApp"),
            ("Hands to your team", "For custom quotes and payments")]),
    "geo-vs-aeo-vs-seo": dict(
        t="compare", title="SEO vs AEO vs GEO", rows=["Goal", "Where it shows", "Success metric"], cols=[
            ("SEO", ["Rank a page", "Search results list", "Rankings and clicks"]),
            ("AEO", ["Be the direct answer", "Snippets, People also ask, voice, AI", "Answers and citations"]),
            ("GEO", ["Be cited by generative AI", "ChatGPT, Perplexity, Gemini, AI Overviews", "Mentions and AI referral visits"])]),
    "aeo-strategy-step-by-step": dict(
        t="flow", title="AEO strategy in 7 steps", items=[
            ("Make it reachable", "Crawlers allowed, sitemap submitted"), ("Collect questions", "From customers and keyword tools"),
            ("Map to pages", "One question cluster, one page"), ("Write answer-first", "Question headings, direct answers"),
            ("Schema & llms.txt", "Remove guesswork for machines"), ("Earn mentions", "Consistent profiles and links"),
            ("Measure & repeat", "Citations, AI visits, branded search")]),
    "keyword-research-for-aeo": dict(
        t="flow", title="Keyword research for AEO", items=[
            ("Customer questions", "Emails, calls, WhatsApp, proposals"), ("Keyword tool", "Questions tab, AI Overview filter, KD 30 or less"),
            ("Ask the AI tools", "See who ChatGPT and Perplexity cite"), ("Search Console & Bing", "Queries with impressions, few clicks"),
            ("Cluster & map", "One page per question group")]),
    "how-to-measure-aeo-geo-success": dict(
        t="grid", title="6 KPIs for AEO and GEO success", cols=3, items=[
            ("AI referral traffic", "chatgpt.com, perplexity.ai, gemini in GA4"), ("Google AI visibility", "AI impressions in Search Console"),
            ("Copilot citations", "Bing Webmaster Tools AI report"), ("Citation rate", "Cited for your target questions?"),
            ("Share of voice", "Your mentions vs competitors"), ("AI-sourced leads", "“How did you find us?”")]),
    "what-is-an-seo-audit": dict(
        t="grid", title="The 25-point SEO audit at a glance", cols=1, check=True, items=[
            ("Indexing (1-5)", "Search Console, sitemap, robots.txt, canonicals"),
            ("Technical (6-11)", "Broken links, redirects, HTTPS, Core Web Vitals, images"),
            ("On-page (12-17)", "Titles, descriptions, one H1, answer-first, FAQs"),
            ("Structured data (18-21)", "Organization, Service, FAQPage, Breadcrumb, tested"),
            ("Authority & AI (22-25)", "Internal links, consistent profiles, llms.txt, Business Profile")]),
    "google-search-console-vs-google-analytics": dict(
        t="compare", title="Search Console vs Google Analytics", rows=["Answers", "When", "Sources", "Shows", "Setup"], cols=[
            ("Search Console", ["How does Google see my site?", "Before the click", "Google Search only", "Queries, impressions, position, errors", "Verify ownership"]),
            ("Google Analytics", ["What do visitors do on my site?", "After the click", "Every traffic source", "Pages, engagement, conversions", "Install a tracking tag"])]),
    "types-of-ai-agents": dict(
        t="grid", title="The 5 classic types of AI agents", cols=1, items=[
            ("Simple reflex", "If-then rules, no memory: a thermostat"),
            ("Model-based reflex", "Keeps a picture of the world: a robot vacuum"),
            ("Goal-based", "Picks actions that reach a goal: “book this lead”"),
            ("Utility-based", "Weighs which outcome is best: the best time slot"),
            ("Learning", "Improves from feedback: recommendations")]),
    "website-structure-for-aeo": dict(
        t="stack", title="Anatomy of an AEO-ready page", blocks=[
            ("H1: the page topic", "One H1, in the words people search", 1, "h1"),
            ("Direct answer (40-60 words)", "Answers the main question on its own", 1.3, "answer"),
            ("H2: a real question", "Answer in the first one or two sentences", 1, "h2"),
            ("H2: a real question", "Then detail, lists, numbers and caveats", 1, "h2"),
            ("FAQ + FAQPage schema", "Cost, time, how it works, how to start", 1.3, "faq"),
            ("Links: service & case studies", "Tells crawlers how topics connect", 1, "links")]),
    "saas-startup-hire-outsource-or-ai": dict(
        t="flow", title="Who should build your SaaS, stage by stage", items=[
            ("Idea", "AI or no-code prototype to test demand"), ("MVP", "One senior full-stack developer using AI tools"),
            ("Early revenue", "Keep them, add one or two developers"), ("Scaling", "Build the in-house team on a clean codebase")]),
    "aeo-troubleshooting-not-cited-by-ai": dict(
        t="flow", title="AEO troubleshooting: check in this order", items=[
            ("Access", "AI crawlers allowed: robots.txt, Cloudflare"), ("Indexing", "Indexed in Google and Bing"),
            ("Answer", "Direct answer under a question heading"), ("Ranking", "Page ranks in normal search"),
            ("Authority", "Other sites mention you")]),
    "gemini-helium-for-business": dict(
        t="compare", title="Gemini Helium vs Gemini Hydrogen", rows=["Price per 1M tokens", "Intelligence index", "Agent cost per task", "Long context test", "Best for"], cols=[
            ("Gemini Helium", ["$1.50 in / $7.50 out", "55", "$1.25", "86.8%", "Sub-agents, high-volume work"]),
            ("Gemini Hydrogen", ["$1.50 in / $7.50 out", "50", "$2.42", "58.5%", "Replaced by Helium"])]),
    "ai-shopping-agents-agentic-commerce": dict(
        t="grid", title="Get your products picked by AI shopping agents", cols=2, check=True, items=[
            ("Product schema", "Price, stock, shipping, returns"), ("Merchant Center feed", "Google Shopping, AI Mode, Gemini"),
            ("Facts, not slogans", "Sizes, specs, compatibility"), ("FAQ on the page", "Answer buyer questions"),
            ("Clear policies", "Shipping and returns in text"), ("Let AI crawlers in", "robots.txt and Cloudflare"),
            ("Reviews and mentions", "What other sites say"), ("Agent programmes", "Agentic Commerce Protocol")]),
    "amazon-ergo-open-weight-model": dict(
        t="compare", title="Amazon Ergo: Bedrock or self-host?", rows=["Cost", "Setup", "Data location", "Fine-tuning", "Best for"], cols=[
            ("Amazon Bedrock", ["$1 in / $3 out per 1M", "Minutes, pay per use", "AWS region you choose", "Limited", "Testing and most businesses"]),
            ("Self-host", ["Your own GPUs", "626 GB+ in GPU memory", "Your own servers", "Full, with BF16 weights", "Strict data rules, high volume"])]),
    "google-ask-for-me-ai-calling-businesses": dict(
        t="flow", title="How Google Ask for Me calls your business", items=[
            ("Search", "\"pet groomers near me\""), ("Have AI check pricing", "Searcher describes the job"),
            ("Google's AI calls", "Asks price and availability"), ("Summary", "Searcher sees who answered"),
            ("Booking", "Clear, fast answers win")]),
    "ai-agent-guardrails-aws-greenlight": dict(
        t="compare", title="Prompt rules vs enforced guardrails", rows=["Where the rule lives", "Can the agent skip it?", "Prompt injection", "Audit trail", "Best for"], cols=[
            ("Rules in the prompt", ["In the model's instructions", "Yes, sometimes", "Can override it", "Only if you add logs", "Tone and low-risk tasks"]),
            ("Enforced guardrails", ["Gateway or tool code", "No, the call is blocked", "Blocked at the tool", "Every call checked", "Money, data, legal steps"])]),
    "best-claude-skills-for-website-design": dict(
        t="flow", title="My Claude skill stack for a business website", items=[
            ("Plan", "site-architecture"), ("Direction", "frontend-design"),
            ("Build", "react-best-practices"), ("Review", "Impeccable + guidelines"),
            ("Test", "webapp-testing")]),
    "malicious-ai-agent-skills-mcp-security": dict(
        t="grid", title="Install AI agent skills and MCP safely", cols=2, check=True, items=[
            ("Verify the publisher", "Original author, not a lookalike"), ("Read it first", "Scripts, downloads, executables"),
            ("Ignore stars", "Popularity was faked"), ("Test in isolation", "No passwords, keys or real data"),
            ("Keep secrets out", "Short-lived, limited tokens"), ("Keep approvals on", "Ask before running commands"),
            ("Keep an inventory", "Source, version, install date"), ("Watch skill folders", "Alert on files you didn't add")]),
    "gpt-6-3-astra-for-coding": dict(
        t="grid", title="What GPT-6.3 Astra adds for developers", cols=3, items=[
            ("Persistent mode", "One task can run up to 24 hours"), ("Your conventions", "Follows existing project patterns"),
            ("Fixes failing tests", "Investigates causes on its own"), ("Audio & video input", "Reads screen recordings directly"),
            ("25% faster API", "Standard and fast modes"), ("Same price", "$8 input, $40 output per 1M")]),
    "claude-opus-5-6-for-coding": dict(
        t="flow", title="A safe coding workflow with Claude Opus 5.6", items=[
            ("Plan first", "Read the code, agree the approach"), ("Ticket-sized task", "One feature or bug, clear done"),
            ("Give it a check", "Failing test, build or screenshot"), ("Set the effort", "Medium by default, xhigh for hard bugs"),
            ("Review the diff", "Run it, check auth, payments, data")]),
}


def alt(slug):
    d = DIAGRAMS[slug]
    if d["t"] == "compare":
        parts = "; ".join(f"{name}: " + ", ".join(cells) for name, cells in d["cols"])
    elif d["t"] == "stack":
        parts = "; ".join(f"{b[0]} ({b[1]})" for b in d["blocks"])
    else:
        parts = "; ".join(f"{h} ({s})" for h, s in d["items"])
    return f"Diagram: {d['title']}. {parts}."


def render(slug):
    d = DIAGRAMS[slug]
    return frame(d["title"], TEMPLATES[d["t"]](d))


def write_all():
    os.makedirs(OUT, exist_ok=True)
    for slug in DIAGRAMS:
        path = os.path.join(OUT, f"{slug}-diagram.svg")
        svg = render(slug)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if svg != old:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(svg)
            print("wrote", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    write_all()
