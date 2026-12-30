POST = {
    'slug': 'ai-agent-guardrails-aws-greenlight',
    'title': 'AI Agent Guardrails: AWS Greenlight and How to Use Them',
    'desc': 'How to stop AI agents breaking your business rules: what AWS Greenlight does, why prompt rules fail, and a 7-step guardrail checklist for any AI agent.',
    'h1': 'AI Agent Guardrails: What AWS Greenlight Does and How to Keep Agents Within Your Rules',
    'date': '2026-12-30',
    'tags': ['AI agents', 'AI security', 'AWS', 'AI'],
    'service': 'ai-agent-development',
    'answer': "AI agent guardrails are rules enforced outside the AI model that decide which actions an agent may take, such as capping refunds or requiring approval before sending emails. AWS Greenlight, in preview since 1 December 2026, turns business procedures into formal rules, uses automated reasoning to prove no sequence of actions can break them, and enforces them at a gateway the agent cannot bypass.",
    'takeaways': [
        'Rules written only in an AI prompt can be skipped. Real guardrails check every action outside the model.',
        'AWS Greenlight entered preview on 1 December 2026 as an automated reasoning service for AI agent rules.',
        'An LLM drafts rules from your procedures; mathematical logic checks every combination and sequence of actions for a breach.',
        'Rules are enforced in Amazon Bedrock AgentCore Gateway or Strands Box, outside the agent, and can be written from Kiro, Claude Code or Codex.',
        'Any business can apply the same idea without AWS: limited tools, hard limits in code, approvals, logs and tests.',
    ],
    "body": """
<h2>What are AI agent guardrails?</h2>
<p>An AI agent does not just answer questions; it takes actions through tools, such as issuing a refund, sending an email, updating a CRM record or running code. <strong>Guardrails</strong> are the rules that decide which of those actions are allowed, in what order and up to what limit.</p>
<p>Examples of business rules an agent must follow:</p>
<ul>
<li>Never refund more than $200 without a manager's approval.</li>
<li>Always verify the customer's identity before changing their account.</li>
<li>Never email a customer about a loan before the required disclosure is sent.</li>
<li>Only read files in the project folder, never delete them.</li>
</ul>
<p>If you are new to agents, start with my guides on <a href="/blog/ai-agent-vs-chatbot/">AI agents vs chatbots</a> and <a href="/blog/types-of-ai-agents/">the types of AI agents</a>.</p>

<h2>Why are prompt instructions not enough?</h2>
<p>The easiest way to give an agent rules is to write them in its instructions: "never refund more than $200". AWS puts the problem plainly on its <a href="https://aws.amazon.com/greenlight/" rel="noopener" target="_blank">Greenlight page</a>: "Put them in a prompt, and your agent can still skip steps."</p>
<p>Language models follow instructions most of the time, not all of the time. A long conversation, an unusual request or a <a href="/blog/malicious-ai-agent-skills-mcp-security/">prompt injection</a> hidden in an email or web page can lead the agent to break a rule. For anything involving money, personal data or legal steps, "most of the time" is not good enough. The rule has to be enforced by software the model cannot talk its way past.</p>

<h2>What is AWS Greenlight?</h2>
<p>AWS Greenlight is, in AWS's words, "a new automated reasoning service that keeps your agent within bounds and on task". It was <a href="https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/" rel="noopener" target="_blank">announced in preview on 1 December 2026</a>. It works in three stages:</p>
<ol>
<li><strong>Draft:</strong> an LLM drafts rules from your written procedures and from records of your agent's past actions (traces). You review them before they are turned on.</li>
<li><strong>Verify:</strong> automated reasoning "uses mathematical logic to check every combination of those rules". According to the <a href="https://docs.aws.amazon.com/greenlight/latest/userguide/what-is-greenlight.html" rel="noopener" target="_blank">user guide</a>, a solver searches every possible sequence of tool calls in a session for one that breaks a rule. Checks return Verified, Not verified or Inconclusive.</li>
<li><strong>Enforce:</strong> rules run "outside your agent's harness", in Amazon Bedrock AgentCore Gateway or Strands Box, which check every tool call and block those that break a rule.</li>
</ol>

<h2>What are the key facts about AWS Greenlight?</h2>
<table>
<thead>
<tr><th>Fact</th><th>AWS Greenlight</th></tr>
</thead>
<tbody>
<tr><td>Announced</td><td>1 December 2026, in preview</td></tr>
<tr><td>Rule language</td><td>Dogwood, an open-source policy language that extends Cedar; rules can depend on earlier calls in a session</td></tr>
<tr><td>Checks</td><td>Validation, simulation, analysis, property checks and test cases</td></tr>
<tr><td>Enforcement</td><td>Amazon Bedrock AgentCore Gateway or Strands Box, outside the agent</td></tr>
<tr><td>Developer tools</td><td>Kiro (as a power), Claude Code and Codex (as plugins)</td></tr>
<tr><td>Preview regions</td><td>N. Virginia, Ohio, Oregon, Frankfurt, Ireland, Stockholm and Sydney</td></tr>
<tr><td>Customers named by AWS</td><td>Accenture, ServiceNow, LoanLogics, Cloudsoft, Datadog</td></tr>
<tr><td>Price</td><td>No separate price published at launch</td></tr>
</tbody>
</table>
<p>LoanLogics, a mortgage technology company, told AWS that Greenlight "can verify that the agents working our loan files stay within the policies we set". Because Greenlight only writes and checks the rules while the gateway enforces them, the agent keeps working even if Greenlight itself is unavailable.</p>

<h2>What are the limits of AWS Greenlight?</h2>
<ul>
<li><strong>It enforces only what you write down.</strong> A proof shows the agent cannot break a rule, but a person must still confirm the rule says what the business means.</li>
<li><strong>Some checks are Inconclusive.</strong> Not every rule set can be fully proven.</li>
<li><strong>It is a preview:</strong> features and limits may change, and <a href="https://www.my2cents.ai/deep-dive/aws-greenlight/" rel="noopener" target="_blank">one hands-on review</a> reports limits on policy counts and history windows.</li>
<li><strong>It fits AWS-based agents best.</strong> If your agent runs elsewhere, you need your own equivalent.</li>
</ul>
<p>Even so, the reviewer reported that a verify check caught a gap in a first-draft rule that a manual check had missed, which is exactly the point of automated reasoning.</p>

<h2>How do you add guardrails to any AI agent? A 7-step checklist</h2>
<p>You do not need AWS to apply the same principles. This is the checklist I use on client agents:</p>
<ol>
<li><strong>Give the agent only the tools it needs.</strong> A support agent that only needs to read orders should not have a tool that edits them.</li>
<li><strong>Put hard limits in code, not the prompt.</strong> The refund tool itself should reject anything over the limit, whatever the agent asks.</li>
<li><strong>Enforce the order of steps.</strong> The "change account" tool should refuse unless identity was verified earlier in the session.</li>
<li><strong>Require human approval</strong> for actions that are expensive, irreversible or sent to customers.</li>
<li><strong>Use least-privilege credentials:</strong> scoped, short-lived API keys, never an admin account.</li>
<li><strong>Log every tool call</strong> with inputs and results, so you can audit and replay what happened.</li>
<li><strong>Test against your rules</strong> with tricky and malicious requests before launch, and again after every change to prompts, tools or models.</li>
</ol>
<p>The newest models are better at following rules, but every model vendor still recommends limits on what agents can do. See my notes on safe use in the posts about <a href="/blog/claude-opus-5-6-for-coding/">Claude Opus 5.6</a> and <a href="/blog/gemini-helium-for-business/">Gemini Helium</a>.</p>

<h2>Which businesses need formal agent guardrails?</h2>
<p>Any business whose agent can move money, change customer records, send messages or touch regulated data: finance, lending, healthcare, insurance, e-commerce refunds and government services. For an internal assistant that only reads documents, simple tool limits and logs are usually enough. For an agent that acts on customers' accounts, formal rules enforced outside the model, whether through Greenlight or your own code, are worth the effort.</p>
<p>If you want an AI agent built with these guardrails from day one, see my <a href="/ai-agent-development/">AI agent development service</a>.</p>
""",
    'sources': [
        ('AWS: AWS Greenlight product page', 'https://aws.amazon.com/greenlight/'),
        ("AWS What's New: AWS Greenlight is now available in preview (1 December 2026)", 'https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/'),
        ('AWS Greenlight user guide: What is Greenlight?', 'https://docs.aws.amazon.com/greenlight/latest/userguide/what-is-greenlight.html'),
        ('Futurum: AWS Greenlight checks whether agents can skip required steps', 'https://futurumgroup.com/insights/aws-greenlight-checks-whether-agents-can-skip-required-steps/'),
        ('my2cents.ai: AWS Greenlight, first impressions from the preview', 'https://www.my2cents.ai/deep-dive/aws-greenlight/'),
    ],
    'faq': [
        ('What are AI agent guardrails?', 'Rules enforced outside the AI model that control which actions an agent can take, in what order and up to what limits, such as refund caps or required approvals.'),
        ('What is AWS Greenlight?', 'An AWS automated reasoning service, in preview since 1 December 2026, that drafts rules for AI agents, mathematically checks that no sequence of actions breaks them, and enforces them at a gateway outside the agent.'),
        ('Is AWS Greenlight free?', 'AWS did not publish a separate price for Greenlight at the preview launch. Check the AWS product page for current pricing.'),
        ('Can Greenlight be used with Claude Code?', 'Yes. AWS lists Kiro, Claude Code and Codex as tools you can use to work with Greenlight.'),
        ('Why not just tell the agent the rules in its prompt?', 'Models follow instructions most of the time, not always. Long conversations, unusual requests or prompt injection can lead an agent to skip a rule, so important rules need enforcement in code.'),
        ('What is automated reasoning?', 'Using mathematical logic to prove that a system always follows a rule, by checking every possible case instead of testing a sample.'),
        ('Do small businesses need AI agent guardrails?', 'Yes, scaled to the risk. Every agent should have limited tools, hard limits in code, logs and human approval for risky actions. Formal verification matters most in finance, healthcare and other regulated work.'),
        ('Can you build a secure AI agent for my business?', 'Yes. See my <a href="/ai-agent-development/">AI agent development service</a>.'),
    ],
}
