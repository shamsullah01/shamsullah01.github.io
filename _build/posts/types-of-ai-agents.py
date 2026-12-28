POST = {
    'slug': 'types-of-ai-agents',
    'title': 'Types of AI Agents and Agentic AI: Examples Compared',
    'desc': 'What are the types of AI agents? The 5 classic types compared in one table, 6 types of agentic AI systems, and the agents businesses actually use.',
    'h1': 'What Are the Types of AI Agents? 5 Classic Types and the Ones Businesses Use',
    'date': '2026-12-09',
    'updated': '2026-12-28',
    'tags': ['AI agents', 'Agentic AI', 'AI', 'LLM'],
    'service': 'ai-agent-development',
    'answer': 'The five classic types of AI agents, from Russell and Norvig\'s textbook, are simple reflex, model-based reflex, goal-based, utility-based and learning agents. Multi-agent and hierarchical systems combine several agents. Modern business agents use a large language model that calls tools; the most common are customer-service, lead-qualification and booking, research, data-processing and workflow-automation agents.',
    'takeaways': [
        'The five classic AI agent types are simple reflex, model-based reflex, goal-based, utility-based and learning agents.',
        'Multi-agent and hierarchical systems combine several agents, often as an orchestrator directing worker agents.',
        'Modern business agents are mostly goal-based LLM agents that use tool calling and RAG over company documents.',
        'Workflows fix the steps in code, while agents let the model choose steps, so workflows are more predictable.',
        'Most businesses should start with one narrow customer-service or booking agent and expand once it is trusted.',
    ],
    "body": """
<h2>What is an AI agent?</h2>
<p>An AI agent is anything that perceives its environment through sensors and acts on it through actuators to achieve a goal. That is the textbook definition from Stuart Russell and Peter Norvig's <a href="https://aima.cs.berkeley.edu/" rel="noopener" target="_blank"><em>Artificial Intelligence: A Modern Approach</em></a>, the standard university text on AI.</p>
<p>For software, "sensors" are inputs such as a customer message, an email or a database record, and "actuators" are actions such as sending a reply, updating a CRM or booking a slot. The difference from a plain chatbot is that an agent acts, not just replies. I cover that distinction in <a href="/blog/ai-agent-vs-chatbot/">AI agent vs chatbot</a>.</p>
<p>The textbook also describes any agent task with <strong>PEAS</strong>: Performance measure, Environment, Actuators and Sensors. It is still a useful checklist when scoping a business agent: what counts as success, where it operates, what it can do and what it can see.</p>

<h2>What are the 5 classic types of AI agents?</h2>
<p>The five classic types are ordered by how much they "think" before acting: from reacting to the current input, to remembering, planning, weighing trade-offs and learning.</p>
<table>
<thead>
<tr><th>Type</th><th>How it decides</th><th>Memory</th><th>Plans ahead</th><th>Everyday example</th></tr>
</thead>
<tbody>
<tr><td>Simple reflex</td><td>If-then rules on current input</td><td>No</td><td>No</td><td>Thermostat</td></tr>
<tr><td>Model-based reflex</td><td>Rules plus memory of the world</td><td>Yes</td><td>No</td><td>Robot vacuum</td></tr>
<tr><td>Goal-based</td><td>Plans actions to reach a goal</td><td>Yes</td><td>Yes</td><td>Route planner</td></tr>
<tr><td>Utility-based</td><td>Scores outcomes, picks the best</td><td>Yes</td><td>Yes</td><td>Cheapest, fastest delivery</td></tr>
<tr><td>Learning</td><td>Improves from feedback</td><td>Yes</td><td>Depends on design</td><td>Spam filter</td></tr>
</tbody>
</table>

<h3>1. Simple reflex agents</h3>
<p>A simple reflex agent acts only on what it perceives right now, using condition-action rules, with no memory. It works when the right action depends only on the current input. A website auto-reply that says "We're closed, we will reply at 9 am" outside office hours is a simple reflex agent. It breaks as soon as context matters.</p>

<h3>2. Model-based reflex agents</h3>
<p>A model-based reflex agent keeps an internal state, a model of the parts of the world it cannot currently see. A robot vacuum that remembers which rooms are done is one. In business software, a support bot that remembers the order number you gave three messages ago is using internal state.</p>

<h3>3. Goal-based agents</h3>
<p>A goal-based agent asks "which action gets me closer to my goal?" and can plan a sequence of steps. A route planner is the classic example. A booking agent whose goal is "get this enquiry into a confirmed appointment" is goal-based: it decides whether to ask for a date, check availability or collect contact details next.</p>

<h3>4. Utility-based agents</h3>
<p>A utility-based agent goes further: when several actions reach the goal, it scores each outcome and picks the best. Choosing the delivery option that balances price and speed, or offering the appointment slot that suits both customer and staff, are utility-based decisions.</p>

<h3>5. Learning agents</h3>
<p>A learning agent improves its behavior from feedback. The textbook splits it into a performance element (acts), a critic (judges results), a learning element (updates behavior) and a problem generator (tries new things). Spam filters and recommendation systems are the familiar examples.</p>

<h2>What are multi-agent and hierarchical agents?</h2>
<p>A multi-agent system has several agents working in the same environment, cooperating or competing. A hierarchical agent system has a manager agent that breaks a task into parts and hands them to specialist agents.</p>
<p>In modern AI products this usually looks like an <strong>orchestrator</strong> plus <strong>workers</strong>: one model plans a research task, several sub-agents each investigate one part, and the orchestrator merges the results. It is powerful for broad, open-ended tasks, but it costs more (more model calls) and is harder to debug, so it is rarely the right first project for a small business.</p>

<h2>What are the 7 types of AI agents?</h2>
<p>When people list seven types of AI agents (also called types of intelligent agents), they usually mean the five classic types plus the two ways agents are combined:</p>
<ol>
<li><strong>Simple reflex agents:</strong> act on the current input with if-then rules.</li>
<li><strong>Model-based reflex agents:</strong> keep a memory of what they cannot currently see.</li>
<li><strong>Goal-based agents:</strong> plan actions that reach a goal.</li>
<li><strong>Utility-based agents:</strong> choose the best of several ways to reach a goal.</li>
<li><strong>Learning agents:</strong> improve from feedback.</li>
<li><strong>Multi-agent systems:</strong> several agents that cooperate or compete.</li>
<li><strong>Hierarchical agents:</strong> a manager agent that hands parts of a task to specialist agents.</li>
</ol>
<p>The first five describe how one agent decides. The last two describe how several agents are organized, so a hierarchical system can be built from goal-based or learning agents.</p>

<h2>How do modern LLM agents fit into these types?</h2>
<p>Modern business agents use a large language model (LLM), such as OpenAI's GPT models or Anthropic's Claude, as the decision-maker, connected to tools. Most are goal-based agents with model-based memory, and a few utility-style rules added in code.</p>
<p>The loop is simple:</p>
<ol>
<li>The user or a system event gives the agent a task.</li>
<li>The model reads the task, the conversation and any retrieved documents.</li>
<li>It decides whether to answer or to call a tool, returning a structured tool request (this is <strong>tool calling</strong>, also called function calling).</li>
<li>Your application runs the tool, for example <code>check_availability</code>, and returns the result.</li>
<li>The model repeats steps 2 to 4 until the task is done, or hands off to a human.</li>
</ol>
<p>Most business agents also use <strong>RAG</strong> (retrieval-augmented generation): they search your own documents for relevant passages using embeddings and answer from those, rather than from the model's general knowledge.</p>
<p>A typical LLM business agent is not a "learning agent" in the textbook sense. The model's weights do not change from your conversations. Improvement comes from people reviewing logs and updating instructions, documents and tools.</p>
<h3>Workflows vs agents</h3>
<p>Anthropic's guide on <a href="https://www.anthropic.com/engineering/building-effective-agents" rel="noopener" target="_blank">building effective agents</a> draws a useful line. In a <strong>workflow</strong>, your code fixes the steps and the LLM fills in each one. In an <strong>agent</strong>, the LLM chooses the steps and tools itself. Workflows are more predictable and cheaper; agents handle messier, open-ended requests. Many good "agents" in production are mostly workflows with one agentic step.</p>

<h2>What are the types of agentic AI?</h2>
<p>There is no official list of agentic AI types, but most systems built on language models follow one of six patterns. The first five are workflows described in Anthropic's guide, where code controls the path; the sixth is a true agent, where the model does.</p>
<table>
<thead>
<tr><th>Agentic AI type</th><th>How it works</th><th>Example use</th></tr>
</thead>
<tbody>
<tr><td>Prompt chaining</td><td>Fixed steps, each using the last output</td><td>Draft, check, then translate a page</td></tr>
<tr><td>Routing</td><td>Classifies a request, sends it to the right handler</td><td>Sales, support or billing enquiries</td></tr>
<tr><td>Parallelization</td><td>Several calls run at once, results combined</td><td>Checking a contract for separate risks</td></tr>
<tr><td>Orchestrator-workers</td><td>One model splits the task for others</td><td>Research across many sources</td></tr>
<tr><td>Evaluator-optimizer</td><td>One model writes, another critiques, then repeat</td><td>Improving a translation</td></tr>
<tr><td>Autonomous agent</td><td>Model picks its own steps and tools until done</td><td>Handling an enquiry through to a booking</td></tr>
</tbody>
</table>
<p>The two lists answer different questions. The classic types describe how an agent <em>decides</em>; the agentic types describe how a system is <em>built</em>. A booking assistant can be goal-based in the first list and an autonomous agent in the second.</p>

<h2>Which types of AI agents do businesses actually use?</h2>
<p>Businesses mostly deploy narrow, goal-based LLM agents that remove one repetitive job. These are the common ones:</p>
<table>
<thead>
<tr><th>Business agent</th><th>What it does</th><th>Classic type</th></tr>
</thead>
<tbody>
<tr><td>Customer service</td><td>Answers from your documents</td><td>Model-based</td></tr>
<tr><td>Lead qualification and booking</td><td>Asks questions, books calls</td><td>Goal-based</td></tr>
<tr><td>Research</td><td>Searches, reads, summarizes</td><td>Goal-based, often multi-agent</td></tr>
<tr><td>Data processing</td><td>Turns documents into records</td><td>Goal-based workflow</td></tr>
<tr><td>Workflow automation</td><td>Moves work between systems</td><td>Goal or utility-based</td></tr>
<tr><td>Coding</td><td>Writes and fixes code for review</td><td>Goal-based</td></tr>
</tbody>
</table>
<p>Industry versions are combinations of these. For example, <a href="/blog/ai-agents-for-tour-operators/">AI agents for tour operators</a> combine customer service and lead capture so traveller enquiries are not lost overnight.</p>

<h2>What is the difference between agentic AI and AI agents?</h2>
<p>An AI agent is one system that acts toward a goal. Agentic AI is the broader term for AI that plans multi-step work, uses tools, checks its results and works with some autonomy, often across several cooperating agents.</p>
<p>In practice "agentic" is a matter of degree. A chatbot with one lead-capture tool is slightly agentic; a research system that plans, searches and writes a report on its own is highly agentic. More autonomy means more capability but also more cost and more ways to go wrong, so match it to the task.</p>

<h2>Where have I used these agent types in real projects?</h2>
<p>At ValourAI I worked on <a href="/projects/agentra-ai-agents/">Agentra</a>, custom AI agents trained on a business's own documents that answer customers, qualify leads and book appointments. In textbook terms these are goal-based agents with memory and RAG: the goal is a qualified, booked lead, and the tools are the calendar and lead store.</p>
<p>On the <a href="/projects/ims-ai-enterprise-platform/">IMS platform for USS Group</a>, AI data processing turns incoming information into structured records, which cut manual data entry by about 30%. That is a data-processing agent built mostly as a workflow, which is the right choice when the steps are predictable.</p>
<p>For <a href="/projects/exploria-pakistan-tour-operator-website/">Exploria.pk</a>, a Pakistan tour operator whose site I moved from WordPress to custom Next.js, AI agents for enquiries are being added. The site already ships with an llms.txt file so AI systems can read its content cleanly.</p>
<p>The lesson across all three: pick the simplest type that does the job. Most value comes from one well-scoped goal-based agent with good tools, not from a large multi-agent system.</p>

<h2>Which type of AI agent does my business need?</h2>
<p>Start with the narrowest agent that removes real, repeated work, usually a customer-service or booking agent trained on your content, with clear rules for when to hand over to a person.</p>
<ol>
<li><strong>List repeated tasks:</strong> what do staff do many times a week that follows clear rules?</li>
<li><strong>Write the PEAS:</strong> success measure, environment, actions allowed and data it can see.</li>
<li><strong>Choose the simplest type:</strong> a rule or workflow if steps are fixed; a goal-based agent if requests vary.</li>
<li><strong>Connect only the needed tools</strong> with server-side validation and logging.</li>
<li><strong>Review real conversations</strong> weekly and expand only once it is trusted.</li>
</ol>
<p>If you want to start with answers only, see <a href="/blog/add-ai-chatbot-trained-on-your-documents/">how to add an AI chatbot trained on your own documents</a>. If you are ready for actions, my <a href="/ai-agent-development/">AI agent development</a> service covers scoping, building and integrating the agent with your systems.</p>
""",
    'sources': [
        ('Russell and Norvig: Artificial Intelligence, A Modern Approach', 'https://aima.cs.berkeley.edu/'),
        ('Anthropic: Building effective agents', 'https://www.anthropic.com/engineering/building-effective-agents'),
        ('OpenAI: Function calling guide', 'https://platform.openai.com/docs/guides/function-calling'),
        ('Anthropic: Tool use with Claude', 'https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview'),
        ('OpenAI: Embeddings guide', 'https://platform.openai.com/docs/guides/embeddings'),
    ],
    'faq': [
        ('What are the 7 types of AI agents?', 'Simple reflex, model-based reflex, goal-based, utility-based and learning agents, plus multi-agent systems and hierarchical agents. The first five describe how one agent decides; the last two describe how several agents work together.'),
        ('What are the types of agentic AI?', 'Six common patterns are prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer and autonomous agents. There is no official list; the first five are workflows controlled by code, while an autonomous agent chooses its own steps.'),
        ('What are the 5 types of AI agents?', "Simple reflex, model-based reflex, goal-based, utility-based and learning agents, as described in Russell and Norvig's Artificial Intelligence: A Modern Approach."),
        ('What is an example of a simple reflex agent?', 'A thermostat, or an auto-reply that sends your opening hours when someone writes outside them. It reacts to the current input only, with no memory.'),
        ('Is ChatGPT an AI agent?', 'On its own it is mainly a conversational assistant. When it uses tools such as web search or connected apps to complete a task, it behaves as a goal-based agent.'),
        ('What does agentic mean in AI?', 'Able to act: planning steps, choosing and using tools and checking results toward a goal, rather than only generating a reply.'),
        ('What is a rational agent?', 'In AI, a rational agent is one that chooses the action expected to maximize its performance measure, given what it has perceived and what it knows.'),
        ('Do AI agents learn from every conversation?', 'Most LLM business agents do not retrain on your conversations. They improve when people review logs and update the instructions, documents and tools.'),
        ('Can you build an AI agent for my business?', 'Yes. See my <a href="/ai-agent-development/">AI agent development services</a> for scoping, building and connecting an agent to your systems.'),
    ],
}
