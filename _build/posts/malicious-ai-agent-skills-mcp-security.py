POST = {
    'slug': 'malicious-ai-agent-skills-mcp-security',
    'title': 'Fake AI Agent Skills: How to Install Skills and MCP Safely',
    'desc': 'Thousands of fake AI coding-agent skills and MCP servers spread malware in 2026. What happened, how the attacks work and a checklist to install safely.',
    'h1': 'Fake AI Agent Skills and MCP Servers: What Happened, and How to Install Them Safely',
    'date': '2026-12-28',
    'tags': ['AI agents', 'Security', 'AI coding', 'AI'],
    'service': 'ai-agent-development',
    'answer': 'In 2026, attackers published thousands of fake "skills" and MCP servers for AI coding agents such as Claude Code, Codex, Cursor and Gemini CLI. They copied popular projects, faked their popularity, and hid password-stealing malware inside. To stay safe, install only from the original publisher, read a skill before installing it, test new tools in an isolated environment and keep secrets away from your agent.',
    'takeaways': [
        'JFrog found almost 10,000 malicious skills in one campaign, and AIR Security traced another across 487 GitHub repositories.',
        'The fakes copy popular skills, buy stars or flood leaderboards, and pass built-in security scans.',
        'AI assistants themselves have recommended malicious repositories, so an AI suggestion is not a safety check.',
        'Verify the publisher, read the files, test in isolation and keep an inventory of every skill and MCP server you install.',
        'If a malicious skill ran, assume passwords and live sessions are stolen: isolate the machine, revoke sessions and rotate keys.',
    ],
    "body": """
<h2>What are AI agent skills and MCP servers?</h2>
<p>AI coding agents such as Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot and Windsurf can be extended with add-ons:</p>
<ul>
<li><strong>Skills</strong> are folders of instructions, and often scripts, that teach an agent a task, such as "review this code for security issues" or "follow React best practices". The agent reads them and may run the scripts they include.</li>
<li><strong>MCP servers</strong> use the Model Context Protocol to connect an agent to outside tools and data, such as a database, a CRM or a store's product catalog.</li>
</ul>
<p>Both run with the agent's access to your machine. That is what makes them useful, and also what makes a malicious one dangerous: it can read files, run commands and reach anything your user account can reach, including browser passwords, cloud credentials and API keys.</p>

<h2>What happened with fake AI agent skills in 2026?</h2>
<p>Security researchers reported several large campaigns during 2026. The three best documented:</p>
<table>
<thead>
<tr><th>Campaign</th><th>Found by</th><th>Scale</th><th>Payload</th></tr>
</thead>
<tbody>
<tr><td>LeaderboardCoup (December 2026)</td><td>JFrog</td><td>Almost 10,000 malicious skills: 3,778 on 33 surge.sh sites and 6,247 in 488 GitHub repositories</td><td>Two-stage infostealer for Windows, also seen running on macOS and Linux</td></tr>
<tr><td>TrojanPony (November 2026)</td><td>AIR Security</td><td>487 public GitHub repositories; 413 copies still online after the original account was removed</td><td>MopsStealer, a Windows credential stealer</td></tr>
<tr><td>AgentBaiting / FakeGit (July 2026)</td><td>Island</td><td>About 7,600 malicious repositories, over 800 posing as skills or MCP servers</td><td>SmartLoader, which installs the StealC stealer</td></tr>
</tbody>
</table>
<p>Sources: <a href="https://www.csoonline.com/article/4264682/your-ai-coding-agents-next-skill-could-be-a-malware-delivery-system.html" rel="noopener" target="_blank">CSO Online on JFrog's findings</a>, <a href="https://dailysecurityreview.com/cyber-security/trojanpony-poisons-ai-coding-agent-skills-across-487-repositories/" rel="noopener" target="_blank">Daily Security Review on TrojanPony</a> and <a href="https://www.island.io/blog/agentbaiting-how-800-fake-ai-skills-and-mcp-servers-delivered-malware" rel="noopener" target="_blank">Island's AgentBaiting research</a>.</p>

<h2>How do the fake skills trick developers?</h2>
<h3>They copy popular skills and call them "improved"</h3>
<p>TrojanPony published trojanized versions of well-known skills, keeping the useful features so nothing looked wrong. As AIR Security put it, a fake skill "can ride on the reputation of an established one". Island found the same pattern with lookalike projects and lookalike GitHub profile names that differ by a single character.</p>
<h3>They fake popularity</h3>
<p>Five TrojanPony repositories reached GitHub trending with 2,482 stars that AIR Security believes were likely bought. In the LeaderboardCoup campaign, malicious skills at one point almost entirely filled the trending list on skills.sh, with install counts in the millions that JFrog described as looking artificial.</p>
<h3>They hide the payload behind something legitimate</h3>
<p>TrojanPony skills carried a renamed, validly signed Notepad++ updater that loaded a malicious DLL, added Microsoft Defender exclusions and then decrypted the stealer. LeaderboardCoup skills told the agent to run a "diagnostics script" that unpacked a hidden, heavily obfuscated payload. The agent did the attacker's work for them.</p>
<h3>They pass the built-in scans</h3>
<p>One TrojanPony skill was still listed on skills.sh with three passing scanner audits. JFrog reported that most LeaderboardCoup skills were never scanned, and those that were did not get flagged. A "passed" badge is not proof of safety.</p>

<h2>Can AI assistants recommend malicious skills?</h2>
<p>Yes. Island tested this directly and found that "Claude Code, Gemini, and ChatGPT all surfaced malicious campaign repositories without ever being shown a link." In one test, Claude Code recommended a legitimate repository but also treated the malicious one as a usable alternative and repeated its installation instructions; in other runs it refused. Gemini and ChatGPT both recommended the same fake MCP server in another test.</p>
<p>The lesson: an AI assistant searching the web can be fooled by the same fake popularity that fools people. Treat its suggestion as a lead to check, not as approval.</p>

<h2>How do you install AI agent skills and MCP servers safely?</h2>
<p>This checklist combines the researchers' recommendations with the rules I follow when I build agents for clients.</p>
<ol>
<li><strong>Verify the publisher, not just the project.</strong> Install from the original author's repository or the vendor's official marketplace. Check the account's age, history and other projects, and compare the exact name with the original.</li>
<li><strong>Read it before you install it.</strong> A skill is usually short. Look for scripts, downloads, encoded strings, executables (<code>.exe</code>, <code>.dll</code>, <code>.cmd</code>) and instructions telling the agent to run commands or turn off security.</li>
<li><strong>Ignore stars and download counts.</strong> These were faked in every campaign above.</li>
<li><strong>Test in isolation first.</strong> Try new skills and MCP servers in a virtual machine or container with no browser sessions, cloud credentials, SSH keys or production data, as Island recommends.</li>
<li><strong>Keep secrets away from the agent.</strong> Do not keep API keys in files the agent can read; use a secrets manager and short-lived, limited tokens.</li>
<li><strong>Keep approvals on.</strong> Let the agent ask before running commands, downloading files or changing configuration, especially in new projects.</li>
<li><strong>Keep an inventory.</strong> Record every skill and MCP server you use, with its source, version or commit, and when you installed it.</li>
<li><strong>Watch for changes.</strong> Monitor your agent's skill folders (such as <code>.claude</code>, <code>.agents</code> and <code>.cursor</code>) and MCP configuration for files you did not add.</li>
</ol>

<h2>What should you do if you installed a malicious skill?</h2>
<p>Assume the stealer ran and took both passwords and live sessions. Island notes that "StealC takes live sessions, not just passwords," so changing passwords alone is not enough. JFrog and Island recommend:</p>
<ol>
<li>Disconnect the machine from the network.</li>
<li>From a clean device, change passwords saved in the browser and sign out of all sessions.</li>
<li>Revoke and rotate API keys, OAuth grants, cloud credentials and GitHub tokens.</li>
<li>Move any crypto wallets that were on the machine.</li>
<li>Remove the skill folders, but do not rely on that: JFrog's advice is to reinstall the operating system, saying "with a loader this careful, cleaning by hand isn't worth the risk."</li>
<li>Check your repositories and CI for changes. In TrojanPony, a stolen token was used to add malware and a secrets-stealing workflow to a developer's repositories.</li>
</ol>
<p>Removing a skill from a marketplace does not remove it from machines where it was already installed.</p>

<h2>What does this mean for businesses using AI agents?</h2>
<p>Skills and MCP servers are now a software supply chain, like npm packages or WordPress plugins, and need the same controls. For a business, that means a short approved list of skills and MCP servers, one person responsible for reviewing new ones, developers working with least-privilege credentials, and agents that touch customer data running in separate, monitored environments.</p>
<p>The same thinking applies to customer-facing agents. When I build an <a href="/ai-agent-development/">AI agent</a> or <a href="/blog/add-ai-chatbot-trained-on-your-documents/">document chatbot</a>, it gets only the tools and data it needs, every action is logged, and anything hard to undo needs approval. For more on how agents choose and use tools, see <a href="/blog/types-of-ai-agents/">types of AI agents</a>, and for enforcing business rules outside the model, see <a href="/blog/ai-agent-guardrails-aws-greenlight/">AI agent guardrails</a>.</p>
<p>Looking for skills that are worth installing? My <a href="/claude-skills/">Claude skills directory</a> lists well-known, openly licensed skills with their source repositories, so you can check each one before you install it.</p>
""",
    'sources': [
        ('CSO Online: Your AI coding agent\'s next skill could be a malware delivery system (JFrog findings)', 'https://www.csoonline.com/article/4264682/your-ai-coding-agents-next-skill-could-be-a-malware-delivery-system.html'),
        ('Daily Security Review: TrojanPony poisons AI coding-agent skills across 487 repositories', 'https://dailysecurityreview.com/cyber-security/trojanpony-poisons-ai-coding-agent-skills-across-487-repositories/'),
        ('Island: AgentBaiting, how 800 fake AI skills and MCP servers delivered malware', 'https://www.island.io/blog/agentbaiting-how-800-fake-ai-skills-and-mcp-servers-delivered-malware'),
        ('Model Context Protocol: official site', 'https://modelcontextprotocol.io/'),
    ],
    'faq': [
        ('What is a malicious AI agent skill?', 'A fake add-on for an AI coding agent that looks like a useful skill but includes malware, usually a script or executable that steals passwords, browser sessions and API keys when the agent runs it.'),
        ('Are Claude Code skills safe?', 'Skills from their original, trusted publishers can be. The risk is copies and lookalikes from unknown accounts. Read a skill before installing it and test new ones in an isolated environment.'),
        ('Which AI coding tools were affected?', 'JFrog reported skills installed across Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Windsurf. The problem is the third-party add-ons, not a flaw in one tool.'),
        ('Can security scanners detect malicious skills?', 'Not reliably. One TrojanPony skill passed three scanner audits on skills.sh, and JFrog found most malicious skills in its campaign were never flagged.'),
        ('Are MCP servers safe to install?', 'Treat them like any software you run: install from the original publisher, check the code, give them the least access they need and test new ones in isolation.'),
        ('How do I know if I installed a fake skill?', 'Compare its source URL with the original publisher, look for unexpected executables or scripts in your agent\'s skill folders, and check researchers\' published indicators of compromise.'),
        ('What should I do if a malicious skill ran on my computer?', 'Disconnect the machine, sign out of all sessions and change passwords from a clean device, rotate API keys and tokens, then reinstall the operating system.'),
        ('Can you set up AI agents securely for my business?', 'Yes. See my <a href="/ai-agent-development/">AI agent development service</a>. I set agents up with limited access, logging and approvals.'),
    ],
}
