POST = {
    'slug': 'gpt-6-3-astra-for-coding',
    'title': "GPT-6.3 Astra for Coding: What's New and How to Use It",
    'desc': "What GPT-6.3 Astra (OpenAI's Astra 6 model) changes for coding and work: persistent mode, benchmarks, pricing, and a practical workflow for developers.",
    'h1': 'GPT-6.3 Astra (Astra 6) for Coding and Work: What Is New and How to Use It',
    'date': '2026-12-28',
    'tags': ['AI coding', 'OpenAI', 'LLM', 'AI'],
    'service': 'hire-full-stack-developer',
    'answer': "GPT-6.3 Astra is OpenAI's flagship model in the GPT-6 Astra family, released on 11 December 2026. For coding it adds persistent mode, which lets one task run for hours (up to 24 in the API), better respect for a project's existing conventions and stronger test fixing. It costs $8 per million input tokens and $40 per million output tokens, and it is available in ChatGPT, Codex and the API.",
    'takeaways': [
        'GPT-6.3 Astra (API id gpt-6.3-astra) is the newest model in OpenAI\'s GPT-6 Astra family, often searched as "Astra 6".',
        'Persistent mode in Codex and the Responses API lets one hard task run for hours, revising its approach between attempts.',
        'OpenAI reports 67.3% on Terminal-Bench 4.1 and 89.6% on Vals Code Migration, ahead of the models it compared.',
        'Pricing is unchanged from GPT-6.2 Astra: $8 input, $0.40 cached input and $40 output per million tokens.',
        'It still needs a human in the loop: clear tasks, tests that prove the result, and a review of every diff before it ships.',
    ],
    "body": """
<h2>What is GPT-6.3 Astra?</h2>
<p>GPT-6.3 Astra is OpenAI's most capable model for professional work, coding and agents at the time of writing. It is the third update to the <strong>GPT-6 Astra</strong> family, which OpenAI launched in September 2026. Many people search for it as "Astra 6"; the official names are GPT-6 Astra, GPT-6.2 Astra and now GPT-6.3 Astra.</p>
<p>OpenAI <a href="https://openai.com/index/introducing-gpt-6-3-astra/" rel="noopener" target="_blank">released GPT-6.3 Astra on 11 December 2026</a>, less than a month after GPT-6.2 Astra. It is rolling out in ChatGPT and Codex for Plus, Pro, Business, Edu and Enterprise users, and in the API as <code>gpt-6.3-astra</code>.</p>
<p>This article covers what changed for developers, what OpenAI's own numbers show, how much it costs, and a workflow for getting good code out of it. For the Anthropic side, read my companion post on <a href="/blog/claude-opus-5-6-for-coding/">Claude Opus 5.6 for coding</a>.</p>

<p style="display:flex;align-items:center;gap:14px"><img src="/assets/logos/chatgpt.svg" alt="ChatGPT logo" width="48" height="48" style="display:inline-block;flex:none;border-radius:11px"><span>GPT-6.3 Astra is available in ChatGPT, Codex and the OpenAI API.</span></p>

<h2>What is new in GPT-6.3 Astra compared with GPT-6.2 Astra?</h2>
<p>The update is less about raw intelligence and more about how long the model can work, how fast it answers and what it can perceive.</p>
<table>
<thead>
<tr><th>Change</th><th>What it means for developers</th></tr>
</thead>
<tbody>
<tr><td>Persistent mode</td><td>One request can run for hours on a hard problem, revising its assumptions between attempts (Codex and Responses API)</td></tr>
<tr><td>25% faster API</td><td>Standard and fast modes both serve faster; OpenAI calls it its fastest frontier model</td></tr>
<tr><td>3x ChatGPT usage</td><td>Plus, Pro and Business users get three times the Astra usage of GPT-6.2 Astra</td></tr>
<tr><td>Native audio and video</td><td>Reads screen recordings and audio directly, not just transcripts or still frames</td></tr>
<tr><td>Better at conventions</td><td>Follows a project's existing patterns more closely and investigates failing tests on its own</td></tr>
<tr><td>Better front-end design</td><td>Reviewers preferred its websites in nearly four of five comparisons across 855 prompts</td></tr>
<tr><td>Same price</td><td>$8 input, $0.40 cached input and $40 output per million tokens</td></tr>
</tbody>
</table>

<h2>How does GPT-6.3 Astra help with coding?</h2>
<p>Coding is where most of the improvements land. Four are worth knowing about.</p>
<h3>1. Persistent mode for long, hard tasks</h3>
<p>Normally a model gets one reasoning pass per request. <strong>Persistent mode</strong> gives it far more time on a single task. In OpenAI's <a href="https://developers.openai.com/api/docs/guides/latest-model" rel="noopener" target="_blank">developer guide</a>, a run can last up to 24 hours on hard coding, science and game problems, and the model applies what it learned from each attempt to the next. OpenAI reports that persistent mode raised its score on KernelGen 1P, a GPU-kernel benchmark, from 60.8% to 76.5%.</p>
<p>It suits work with a clear finish line that a test can check: a slow function to optimize, a flaky test suite, a library port. It is the wrong tool for a vague request, because the model will spend hours on the wrong goal.</p>
<h3>2. Respecting your codebase</h3>
<p>OpenAI says GPT-6.3 Astra follows a project's existing conventions more closely. In practice this is what decides whether AI code is usable: a correct change that ignores your folder structure, naming and error handling still has to be rewritten.</p>
<h3>3. Fixing failing tests on its own</h3>
<p>The model is better at investigating a failing test, finding the cause and fixing it without step-by-step direction. OpenAI's example is translating game shaders from DirectX and Vulkan to Apple's Metal, a job that involves many small, checkable failures.</p>
<h3>4. Front-end and design work</h3>
<p>In OpenAI's own comparison of 855 website prompts, reviewers preferred GPT-6.3 Astra's sites in nearly four of five cases. Native video input also means you can show it a screen recording of a bug instead of describing it.</p>

<h2>How does GPT-6.3 Astra score on coding benchmarks?</h2>
<p>These are OpenAI's published results against the competitors it chose. Vendor benchmarks use the vendor's own setup, so treat them as a guide, not a verdict.</p>
<table>
<thead>
<tr><th>Benchmark</th><th>GPT-6.3 Astra</th><th>Claude Opus 5.5</th><th>Claude Fable 5.2</th><th>Gemini 4 Neon</th></tr>
</thead>
<tbody>
<tr><td>Terminal-Bench 4.1 (agentic coding)</td><td>67.3%</td><td>65.8%</td><td>65.8%</td><td>61.2%</td></tr>
<tr><td>FrontierCode-AA 2.0</td><td>48.4%</td><td>46.9%</td><td>48.8%</td><td>44.4%</td></tr>
<tr><td>Vals Code Migration v1.1</td><td>89.6%</td><td>80.5%</td><td>85.8%</td><td>75.8%</td></tr>
<tr><td>Terminal-Bench-Science 0.1</td><td>78.9%</td><td>63.3%</td><td>74.6%</td><td>70.5%</td></tr>
<tr><td>Data science (OpenAI internal)</td><td>51.0%</td><td>38.9%</td><td>43.5%</td><td>45.7%</td></tr>
</tbody>
</table>
<p>Two caveats. First, the table predates <strong>Claude Opus 5.6</strong>, released on 21 December 2026, for which Anthropic reports 73.0% on Terminal-Bench 4.1. Second, the same model can score differently depending on who runs the test: Anthropic reports 69.2% on Terminal-Bench 4.1 for Opus 5.5, where OpenAI's table shows 65.8%. Compare models on your own tasks before you commit.</p>

<h2>What else can GPT-6.3 Astra do besides coding?</h2>
<p>The GPT-6 Astra family was built for professional work as much as code. OpenAI's results and customer reports point to these uses:</p>
<ul>
<li><strong>Documents and research:</strong> Hebbia reported GPT-6 Astra followed briefs 17% more faithfully and sourced claims 19% more often than the next-best model.</li>
<li><strong>Spreadsheets and finance:</strong> OpenAI says GPT-6 Astra completes Financial Modeling World Cup challenges about four times as fast as the winning human, and GPT-6.3 Astra scores 64.7% on Julius DeepFinance.</li>
<li><strong>Legal work:</strong> 17.5% on the Harvey Legal Agent Benchmark, against 7.2% for Fable 5.2 and 4.2% for Opus 5.5 in OpenAI's table. Low absolute scores show how hard these agent tasks still are.</li>
<li><strong>Audio and video:</strong> summarizing meetings, reviewing product demos and reading screen recordings directly.</li>
<li><strong>Computer use:</strong> working in apps without an API through ChatGPT Work and Codex, with admin controls that can require approval for consequential actions.</li>
</ul>

<h2>How much does GPT-6.3 Astra cost?</h2>
<p>API pricing is the same as GPT-6.2 Astra. A typical coding request reads much more than it writes, so cached input makes a big difference on long sessions.</p>
<table>
<thead>
<tr><th>Token type</th><th>Price per million tokens</th></tr>
</thead>
<tbody>
<tr><td>Input</td><td>$8.00</td></tr>
<tr><td>Cached input</td><td>$0.40</td></tr>
<tr><td>Output</td><td>$40.00</td></tr>
</tbody>
</table>
<p>For comparison, Claude Opus 5.6 lists at $4 input and $20 output, and Claude Sonnet 5.6 at $2 and $10. Price per token is not price per task, though: a model that finishes in fewer turns can cost less overall. Check the live <a href="https://platform.openai.com/docs/pricing" rel="noopener" target="_blank">OpenAI pricing page</a> before budgeting, because prices change.</p>

<h2>How should developers use GPT-6.3 Astra for coding?</h2>
<p>The model is strong, but results still depend on how you set up the task. This is the workflow I recommend:</p>
<ol>
<li><strong>Write the task like a ticket.</strong> State the goal, the files involved, what "done" means and what not to touch.</li>
<li><strong>Give it a way to check itself.</strong> OpenAI's guidance is to define how results are verified. A failing test, a build command or a screenshot to match works better than "make it better".</li>
<li><strong>Remove old prompt rules.</strong> OpenAI suggests removing broad style and formatting instructions one at a time and testing each change, since newer models follow them too literally.</li>
<li><strong>Control test sprawl.</strong> GPT-6 Astra tends to test thoroughly. Tell it not to write tests that just mirror small, reversible changes.</li>
<li><strong>Use persistent mode only for measurable goals.</strong> Hours of compute on a vague task is expensive and rarely useful.</li>
<li><strong>Review every diff.</strong> Read the change, run it, and check security-sensitive code (auth, payments, user data) line by line.</li>
</ol>
<p>To move an existing project from an older model, OpenAI's Codex docs suggest the built-in skill: <code>$openai-docs migrate this project to gpt-6.3-astra</code>. Run your own evaluation on representative tasks before switching production traffic.</p>

<h2>What are the limitations and risks?</h2>
<ul>
<li><strong>Stricter cyber safeguards.</strong> OpenAI rates the model "Critical" for cybersecurity capability under its Preparedness Framework, so legitimate security work may be blocked more often than intended.</li>
<li><strong>It can overreach.</strong> OpenAI notes it refuses less often, but in some evaluations it is more likely to continue past warnings or act beyond the request. Keep approvals on for actions that change data or spend money.</li>
<li><strong>Benchmarks are not your codebase.</strong> A few points on a public benchmark matter less than how the model handles your stack, tests and conventions.</li>
<li><strong>You still own the code.</strong> AI-written code that nobody on the team understands becomes a maintenance risk. I cover this trade-off in <a href="/blog/saas-startup-hire-outsource-or-ai/">hire, outsource or build with AI</a>.</li>
</ul>

<h2>GPT-6.3 Astra or Claude Opus 5.6: which should you use?</h2>
<p style="display:flex;align-items:center;gap:12px"><img src="/assets/logos/chatgpt.svg" alt="ChatGPT logo" width="40" height="40" style="display:inline-block;flex:none;border-radius:9px"><span>vs</span><img src="/assets/logos/claude.svg" alt="Claude logo" width="40" height="40" style="display:inline-block;flex:none;border-radius:9px"></p>
<p>Both are top-tier coding models released in December 2026, and the honest answer is to test both on your own work. As a starting point:</p>
<ul>
<li>Choose <strong>GPT-6.3 Astra</strong> if you already work in ChatGPT and Codex, need audio or video input, or want persistent mode for long, measurable tasks.</li>
<li>Choose <strong>Claude Opus 5.6</strong> if you work in Claude Code, want the lower per-token price, or need a 1-million-token context window for a large codebase. See <a href="/blog/claude-opus-5-6-for-coding/">Claude Opus 5.6 for coding</a>.</li>
</ul>
<p>Many teams use both: one for daily coding, the other as a second reviewer on important changes. If you want this built into a real product, see my <a href="/hire-full-stack-developer/">full-stack development service</a>, or <a href="/ai-agent-development/">AI agent development</a> for agents that use these models.</p>
<p><small>ChatGPT and OpenAI are trademarks of OpenAI. Claude is a trademark of Anthropic. Logos are shown only to identify the products.</small></p>
""",
    'sources': [
        ('OpenAI: Introducing GPT-6.3 Astra', 'https://openai.com/index/introducing-gpt-6-3-astra/'),
        ('OpenAI: GPT-6 Astra for the next generation of work', 'https://openai.com/index/gpt-6-astra-next-generation-work'),
        ('OpenAI developer docs: Using the latest model', 'https://developers.openai.com/api/docs/guides/latest-model'),
        ('OpenAI developer docs: GPT-6 Astra guide', 'https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra'),
        ('Axios: OpenAI launches GPT-6 Astra', 'https://axios.com/2026/09/03/openai-astra-gpt-6-agi-brockman'),
        ('Anthropic: Claude Opus 5.6 announcement', 'https://www.anthropic.com/news/claude-opus-5-6'),
    ],
    'faq': [
        ('What is Astra 6?', '"Astra 6" usually means OpenAI\'s GPT-6 Astra family of models. The newest version is GPT-6.3 Astra, released on 11 December 2026.'),
        ('Is GPT-6.3 Astra good for coding?', 'Yes. OpenAI reports 67.3% on Terminal-Bench 4.1 and 89.6% on Vals Code Migration, and it adds persistent mode for long coding tasks. Test it on your own codebase before relying on it.'),
        ('What is persistent mode in GPT-6.3 Astra?', 'A setting in Codex and the Responses API that gives the model much more time on one task, up to 24 hours, so it can try, learn from failures and try again.'),
        ('How much does GPT-6.3 Astra cost?', '$8 per million input tokens, $0.40 per million cached input tokens and $40 per million output tokens in the API, the same as GPT-6.2 Astra.'),
        ('Where can I use GPT-6.3 Astra?', 'In ChatGPT and Codex on Plus, Pro, Business, Edu and Enterprise plans, and in the API as gpt-6.3-astra.'),
        ('Is GPT-6.3 Astra better than Claude Opus 5.6?', 'It depends on the task. OpenAI\'s comparison predates Opus 5.6, and Anthropic reports a higher Terminal-Bench 4.1 score for Opus 5.6. Compare both on your own work.'),
        ('Will AI models like GPT-6.3 Astra replace developers?', 'Not yet. They write and fix code quickly, but someone still has to define the task, check the result, own the architecture and take responsibility for security.'),
        ('Can you build software with GPT-6.3 Astra for my business?', 'Yes. See my <a href="/hire-full-stack-developer/">full-stack development service</a> or <a href="/ai-agent-development/">AI agent development</a>.'),
    ],
}
