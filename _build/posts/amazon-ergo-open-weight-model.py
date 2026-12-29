POST = {
    'slug': 'amazon-ergo-open-weight-model',
    'title': 'Amazon Ergo: Open-Weight AI Model, Pricing and Uses',
    'desc': "What is Amazon Ergo? Amazon's free 1.1T-parameter open-weight model for coding and agents: license, Bedrock pricing, benchmarks and self-hosting.",
    'h1': "What Is Amazon Ergo? Amazon's Open-Weight AI Model for Coding and Agents",
    'date': '2026-12-29',
    'tags': ['AI coding', 'Open-weight models', 'LLM', 'AI'],
    'service': 'ai-agent-development',
    'answer': "Amazon Ergo is Amazon's first open-weight AI model, released on 1 December 2026. It is a 1.1-trillion-parameter mixture-of-experts model (55 billion active per token) built for coding and agent work, with a 1-million-token context window. The weights are free to download and use commercially, and on Amazon Bedrock it costs $1 per million input tokens and $3 per million output tokens.",
    'takeaways': [
        'Amazon Ergo is a free, open-weight model from Amazon, released on 1 December 2026 and focused on software engineering and agents.',
        'It has 1.1 trillion parameters with 55 billion active per token, a 1M-token context window and up to 128K tokens of output.',
        'On Bedrock it costs $1 per million input tokens and $3 per million output tokens, far below closed frontier models.',
        'Independent testing places it second among open-weight models, behind Kimi K3.1 Pro, and below the best closed models.',
        'Self-hosting needs at least 626 GB of weights in memory, so most businesses should use it through Bedrock first.',
    ],
    "body": """
<h2>What is Amazon Ergo?</h2>
<p>Amazon Ergo (Ergo-1.0) is an open-weight large language model released by Amazon's Frontier Model Research team on <a href="https://www.aboutamazon.com/amazon-ergo" rel="noopener" target="_blank">1 December 2026</a>. "Open-weight" means anyone can download the trained model and run it on their own servers, fine-tune it or build it into a product, instead of only renting it through an API.</p>
<p>Ergo is built for <strong>software engineering and agentic work</strong>: writing and fixing code, using tools and running multi-step tasks. Amazon's <a href="https://huggingface.co/Amazon-FMR/Ergo" rel="noopener" target="_blank">model card</a> describes a "narrower focus", so it is weaker on general knowledge and science than on code.</p>
<p>This continues my series on December's AI models, after <a href="/blog/gpt-6-3-astra-for-coding/">GPT-6.3 Astra</a>, <a href="/blog/claude-opus-5-6-for-coding/">Claude Opus 5.6</a> and <a href="/blog/gemini-helium-for-business/">Gemini Helium</a>.</p>

<h2>What are the key facts about Amazon Ergo?</h2>
<table>
<thead>
<tr><th>Fact</th><th>Amazon Ergo</th></tr>
</thead>
<tbody>
<tr><td>Released</td><td>1 December 2026</td></tr>
<tr><td>Architecture</td><td>Mixture of experts: 256 routed experts (8 active per token) plus 1 shared expert</td></tr>
<tr><td>Parameters</td><td>1.1 trillion total, 55 billion active per token</td></tr>
<tr><td>Context window</td><td>1,048,576 tokens; up to 128K tokens of output</td></tr>
<tr><td>Input</td><td>Text only, no images</td></tr>
<tr><td>Knowledge cutoff</td><td>June 2026</td></tr>
<tr><td>Bedrock price</td><td>$1 per million input tokens, $0.03 cached input, $3 per million output tokens</td></tr>
<tr><td>Speed</td><td>Amazon claims over 400 output tokens per second on Bedrock; Artificial Analysis measured about 277</td></tr>
<tr><td>Weights</td><td>Hugging Face: MXFP4 (626 GB), MXFP8 (1.17 TB), BF16 (2.22 TB); vLLM and SGLang supported</td></tr>
</tbody>
</table>

<h2>Can you use Amazon Ergo commercially? The license explained</h2>
<p>Yes, for most businesses. Ergo uses the <strong>Amazon Ergo Open-Weights License</strong>. According to the model card, it is free and allows you to run, fine-tune, modify and redistribute the model, including inside commercial products, subject to Amazon's acceptable use policy.</p>
<p>The main limit applies to companies that sell Ergo itself as a hosted model service. <a href="https://thenextweb.com/news/amazon-ergo-open-weight-model-trainium" rel="noopener" target="_blank">The Next Web reports</a> that a provider earning more than $20 million in revenue over 12 months from that kind of service needs a separate written agreement with Amazon. Using Ergo internally, or as a feature inside your own app, is not affected. As always, read the full license before building on it.</p>

<h2>How good is Amazon Ergo? Benchmarks</h2>
<p>Amazon says Ergo beats every US open-weight model on its coding tests. Independent results are more mixed. The table below uses Amazon's reported numbers against Kimi K3.1 Pro, the strongest open-weight rival.</p>
<table>
<thead>
<tr><th>Benchmark</th><th>Amazon Ergo</th><th>Kimi K3.1 Pro</th></tr>
</thead>
<tbody>
<tr><td>DeepSWE</td><td>74.2</td><td>77.9</td></tr>
<tr><td>Terminal-Bench 4.0</td><td>46.2</td><td>63.3</td></tr>
<tr><td>FrontierSWE v2</td><td>31.5</td><td>29.3</td></tr>
<tr><td>ProgramBench</td><td>23.5</td><td>24.1</td></tr>
<tr><td>AutomationBench-AA</td><td>70.0</td><td>73.3</td></tr>
<tr><td>Artificial Analysis Intelligence Index (independent)</td><td>38</td><td>47</td></tr>
</tbody>
</table>
<p>On DeepSWE, Amazon also lists Claude Opus 5.5 at 71.3 and GPT-6 Astra at 71.2, so Ergo is competitive with last-generation closed models on that test. But on Amazon's internal AI SWE benchmark, Claude Opus 5.5 scores 85.3 against Ergo's 65.4. <a href="https://letsdatascience.com/blog/amazon-ergo-wins-own-coding-tests-kimi-wins-public-ones" rel="noopener" target="_blank">Let's Data Science</a> summed it up: Ergo wins Amazon's own tests, and Kimi wins most public ones. It also noted Ergo used about 139,000 output tokens per task on the Artificial Analysis index, so its low price per token is partly offset by long answers.</p>

<h2>Amazon Ergo vs closed models: price comparison</h2>
<table>
<thead>
<tr><th>Model</th><th>Input / million tokens</th><th>Output / million tokens</th><th>Open weights?</th></tr>
</thead>
<tbody>
<tr><td>Amazon Ergo (Bedrock)</td><td>$1</td><td>$3</td><td>Yes</td></tr>
<tr><td>Gemini Helium</td><td>$1.50</td><td>$7.50</td><td>No</td></tr>
<tr><td>Claude Sonnet 5.6</td><td>$2</td><td>$10</td><td>No</td></tr>
<tr><td>Claude Opus 5.6</td><td>$4</td><td>$20</td><td>No</td></tr>
<tr><td>GPT-6.3 Astra</td><td>$8</td><td>$40</td><td>No</td></tr>
</tbody>
</table>
<p>Ergo has the lowest list price here, but compare <strong>cost per finished task</strong>: a model that writes many more tokens, or needs more retries, can cost more in practice. Test on your own work before switching.</p>

<h2>Should your business self-host Amazon Ergo?</h2>
<p>For most businesses, not at first. Even the smallest MXFP4 version is 626 GB, and all of it must sit in GPU memory, so self-hosting means a multi-GPU server or a rented cluster. Amazon has not published an official hardware requirement.</p>
<p>Self-hosting makes sense when:</p>
<ul>
<li><strong>Data must stay on your own infrastructure</strong>, for example in government, healthcare or finance, or under strict data-residency rules.</li>
<li><strong>You run very high, steady volume</strong>, where owning hardware beats paying per token.</li>
<li><strong>You need to fine-tune deeply</strong> on your own code or documents, which the BF16 weights support.</li>
</ul>
<p>Otherwise, start on Bedrock. You get the same model, pay only for what you use, and can move to self-hosting later because the weights are open.</p>

<h2>What can businesses use Amazon Ergo for?</h2>
<ul>
<li><strong>Coding agents and sub-agents:</strong> bug fixes, tests and code reviews inside your own pipeline, where low cost per token matters.</li>
<li><strong>Private AI agents:</strong> agents that work on sensitive internal data without sending it to a third-party model provider.</li>
<li><strong>Long-document work:</strong> the 1M-token context fits large codebases, contracts and manuals in one request.</li>
<li><strong>A fallback or second model:</strong> an open model reduces dependence on one AI vendor's pricing and policy changes.</li>
</ul>
<p>Whichever model you choose, an agent that can change code or data needs limits, logs and human approval for risky actions. My post on <a href="/blog/malicious-ai-agent-skills-mcp-security/">AI agent skills and MCP security</a> covers the basics.</p>

<h2>How do you start with Amazon Ergo?</h2>
<ol>
<li><strong>Pick one task</strong>, such as fixing small bugs or answering questions from internal documents.</li>
<li><strong>Collect 20 to 50 real examples</strong> with answers you would accept.</li>
<li><strong>Run Ergo on Bedrock</strong> next to your current model on the same examples.</li>
<li><strong>Compare cost per completed task, accuracy and speed</strong>, not price per token.</li>
<li><strong>Decide where it fits:</strong> main model, cheap sub-agent, private on-premise model or not at all.</li>
</ol>
<p>If you want an AI agent built on Ergo, Claude, GPT or Gemini and connected to your own systems, see my <a href="/ai-agent-development/">AI agent development service</a>.</p>
""",
    'sources': [
        ('Amazon: Introducing Amazon Ergo (1 December 2026)', 'https://www.aboutamazon.com/amazon-ergo'),
        ('Hugging Face: Amazon-FMR/Ergo model card', 'https://huggingface.co/Amazon-FMR/Ergo'),
        ('The Next Web: Amazon releases Ergo, a free 1.1 trillion-parameter open-weight model', 'https://thenextweb.com/news/amazon-ergo-open-weight-model-trainium'),
        ("Let's Data Science: Amazon Ergo wins its own coding tests, Kimi wins public ones", 'https://letsdatascience.com/blog/amazon-ergo-wins-own-coding-tests-kimi-wins-public-ones'),
        ('AWS: Amazon Ergo 1.0 model card in Bedrock', 'https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html'),
    ],
    'faq': [
        ('What is Amazon Ergo?', "Amazon's first open-weight AI model, released on 1 December 2026: a 1.1-trillion-parameter mixture-of-experts model built for coding and agent tasks."),
        ('Is Amazon Ergo free?', 'The weights are free to download and use under the Amazon Ergo Open-Weights License. Running it costs money: either your own hardware or Amazon Bedrock at $1 per million input tokens and $3 per million output tokens.'),
        ('Can I use Amazon Ergo commercially?', 'Yes. The license allows commercial use, fine-tuning and redistribution under an acceptable use policy. Companies offering Ergo as a model service with over $20 million in revenue over 12 months need a separate agreement with Amazon.'),
        ('How big is Amazon Ergo?', '1.1 trillion parameters, with 55 billion active per token. The smallest download (MXFP4) is 626 GB.'),
        ('What is the context window of Amazon Ergo?', '1,048,576 tokens (1M), with up to 128,000 tokens of output.'),
        ('Is Amazon Ergo better than Kimi K3.1 Pro?', 'Not overall. Ergo leads on some of Amazon\'s own tests, but Kimi K3.1 Pro scores higher on most public coding benchmarks and on the Artificial Analysis Intelligence Index (47 against 38).'),
        ('What does open-weight mean?', 'The trained model files are published, so you can run the model on your own servers and fine-tune it. It is not the same as fully open source, because training data and code are usually not released.'),
        ('Can you build an AI agent with Amazon Ergo?', 'Yes. See my <a href="/ai-agent-development/">AI agent development service</a>.'),
    ],
}
