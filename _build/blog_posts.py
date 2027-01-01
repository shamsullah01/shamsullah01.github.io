"""Blog posts for shamsullahbaig.valour.ai/blog/.

One file per post in _build/posts/<slug>.py, each defining POST = {...}. ORDER lists them;
posts sharing a date keep this order (later = newer).

Each post is written answer-first for AEO: a short direct answer at the top, question-style H2s,
lists and tables AI tools can quote, cited sources, and a FAQ (also emitted as FAQPage schema).
Fields:
  slug, title (<=60 chars), desc (<=158 chars), h1, date (first published, ISO), tags,
  service (slug of the related service page), answer (the short answer, plain text),
  takeaways (optional list of plain-text bullets), updated (optional ISO date of the last real rewrite),
  body (HTML: h2/h3/p/ul/ol/table/blockquote; h2s get ids automatically),
  sources (optional list of (label, url)), faq [(question, answer HTML)]
To add a post: create _build/posts/<slug>.py, add the slug to ORDER, run `python _build/build_pages.py`.
"""
import os

ORDER = [
    "what-is-aeo-answer-engine-optimization",
    "what-is-llms-txt",
    "wordpress-vs-custom-website-tour-operators",
    "add-ai-chatbot-trained-on-your-documents",
    "hire-full-stack-developer-pakistan-checklist",
    "fix-search-console-canonical-cloudflare-404",
    "ai-agent-vs-chatbot",
    "how-to-show-up-in-google-ai-overviews",
    "schema-markup-for-small-businesses",
    "change-domain-without-losing-seo",
    "nextjs-vs-react-business-website",
    "ai-agents-for-tour-operators",
    "geo-vs-aeo-vs-seo",
    "aeo-strategy-step-by-step",
    "keyword-research-for-aeo",
    "how-to-measure-aeo-geo-success",
    "what-is-an-seo-audit",
    "google-search-console-vs-google-analytics",
    "types-of-ai-agents",
    "website-structure-for-aeo",
    "saas-startup-hire-outsource-or-ai",
    "gpt-6-3-astra-for-coding",
    "claude-opus-5-6-for-coding",
    "aeo-troubleshooting-not-cited-by-ai",
    "gemini-helium-for-business",
    "malicious-ai-agent-skills-mcp-security",
    "ai-shopping-agents-agentic-commerce",
    "amazon-ergo-open-weight-model",
    "google-ask-for-me-ai-calling-businesses",
    "ai-agent-guardrails-aws-greenlight",
    "best-claude-skills-for-website-design",
]

_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "posts")


def _load(slug):
    ns = {}
    with open(os.path.join(_DIR, f"{slug}.py"), encoding="utf-8") as f:
        exec(compile(f.read(), f"posts/{slug}.py", "exec"), ns)
    post = ns["POST"]
    assert post["slug"] == slug, slug
    return post


POSTS = [_load(s) for s in ORDER]
