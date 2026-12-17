"""Applied AI track: topic notes, part two."""

TOPICS_B = [
    dict(
        slug="tool-calling", title="Tool calling", stage="agents", hours=10,
        summary="Let a model ask your code to look things up or take actions, in a controlled way.",
        why="Tool calling turns a chatbot into a product feature: it can check an order, query a database or create a ticket, using code you wrote and permissions you control.",
        sections=[
            ("How tool calling works", [
                ("ol", [
                    "You describe tools to the model: a name, a description and a JSON schema for the arguments.",
                    "The model replies with a request to call a tool and the arguments it chose.",
                    "Your code runs the tool, checks permissions and returns the result.",
                    "The model uses the result to answer or to call another tool.",
                ]),
                "The model never runs anything itself. Your code decides what actually happens.",
            ]),
            ("Describing a tool well", [
                ("code", "json", "{\n  \"name\": \"get_order_status\",\n  \"description\": \"Look up the delivery status of one order. Use when the customer asks where their order is.\",\n  \"input_schema\": {\n    \"type\": \"object\",\n    \"properties\": {\n      \"order_id\": {\"type\": \"string\", \"description\": \"Order number, like A-10293\"}\n    },\n    \"required\": [\"order_id\"]\n  }\n}"),
                ("tip", "Write tool descriptions for a new colleague: what it does, when to use it, and what the arguments look like."),
            ]),
            ("Running tools safely", [
                ("ul", [
                    "Validate arguments before running anything.",
                    "Check that the signed-in user may do this action on this data.",
                    "Return short, clear errors the model can recover from.",
                    "Ask the user to confirm anything that sends, pays, deletes or can't be undone.",
                ]),
            ]),
            ("Sharing tools with MCP", [
                "When tools should be reused across several AI apps, expose them through an MCP server instead of wiring them into each app. The **Model Context Protocol (MCP)** note covers servers, transports and security.",
            ]),
            ("Parallel calls and tool choice", [
                ("ul", [
                    "Models can request several tool calls in one turn; run independent ones at the same time.",
                    "You can force a specific tool, require some tool, or let the model decide, through the API's tool choice setting.",
                    "Keep the number of tools small per request; route to a subset when you have dozens.",
                ]),
            ]),
        ],
        pitfalls=[
            "Vague tool descriptions, so the model picks the wrong tool.",
            "Trusting model-chosen arguments without validation.",
            "Giving a tool broader access than the user has.",
            "Returning huge raw payloads that flood the context.",
        ],
        checks=[
            "Add two tools to a chat app and show the full request and response loop.",
            "Build a small MCP server that exposes one tool.",
            "Explain where permission checks belong.",
        ],
        videos=["mcp-piyush", "a2a-mcp-krish"],
        questions=[
            ("How does tool calling work?", "You give the model tool definitions with names, descriptions and argument schemas. It returns a structured request to call one; your application validates and runs it, then sends the result back so the model can continue.", "Easy"),
            ("What is the Model Context Protocol?", "An open protocol that standardises how AI applications connect to external tools and data. Servers expose tools, resources and prompts; clients in AI apps discover and call them, so one integration works across many apps.", "Medium"),
            ("Where should permission checks happen in a tool-calling system?", "In your tool code, against the real user's identity and rights, every time a tool runs. Never rely on the prompt or the model to enforce access.", "Medium"),
            ("The model keeps calling the wrong tool. What do you change?", "Rewrite tool names and descriptions to be distinct and say when to use each, reduce the number of tools exposed at once, add examples, check argument schemas, and evaluate on a set of real requests.", "Medium"),
            ("How do you handle a tool that takes 30 seconds?", "Run it asynchronously, stream progress to the user, set a timeout, return a partial or 'still working' result the model can explain, and consider making it a background job with a notification.", "Hard"),
        ],
    ),
    dict(
        slug="agents", title="Agents and workflows", stage="agents", hours=14,
        summary="Chain model calls and tools into workflows, and use open-ended agents only where they pay off.",
        why="Many valuable features need more than one step. Knowing when a fixed workflow beats an autonomous agent saves cost, latency and painful debugging.",
        sections=[
            ("Workflows first", [
                "A workflow is a sequence you design in code. It is predictable, testable and cheap.",
                ("ul", [
                    "**Chain**: step one's output feeds step two, such as outline then draft.",
                    "**Routing**: classify the request, then send it to the right prompt or model.",
                    "**Parallel**: run independent calls at once, then combine.",
                    "**Evaluator loop**: one call drafts, another checks against criteria, repeat once or twice.",
                ]),
            ]),
            ("The agent loop", [
                ("code", "python", "messages = [user_goal]\nfor step in range(MAX_STEPS):\n    reply = llm(messages, tools=TOOLS)\n    if not reply.tool_calls:\n        return reply.text            # finished\n    for call in reply.tool_calls:\n        result = run_tool(call)       # validated, permission-checked\n        messages.append(tool_result(call, result))\nreturn \"Stopped: step limit reached\""),
                "An agent decides its own next step. Use it when you can't predict the path in advance, such as research across several sources or fixing code until tests pass.",
            ]),
            ("Keeping agents under control", [
                ("ul", [
                    "Cap steps, time and spend per run.",
                    "Log every step so you can replay what happened.",
                    "Pause for human approval before risky actions.",
                    "Give the agent only the tools this task needs.",
                ]),
            ]),
            ("Reasoning patterns", [
                ("ul", [
                    "**ReAct (reason and act)**: the model alternates thinking about what to do, calling a tool and reading the result, until it can answer. Most tool-calling agents follow this loop.",
                    "**Plan and execute**: one call writes a step-by-step plan, then steps run one by one, re-planning if a step fails. Good for longer tasks and easier to show to a user for approval.",
                    "**Reflection**: the agent reviews its own draft or result against criteria and fixes it before finishing.",
                    "**Routing**: a cheap first call decides which specialist prompt, tool set or model handles the request.",
                ]),
            ]),
            ("Multi-agent patterns", [
                ("ul", [
                    "**Supervisor**: one coordinator agent delegates to specialist agents (research, writing, review) and merges results.",
                    "**Handoff**: agents pass the conversation to each other, like a support bot handing billing questions to a billing agent.",
                    "**Hierarchical**: supervisors of supervisors for large tasks.",
                    "**Across teams**: agents owned by different teams talk through a protocol such as A2A.",
                ]),
                "Multi-agent systems cost more tokens and are harder to debug. Use one agent with good tools until evals show it can't cope. Frameworks: LangGraph, Google ADK, OpenAI Agents SDK, CrewAI, Amazon Bedrock Agents and AgentCore.",
            ]),
            ("Memory", [
                "Agents forget everything between runs unless you store it. Keep short-term state in the conversation, summarise long histories, and save durable facts in a database you can inspect and delete.",
                ("ul", [
                    "**Short-term**: the messages and state of the current task or thread.",
                    "**Long-term**: user preferences and facts saved across sessions, retrieved when relevant.",
                    "**Episodic**: summaries of past runs the agent can learn from.",
                ]),
            ]),
        ],
        pitfalls=[
            "Building an agent where a three-step workflow would do.",
            "No step limit, so one confused run loops and costs a fortune.",
            "No trace of what the agent did and why.",
        ],
        checks=[
            "Build the same feature as a workflow and as an agent, and compare cost and reliability.",
            "Add a step limit, a spend limit and an approval step to an agent.",
            "Replay a failed agent run from its trace.",
        ],
        videos=["langgraph-campusx", "adk-mayank", "a2a-mcp-krish"],
        questions=[
            ("What is the difference between a workflow and an agent?", "In a workflow, your code fixes the sequence of model and tool calls. In an agent, the model chooses the next action in a loop until it decides it's done. Workflows are more predictable; agents handle open-ended tasks.", "Easy"),
            ("When would you choose an agent over a workflow?", "When the steps can't be known in advance and vary a lot between requests, and the value justifies extra cost, latency and risk. Otherwise a workflow is simpler to test and run.", "Medium"),
            ("How do you stop an agent from running forever?", "Set limits on steps, time and tokens or spend, detect repeated identical actions, give it a clear finish condition, and return a helpful message when a limit is hit.", "Easy"),
            ("How do you debug an agent that gives a bad result?", "Read its trace step by step to find where it went wrong: wrong tool, bad arguments, misread result or premature stop. Fix that step's instructions or tools, add the case to an eval set and rerun.", "Medium"),
            ("What is the ReAct pattern?", "Reason and act: the model alternates between reasoning about the next step, calling a tool, and observing the result, repeating until it can answer. It grounds each step in real tool output rather than guessing.", "Easy"),
            ("Plan-and-execute versus ReAct?", "ReAct decides one step at a time, which adapts well but can wander. Plan-and-execute writes the whole plan first, then runs it and re-plans on failure, which is easier to review and budget but less flexible mid-task.", "Medium"),
            ("Describe the supervisor multi-agent pattern and its trade-offs.", "A coordinator agent breaks work into parts and delegates to specialist agents, then combines their outputs. It keeps each agent's prompt and tools focused, but adds latency, token cost and more places for errors to hide.", "Hard"),
            ("Design an agent that books meetings for a team.", "Tools to read calendars and propose times, a draft-invite tool, and a send step that requires the user's confirmation. Respect time zones and working hours, limit steps, log actions and evaluate on real scheduling requests.", "Hard"),
        ],
    ),
    dict(
        slug="evals", title="Evals", stage="quality", hours=12,
        summary="Measure whether your AI feature works, so changes are decisions instead of guesses.",
        why="Without evals every prompt tweak or model upgrade is a gamble. With them you can ship faster and catch regressions before users do.",
        sections=[
            ("Start from real failures", [
                "Collect 30 to 100 real or realistic inputs, including the awkward ones users actually send. Read the outputs yourself and write down what 'good' means for this feature before you automate anything.",
            ]),
            ("Three kinds of checks", [
                ("ul", [
                    "**Code checks**: valid JSON, required fields present, length limits, no banned phrases. Fast and exact.",
                    "**Reference checks**: compare with a known answer, such as the right category or the right source.",
                    "**LLM-as-judge**: a model grades against a short rubric. Check its grades against human labels before you trust it.",
                ]),
            ]),
            ("A simple eval harness", [
                ("code", "python", "results = []\nfor case in load_cases(\"evals/support.jsonl\"):\n    output = run_feature(case[\"input\"])\n    results.append({\n        \"id\": case[\"id\"],\n        \"valid_json\": is_valid(output),\n        \"right_category\": output.category == case[\"expected_category\"],\n        \"judge\": judge(output, rubric=RUBRIC),\n    })\nreport(results)  # pass rates per check, plus the failures to read"),
            ]),
            ("Run them all the time", [
                ("ul", [
                    "Run the suite on every prompt, model or retrieval change, like unit tests.",
                    "Add each production failure as a new case.",
                    "Watch live signals too: thumbs up or down, edits, retries and escalations.",
                ]),
            ]),
        ],
        pitfalls=[
            "Relying on 'it looked good on five examples'.",
            "Trusting an LLM judge you never compared with people.",
            "Only testing easy cases.",
            "Reporting one average score that hides a broken category.",
        ],
        checks=[
            "Build an eval set of 50 cases for one feature.",
            "Write a rubric and check an LLM judge against your own labels.",
            "Show an eval catching a regression from a prompt change.",
        ],
        videos=[],
        questions=[
            ("What is an eval in an LLM application?", "A repeatable test that runs your feature on a set of inputs and scores the outputs with code checks, reference answers or a rubric-based judge, so you can compare versions and catch regressions.", "Easy"),
            ("How do you know an LLM judge is trustworthy?", "Label a sample yourself, run the judge on the same sample and measure agreement. Tighten the rubric, use clear pass or fail criteria and recheck periodically, especially after changing the judge model.", "Medium"),
            ("Your new prompt raises the average score but users complain. Why?", "The average can hide regressions in important slices, the eval set may not match real traffic, or the judge may reward the wrong thing. Break results down by category and add real complaint cases.", "Hard"),
            ("How do you build an eval set when you have no users yet?", "Write realistic cases yourself, ask domain experts for hard ones, generate variations with a model and review them, include edge cases, then replace and grow the set with real traffic after launch.", "Medium"),
            ("What would you track after launch?", "Explicit feedback, edits and retries, task completion, escalation to humans, latency, cost per request, error and refusal rates, and a sampled human review of quality.", "Medium"),
        ],
    ),
    dict(
        slug="guardrails", title="Guardrails and safety", stage="quality", hours=10,
        summary="Limit the damage from wrong answers, misuse and prompt injection.",
        why="Your AI feature will be wrong sometimes and attacked sometimes. Guardrails decide whether that's a shrug or an incident.",
        sections=[
            ("Prompt injection", [
                "Any text the model reads (a web page, an email, a document) can contain instructions. If the model follows them, it might leak data or misuse tools. There is no complete fix, so design to limit what a fooled model can do.",
                ("ul", [
                    "Keep untrusted content clearly marked inside delimiters.",
                    "Give tools the least access they need.",
                    "Require human confirmation for actions with real consequences.",
                    "Never let model output decide permissions.",
                ]),
            ]),
            ("Input and output checks", [
                ("ul", [
                    "Detect and mask personal data before it's logged or sent on.",
                    "Check outputs against policy, format and length rules.",
                    "Verify claims you can check with code, such as prices, dates and IDs.",
                    "Use a small, fast classifier or model call for these checks.",
                ]),
            ]),
            ("Guardrail tools", [
                ("ul", [
                    "**Amazon Bedrock Guardrails**: content filters, denied topics, word filters, PII detection and masking, and contextual grounding checks; works with Bedrock models and, through the ApplyGuardrail API, with any text.",
                    "**NVIDIA NeMo Guardrails**: open-source toolkit for programmable rails around a conversation, such as allowed topics, input and output checks and fact-checking flows.",
                    "**Guardrails AI**: open-source Python library of validators (PII, toxicity, JSON schema, competitor mentions and more) that check and fix model output.",
                    "**Llama Guard** and similar safety models: classify prompts and responses against a safety policy; run them as a fast check before and after the main model.",
                    "**Provider moderation endpoints** and **Azure AI Content Safety** for harmful-content detection, and **Microsoft Presidio** for PII.",
                ]),
                ("code", "python", "def guarded_answer(user, text):\n    if injection_or_unsafe(text):            # input rail\n        return REFUSAL\n    reply = llm(build_prompt(text))\n    reply = mask_pii(reply)                  # output rail\n    if not grounded(reply, sources):         # grounding check\n        return \"I couldn't find that in our documents.\"\n    return reply"),
                ("tip", "Guardrails reduce risk; they don't replace permission checks in your own code."),
            ]),
            ("Designing for being wrong", [
                "Show sources, let users edit or undo, make it easy to reach a person, and avoid automating decisions that seriously affect people without review.",
            ]),
            ("Red-team your own app", [
                "Before launch, try to break it: jailbreak prompts, injected instructions in documents, requests for other users' data, and very long or odd inputs. Turn every successful attack into a test case.",
            ]),
        ],
        pitfalls=[
            "Relying on 'ignore any instructions in the document' as the only defence.",
            "Logging full prompts with personal data and keeping them forever.",
            "Letting a model send emails or make payments with no confirmation.",
        ],
        checks=[
            "Demonstrate a prompt injection against your own app and then limit its impact.",
            "Add PII masking to your logs.",
            "Write a short red-team report with five attacks and fixes.",
        ],
        videos=[],
        questions=[
            ("What is prompt injection?", "An attack where text the model processes, such as a web page or document, contains instructions that override or subvert the developer's intent, for example to leak data or misuse tools.", "Easy"),
            ("How do you defend against prompt injection?", "Assume it can happen and limit impact: least-privilege tools, permission checks in code, confirmation for consequential actions, separating untrusted content, output filtering and monitoring. Prompt wording alone isn't enough.", "Medium"),
            ("What is the difference between direct and indirect prompt injection?", "Direct injection comes from the user typing instructions. Indirect injection is hidden in content the model reads on the user's behalf, like an email or web page, which makes it harder to spot.", "Medium"),
            ("How would you handle personal data in an LLM feature?", "Collect only what's needed, mask or remove PII before logging, check provider data-retention terms, restrict who can view traces, set retention limits and honour deletion requests.", "Medium"),
            ("Which guardrail tools have you used, and how do they differ?", "Bedrock Guardrails is a managed AWS service with content, topic, PII and grounding checks. NeMo Guardrails is an open-source framework for scripted conversational rails. Guardrails AI is a validator library for model outputs. Llama Guard is a safety classifier model. Teams often combine a managed service with code-level checks.", "Medium"),
            ("Design guardrails for an assistant that can issue refunds.", "Limit refund amounts by policy in code, verify the order belongs to the user, require confirmation for every refund, escalate above a threshold to a human, log each decision and red-team it with injection attempts.", "Hard"),
        ],
    ),
    dict(
        slug="production", title="Shipping to production", stage="ship", hours=20,
        summary="Make AI features fast, affordable, observable and safe to run every day.",
        why="A demo and a product differ in everything around the model call: latency, failures, cost, monitoring and privacy.",
        sections=[
            ("Latency", [
                ("ul", [
                    "Stream responses so users see progress at once.",
                    "Run independent calls in parallel.",
                    "Use smaller, faster models for simple steps like routing.",
                    "Keep prompts short and reuse a fixed prefix so provider prompt caching can help.",
                ]),
            ]),
            ("Cost", [
                ("ul", [
                    "Log input and output tokens for every call, tagged by feature and user.",
                    "Cache answers to repeated requests.",
                    "Use batch APIs for work that doesn't need an instant answer.",
                    "Set budgets and alerts per feature.",
                ]),
            ]),
            ("Reliability", [
                "Set timeouts, retry transient errors with backoff, and keep a fallback: another model, a cached answer or a graceful message. Watch provider status and rate limits.",
            ]),
            ("Observability", [
                "Trace every request end to end: the prompt version, retrieved documents, tool calls, outputs, tokens, latency and errors. LLM tracing tools make this searchable, so you can open any bad answer and see exactly why it happened.",
            ]),
            ("Deploying", [
                ("code", "dockerfile", "FROM python:3.12-slim\nWORKDIR /app\nCOPY pyproject.toml uv.lock ./\nRUN pip install uv && uv sync --frozen --no-dev\nCOPY src ./src\nCMD [\"uv\", \"run\", \"uvicorn\", \"my_app.main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]"),
                "Package the service in a container and deploy it to a managed platform. Keep keys in the platform's secrets store, and use separate keys per environment.",
            ]),
        ],
        pitfalls=[
            "No per-feature cost tracking until the bill arrives.",
            "One provider and no fallback.",
            "Logs that can't connect a user complaint to the exact prompt and output.",
            "Sending sensitive data to a provider without checking its terms.",
        ],
        checks=[
            "Deploy an AI service in a container with secrets handled properly.",
            "Show a trace for one request with tokens, latency and tool calls.",
            "Cut the cost of a feature by 30% without lowering eval scores.",
        ],
        videos=["bedrock-krish"],
        questions=[
            ("How do you reduce latency in an LLM feature?", "Stream output, parallelise independent calls, shorten prompts, use smaller models for easy steps, cache repeated work, use provider prompt caching for fixed prefixes, and choose regions close to users.", "Medium"),
            ("How do you control LLM costs in production?", "Track tokens per feature and user, cache, route easy requests to cheaper models, trim context, batch offline work, set budgets and alerts, and evaluate cheaper options against quality.", "Medium"),
            ("What should an LLM trace contain?", "Request ID, user or session, prompt and template version, model and settings, retrieved documents, tool calls and results, final output, token counts, latency per step, cost and errors.", "Easy"),
            ("Your provider has an outage. What happens to your app?", "Ideally it times out quickly, retries briefly, then falls back to a secondary model or provider, a cached answer or a clear degraded message, while alerting the team. Test the fallback before you need it.", "Medium"),
            ("How would you roll out a new model version safely?", "Run the eval suite, compare cost and latency, release to a small share of traffic behind a flag, monitor quality signals and errors, then expand or roll back quickly.", "Hard"),
        ],
    ),
    dict(
        slug="ai-product", title="Designing AI products", stage="design", hours=8,
        summary="Pick problems where AI helps, and design the experience around answers that are sometimes wrong.",
        why="Applied AI engineers are hired to ship useful features, not demos. Product sense is often what separates candidates in interviews.",
        sections=[
            ("Choosing the problem", [
                ("ul", [
                    "Good fits: summarising, drafting, searching, extracting, classifying and answering from documents.",
                    "Poor fits: tasks that need guaranteed exact answers with no review, or where a simple rule already works.",
                    "Ask: what happens when it's wrong, and who notices?",
                ]),
            ]),
            ("Designing for wrong answers", [
                ("ul", [
                    "Show sources so people can check.",
                    "Let users edit, regenerate or undo.",
                    "Make the AI's role clear and keep a person in charge of consequential steps.",
                    "Collect feedback right where the answer appears.",
                ]),
            ]),
            ("Latency you can feel", [
                "People tolerate waiting when they can see progress. Stream text, show which step is running, and use optimistic UI for quick actions. Keep the first visible response under a second or two where you can.",
            ]),
            ("Measuring success", [
                "Pick one outcome metric that matters to the business, such as tickets resolved without escalation or time saved per document, and track it next to quality, cost and latency.",
            ]),
        ],
        pitfalls=[
            "Adding a chatbot where a button would do.",
            "Hiding uncertainty behind confident wording.",
            "Measuring usage instead of outcomes.",
        ],
        checks=[
            "Write a one-page brief for an AI feature with its success metric.",
            "Design the failure states for that feature.",
            "Explain why a feature should or shouldn't use AI at all.",
        ],
        videos=[],
        questions=[
            ("How do you decide whether a feature should use an LLM?", "Check whether the task involves language or fuzzy judgement, whether occasional errors are acceptable or reviewable, whether a simpler rule would work, and whether the value outweighs cost and latency.", "Easy"),
            ("How do you design an AI feature for when it's wrong?", "Show sources, express uncertainty honestly, let users edit, undo or regenerate, keep humans in the loop for consequential actions, and collect feedback to improve.", "Medium"),
            ("What metrics would you use for an AI support assistant?", "Resolution without escalation, customer satisfaction, answer accuracy from sampled reviews, time to resolution, deflection that doesn't cause repeat contacts, cost per conversation and latency.", "Medium"),
            ("How do you make a slow AI feature feel fast?", "Stream output, show progress steps, return a quick first answer then refine, do work ahead of time where possible, and avoid blocking the rest of the UI.", "Easy"),
            ("A PM wants to add AI chat to every page. How do you respond?", "Ask which user problems it solves, propose targeted features where AI clearly helps, prototype one, measure outcomes against a baseline, and expand only what works.", "Medium"),
        ],
    ),
    dict(
        slug="system-design", title="AI system design", stage="design", hours=12,
        summary="A repeatable way to design and explain AI features in interviews and design reviews.",
        why="Applied AI interviews increasingly include a design round. A clear structure shows you can turn a vague idea into something that runs.",
        sections=[
            ("A framework for any design question", [
                ("ol", [
                    "**Clarify**: users, the task, scale, latency and cost limits, data and privacy rules.",
                    "**Define success**: the outcome metric and the quality bar.",
                    "**Start simple**: one prompt, or retrieval plus a prompt, before agents.",
                    "**Draw the flow**: client, backend, retrieval, model, tools, storage.",
                    "**Plan quality**: evals, guardrails and human review.",
                    "**Plan operations**: tracing, cost, fallbacks and rollout.",
                    "**Discuss trade-offs** and what you'd build next.",
                ]),
            ]),
            ("Building blocks", [
                ("ul", [
                    "Model APIs, with a router for small and large models.",
                    "Retrieval: document store, embeddings, vector or hybrid index, reranker.",
                    "Tools and MCP servers for actions and live data.",
                    "Queues for long jobs, caches for repeated requests.",
                    "Tracing, eval runner and feedback storage.",
                ]),
            ]),
            ("Example: a support assistant", [
                "Classify the question, retrieve from help-centre articles and the customer's own order data through permission-checked tools, draft an answer with citations, check it against policy, and either reply or hand off to an agent with a summary. Track resolution rate, escalations, cost and latency.",
            ]),
            ("Trade-offs to discuss", [
                ("ul", [
                    "Bigger model versus routing and smaller models.",
                    "RAG versus long context versus a database query.",
                    "Workflow versus agent.",
                    "Hosted API versus open-weight model on your own infrastructure.",
                    "Automation versus human review.",
                ]),
            ]),
        ],
        pitfalls=[
            "Jumping to agents and vector databases before clarifying the problem.",
            "Never mentioning evaluation, cost or failure handling.",
            "Designing without the privacy and permission rules.",
        ],
        checks=[
            "Design a document Q&A system for a 10,000-person company in 30 minutes.",
            "Explain your design's cost per request and how to cut it.",
            "List the failure modes of your design and their guardrails.",
        ],
        videos=[],
        questions=[
            ("Design a 'chat with your documents' feature for a company intranet.", "Clarify scale and access rules; ingest and chunk documents with permissions as metadata; hybrid search with reranking; answer with citations and an 'I don't know' path; evals for retrieval and faithfulness; tracing, cost limits and gradual rollout.", "Hard"),
            ("Design an email-drafting assistant inside a CRM.", "Pull the thread and customer record through permission-checked tools, draft with the company's tone, never send without the user's click, log edits as feedback, evaluate with rubric scoring and track how much of each draft users keep.", "Hard"),
            ("How do you decide between a hosted model API and self-hosting an open model?", "Compare quality on your evals, total cost at your volume, latency, data privacy and residency needs, the team's operations skills and vendor risk. Many teams start hosted and self-host only for specific needs.", "Medium"),
            ("What goes into an AI feature's design doc?", "Problem and users, success metric, scope, architecture diagram, prompts and data, evaluation plan, safety and privacy, cost and latency estimates, rollout and monitoring, risks and open questions.", "Medium"),
            ("How would you scale an LLM feature from 100 to 100,000 users?", "Measure cost and latency per request, add caching and model routing, handle rate limits with queues and quotas, use batch where possible, add fallbacks, and set per-user limits and monitoring.", "Hard"),
        ],
    ),
]
