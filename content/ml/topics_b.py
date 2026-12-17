"""Topic notes, part two. Same block format as topics_a.py."""

TOPICS_B = [
    dict(
        slug="embeddings", title="Embeddings and vector databases", stage="apps", hours=10,
        summary="Turning meaning into numbers so you can search by idea, not by keyword.",
        why="Embeddings power semantic search, recommendations, clustering, deduplication and the retrieval half of RAG.",
        sections=[
            ("What an embedding is", [
                "An embedding model maps text (or images) to a fixed-length vector. Texts with similar meaning land close together, so 'reset my password' sits near 'I can't log in'.",
                ("code", "python", "# pseudo-code: any embedding API looks roughly like this\nvecs = embed([\"reset my password\", \"I can't log in\", \"pizza recipe\"])\nprint(cosine(vecs[0], vecs[1]))   # high\nprint(cosine(vecs[0], vecs[2]))   # low"),
            ]),
            ("Similarity search", [
                "To search, embed the query and find the nearest stored vectors. Exact search compares against everything, which is fine up to roughly a hundred thousand vectors. Beyond that, approximate nearest-neighbour (ANN) indexes such as HNSW trade a little recall for big speed gains.",
            ]),
            ("Vector databases", [
                ("ul", [
                    "Store vectors alongside metadata like source, date and access rights.",
                    "Filter by metadata before or during the vector search.",
                    "Options range from a library (FAISS), to an extension of a database you already run (pgvector), to managed services.",
                ]),
                ("tip", "If you already run Postgres, pgvector is often the simplest place to start."),
            ]),
            ("Hybrid search", [
                "Keyword search (BM25) catches exact terms like error codes and names that embeddings blur. Combining keyword and vector scores usually beats either alone.",
            ]),
        ],
        pitfalls=[
            "Mixing vectors from two different embedding models in one index.",
            "Skipping metadata filters, so users see documents they shouldn't.",
            "Assuming embeddings handle exact IDs and numbers well.",
        ],
        checks=[
            "Build semantic search over 1,000 documents.",
            "Explain HNSW at a high level and its recall trade-off.",
            "Show where hybrid search beats pure vector search.",
        ],
        videos=["fireship-vectordb"],
        questions=[
            ("What is an embedding?", "A dense vector representation produced by a model such that semantically similar inputs have nearby vectors, typically compared with cosine similarity or dot product.", "Easy"),
            ("Why use approximate nearest-neighbour search?", "Exact search is linear in the number of vectors. ANN indexes like HNSW or IVF return near-best matches in sub-linear time, trading a small loss of recall for large speed and cost gains at scale.", "Medium"),
            ("When does keyword search beat vector search?", "For exact strings such as product codes, error messages, names and rare terms, which embeddings may not separate clearly. Hybrid search combines both.", "Medium"),
            ("How do you choose an embedding model?", "Evaluate candidates on retrieval from your own data (recall@k), and weigh language coverage, vector size (storage and speed), max input length, cost and whether you need to self-host.", "Medium"),
            ("You switch embedding models. What must happen to your index?", "Re-embed every document with the new model and rebuild the index. Vectors from different models live in different spaces and can't be compared.", "Easy"),
        ],
    ),
    dict(
        slug="rag", title="Retrieval-augmented generation", stage="apps", hours=18,
        summary="Ground answers in your own documents so the model cites facts instead of inventing them.",
        why="RAG is the most common pattern in production AI apps. It adds fresh and private knowledge without retraining a model.",
        sections=[
            ("The pipeline", [
                ("ol", [
                    "**Ingest**: load documents and clean them.",
                    "**Chunk**: split them into passages of a few hundred tokens.",
                    "**Embed and index**: store vectors with metadata.",
                    "**Retrieve**: find the top passages for a question.",
                    "**Generate**: pass them to the model with instructions to answer only from them and cite sources.",
                ]),
            ]),
            ("A minimal version", [
                ("code", "python", "def answer(question):\n    hits = index.search(embed(question), k=5)\n    context = \"\\n\\n\".join(f\"[{h.id}] {h.text}\" for h in hits)\n    prompt = (\n        \"Answer using only the sources below. Cite them like [id]. \"\n        \"If the answer is not there, say you don't know.\\n\\n\"\n        f\"<sources>\\n{context}\\n</sources>\\n\\nQuestion: {question}\"\n    )\n    return llm(prompt)"),
            ]),
            ("Making retrieval good", [
                ("ul", [
                    "Chunk on natural boundaries like headings, with a little overlap.",
                    "Add titles and section names to each chunk for context.",
                    "Use hybrid search, then a re-ranker model to reorder the top results.",
                    "Rewrite vague or follow-up questions into stand-alone queries.",
                    "Filter by permissions so users only retrieve what they may see.",
                ]),
                ("tip", "Most RAG failures are retrieval failures. Measure whether the right passage was retrieved before blaming the model."),
            ]),
            ("Evaluating RAG", [
                "Score the two halves separately. For retrieval: did the right chunk appear in the top k (recall@k)? For generation: is the answer faithful to the sources and does it actually answer the question?",
            ]),
            ("Beyond basic RAG", [
                "Agentic RAG lets the model search several times and refine its query. Graph-based approaches help with questions that connect many documents. Add them only when simple RAG measurably falls short.",
            ]),
        ],
        pitfalls=[
            "Giant chunks that bury the relevant sentence.",
            "No 'I don't know' path, so the model guesses.",
            "Evaluating only end answers and never checking retrieval.",
        ],
        checks=[
            "Build RAG over a PDF set with citations.",
            "Measure recall@5 on 30 hand-written questions.",
            "Add a re-ranker and show the before and after.",
        ],
        videos=["rag-fcc"],
        questions=[
            ("What problem does RAG solve?", "It gives the model relevant, current or private information at query time, reducing hallucination and avoiding retraining when knowledge changes. It also enables citations.", "Easy"),
            ("How do you choose a chunk size?", "Balance precision and context: small chunks retrieve precisely but lose context; large ones keep context but dilute relevance. Split on document structure, add overlap, and tune size against retrieval recall on your own questions.", "Medium"),
            ("Your RAG app gives wrong answers. How do you debug it?", "Separate retrieval from generation. Check whether the right passage was retrieved; if not, fix chunking, query rewriting, hybrid search or re-ranking. If it was, fix the prompt, context ordering or model choice, and add the case to your eval set.", "Hard"),
            ("What is a re-ranker?", "A model, usually a cross-encoder, that scores each query-passage pair jointly. It is slower than vector search, so it reorders only the top few dozen candidates for better precision.", "Medium"),
            ("RAG vs fine-tuning: when would you use each?", "RAG for knowledge that changes or must be cited. Fine-tuning for behaviour, style, format or narrow skills. They combine well: fine-tune for format, retrieve for facts.", "Medium"),
            ("How would you handle access control in RAG?", "Store permissions as metadata on each chunk and filter retrieval by the requesting user's rights before anything reaches the model. Never rely on the prompt to hide data.", "Hard"),
        ],
    ),
    dict(
        slug="agents", title="Agents and tool use", stage="agents", hours=16,
        summary="Letting models call tools, take steps and finish tasks, with you still in control.",
        why="Agents turn a model from a writer into a doer. They are also where reliability, cost and safety problems multiply, so engineers who build them carefully are in demand.",
        sections=[
            ("Tool calling", [
                "You describe tools with a name, a description and a JSON schema for the arguments. The model decides when to call one and with what arguments. Your code runs the tool and returns the result.",
                ("code", "python", "tools = [{\n    \"name\": \"get_weather\",\n    \"description\": \"Current weather for a city.\",\n    \"input_schema\": {\n        \"type\": \"object\",\n        \"properties\": {\"city\": {\"type\": \"string\"}},\n        \"required\": [\"city\"],\n    },\n}]"),
            ]),
            ("The agent loop", [
                ("ol", [
                    "Send the goal, history and tool definitions to the model.",
                    "If it asks for a tool, run it and append the result.",
                    "Repeat until the model answers or a step limit is reached.",
                ]),
                ("tip", "Always set a maximum number of steps and a cost budget. Loops that never end are the classic agent bug."),
            ]),
            ("Workflows before agents", [
                "Many tasks are a fixed sequence: classify, retrieve, draft, check. A workflow you write in code is cheaper, faster and easier to test than an open-ended agent. Reach for an agent when the steps genuinely can't be known in advance.",
                ("ul", [
                    "**Prompt chaining**: one call's output feeds the next.",
                    "**Routing**: classify the input, then send it down the right path.",
                    "**Parallelisation**: run independent calls at once and combine them.",
                    "**Evaluator-optimiser**: one call drafts, another critiques.",
                ]),
            ]),
            ("Model Context Protocol", [
                "MCP is an open standard for connecting models to tools and data. An MCP server exposes tools and resources once, and any MCP-capable client can use them, instead of writing a custom integration for each app.",
            ]),
            ("Safety and control", [
                ("ul", [
                    "Give each tool the least permission it needs.",
                    "Ask a human before actions that spend money, send messages or delete data.",
                    "Treat tool results as untrusted input; they can contain prompt injection.",
                    "Log every step so you can replay and debug a run.",
                ]),
            ]),
        ],
        pitfalls=[
            "Building a fully autonomous agent where a three-step workflow would do.",
            "Vague tool descriptions, so the model picks the wrong tool.",
            "No step limit, timeout or budget.",
        ],
        checks=[
            "Implement a tool-calling loop without a framework.",
            "Explain when a workflow beats an agent.",
            "Write an MCP server with one useful tool.",
        ],
        videos=["ng-agentic", "anthropic-agents", "mcp-talebi"],
        questions=[
            ("What is an AI agent?", "A system where a model decides which actions to take, uses tools, observes results and loops until a goal is met, rather than producing a single response.", "Easy"),
            ("How does tool or function calling work?", "You pass tool names, descriptions and argument schemas. The model returns a structured call instead of text when a tool would help. Your code executes it and sends back the result for the model to continue.", "Easy"),
            ("When would you not use an agent?", "When the steps are known in advance, latency or cost must be predictable, or errors are expensive. A deterministic workflow with a few model calls is easier to test and cheaper.", "Medium"),
            ("What is MCP?", "The Model Context Protocol, an open standard where servers expose tools, resources and prompts, and clients (AI apps) connect to them. It replaces one-off integrations with a shared interface.", "Medium"),
            ("How do you evaluate an agent?", "Build task suites with known end states, check final outcomes with code where possible, measure success rate, steps, cost and latency, review traces for bad tool use, and test adversarial inputs like injected instructions.", "Hard"),
            ("How would you stop an agent from taking a harmful action?", "Least-privilege tools, allow-lists, human approval for irreversible or costly steps, sandboxed execution, rate and budget limits, input and output filters, and full audit logs.", "Hard"),
        ],
    ),
    dict(
        slug="fine-tuning", title="Fine-tuning", stage="adapt", hours=16,
        summary="Adapting a model's behaviour with your own examples, and knowing when not to.",
        why="Fine-tuning can make a small model match a large one on a narrow task, enforce a format, or capture a style. It is also easy to waste time on, so judgement matters.",
        sections=[
            ("Decide first", [
                ("ul", [
                    "**Prompting** first: fastest to change, no training.",
                    "**RAG** when the problem is missing knowledge.",
                    "**Fine-tuning** when the problem is behaviour: format, tone, a narrow skill, or cost and latency at scale.",
                ]),
                ("tip", "If you can't write 50 good examples of the behaviour you want, you are not ready to fine-tune."),
            ]),
            ("Supervised fine-tuning", [
                "Collect input-output pairs that show exactly the behaviour you want. Quality beats quantity: a few hundred clean, consistent examples often beat thousands of noisy ones. Hold some out for evaluation.",
            ]),
            ("LoRA and QLoRA", [
                "Full fine-tuning updates every weight and needs a lot of GPU memory. LoRA freezes the original weights and learns small low-rank matrices added to some layers, so you train a tiny fraction of the parameters. QLoRA does the same on top of a 4-bit quantised base model, so you can tune fairly large models on a single GPU.",
                ("code", "python", "from peft import LoraConfig, get_peft_model\n\nconfig = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,\n                    target_modules=[\"q_proj\", \"v_proj\"], task_type=\"CAUSAL_LM\")\nmodel = get_peft_model(base_model, config)\nmodel.print_trainable_parameters()"),
            ]),
            ("Preference tuning", [
                "Methods such as DPO train on pairs of a preferred and a rejected answer. They are useful for steering tone and quality once supervised tuning has taught the basics.",
            ]),
            ("Risks", [
                ("ul", [
                    "Catastrophic forgetting of general skills.",
                    "Overfitting to a narrow phrasing of inputs.",
                    "Leaking private training data in outputs.",
                    "Losing safety behaviour from the base model.",
                ]),
            ]),
        ],
        pitfalls=[
            "Fine-tuning to add facts that change weekly.",
            "No baseline comparison against a well-prompted base model.",
            "Inconsistent labels in the training set.",
        ],
        checks=[
            "Argue prompting vs RAG vs fine-tuning for three scenarios.",
            "Explain LoRA's rank and alpha settings.",
            "Fine-tune a small model and show eval results against the base.",
        ],
        videos=["finetune-talebi", "lora-coffee"],
        questions=[
            ("What is LoRA and why is it efficient?", "Low-Rank Adaptation freezes the base weights and learns a pair of small matrices whose product approximates the weight update. Training only those few parameters cuts memory and storage, and adapters can be swapped per task.", "Medium"),
            ("When should you fine-tune instead of using RAG?", "When you need to change behaviour, style, format or a narrow skill, or to make a smaller model do a task cheaply. Use RAG for facts that change or must be cited.", "Medium"),
            ("What is catastrophic forgetting?", "When training on a narrow dataset degrades the model's earlier general abilities. Lower learning rates, fewer epochs, LoRA and mixing in general data reduce it.", "Medium"),
            ("How much data do you need to fine-tune?", "It depends on the task, but for formatting or style a few hundred high-quality examples can be enough. Start small, measure on a held-out eval set, and add data where errors cluster.", "Easy"),
            ("Explain QLoRA.", "It quantises the frozen base model to 4-bit precision to save memory, then trains LoRA adapters in higher precision on top, enabling fine-tuning of large models on modest GPUs with little quality loss.", "Hard"),
        ],
    ),
    dict(
        slug="evals", title="Evaluating AI systems", stage="adapt", hours=12,
        summary="Measuring whether your AI feature actually works, and catching it when it stops working.",
        why="Without evals, every prompt or model change is a guess. Teams that evaluate well ship faster because they can change things with confidence.",
        sections=[
            ("Start from real failures", [
                "Read real outputs. Note what goes wrong and group the failures into categories. Each category becomes something you test. This error analysis beats any generic metric.",
            ]),
            ("Three kinds of checks", [
                ("ul", [
                    "**Code-based checks**: valid JSON, required fields, length, banned phrases, exact matches. Cheap and reliable; use them wherever possible.",
                    "**LLM-as-judge**: a model scores outputs against a clear rubric. Good for tone, faithfulness and helpfulness, but validate the judge against human labels.",
                    "**Human review**: the gold standard for hard cases and for calibrating the judge.",
                ]),
            ]),
            ("A simple eval harness", [
                ("code", "python", "cases = load_jsonl(\"evals/support.jsonl\")\nresults = []\nfor case in cases:\n    out = app(case[\"input\"])\n    results.append({\n        \"id\": case[\"id\"],\n        \"valid_json\": is_valid_json(out),\n        \"correct_category\": parse(out)[\"category\"] == case[\"expected\"],\n    })\nprint(summarise(results))"),
                ("tip", "Run the suite on every prompt or model change, like unit tests. Keep it fast enough that people actually run it."),
            ]),
            ("Online evaluation", [
                "After launch, log inputs and outputs, sample them for review, and track signals such as thumbs up or down, edits, retries and escalations. Feed new failures back into the offline set.",
            ]),
        ],
        pitfalls=[
            "Relying only on public benchmarks.",
            "Using an LLM judge you never checked against humans.",
            "Eval sets so small that noise looks like progress.",
        ],
        checks=[
            "Build a 50-case eval set from real or realistic inputs.",
            "Write a judge prompt and measure its agreement with your labels.",
            "Add evals to CI so regressions block a merge.",
        ],
        videos=["evals-hamel"],
        questions=[
            ("Why are public benchmarks not enough?", "They measure general ability on someone else's tasks and are often contaminated in training data. Your product depends on your inputs, formats and failure costs, which only a task-specific eval captures.", "Easy"),
            ("What is LLM-as-a-judge and what are its risks?", "Using a model to grade outputs against a rubric. Risks include position and length bias, preferring its own style, and inconsistency. Mitigate with clear binary criteria, swapped order, and measuring agreement with human labels.", "Medium"),
            ("How would you evaluate a summarisation feature?", "Define what matters (faithfulness, coverage, length, tone), build a set of real documents, use code checks for length and format, an LLM judge for faithfulness with a validated rubric, and human review on a sample.", "Medium"),
            ("What is the difference between offline and online evaluation?", "Offline runs a fixed test set before release to catch regressions. Online measures behaviour with real users after release through logs, feedback and A/B tests.", "Easy"),
            ("How do you make evals part of the development loop?", "Version the eval set, run it automatically on every prompt, model or code change, report per-category scores, fail the build on regressions, and keep adding new failure cases from production.", "Hard"),
        ],
    ),
    dict(
        slug="llmops", title="MLOps, LLMOps and deployment", stage="ship", hours=24,
        summary="Getting models out of notebooks and keeping them healthy in production.",
        why="Most of an AI engineer's job happens after the demo: serving, monitoring, cost control and safe rollouts.",
        sections=[
            ("Serving", [
                "Wrap model logic in an API. FastAPI is a common choice: typed requests, async support and automatic docs. Stream tokens to the client so users see progress immediately.",
                ("code", "python", "from fastapi import FastAPI\nfrom pydantic import BaseModel\n\napp = FastAPI()\n\nclass Ask(BaseModel):\n    question: str\n\n@app.post(\"/ask\")\nasync def ask(body: Ask):\n    return {\"answer\": await rag_answer(body.question)}"),
            ]),
            ("Packaging and deploying", [
                ("ul", [
                    "Package the service in a Docker image with pinned dependencies.",
                    "Keep secrets in a secret manager, not in the image.",
                    "Deploy with CI/CD and roll out gradually behind a flag.",
                    "Self-hosting open models? Use a dedicated inference server for batching and GPU efficiency.",
                ]),
            ]),
            ("Tracking and reproducibility", [
                "For trained models, track experiments, data versions and metrics, and keep a registry of which model is in production. For LLM apps, version prompts and configuration the same way.",
            ]),
            ("Observability", [
                ("ul", [
                    "Trace every model call: input, output, latency, tokens and cost.",
                    "Watch error rates, timeouts and rate limits.",
                    "Monitor quality signals and data drift over time.",
                    "Alert on cost spikes, not just outages.",
                ]),
            ]),
            ("Cost and latency", [
                ("ul", [
                    "Route easy requests to smaller, cheaper models.",
                    "Cache repeated prompts and use provider prompt caching.",
                    "Trim context: fewer, better retrieved chunks.",
                    "Batch offline jobs and stream interactive ones.",
                ]),
            ]),
            ("Security", [
                "Defend against prompt injection, data leakage through outputs or logs, and abuse such as scraping or jailbreaking. Rate-limit users, redact sensitive data, and keep a human in the loop for high-stakes actions.",
            ]),
        ],
        pitfalls=[
            "No tracing, so failures can't be reproduced.",
            "Shipping a prompt change straight to all users.",
            "Logging raw user data with personal information.",
        ],
        checks=[
            "Containerise and deploy an LLM API with streaming.",
            "Add tracing and a cost dashboard.",
            "Describe a safe rollout and rollback plan.",
        ],
        videos=["fastapi-fcc", "docker-nana", "mlops-fcc"],
        questions=[
            ("What is model drift and how do you detect it?", "Production data or user behaviour shifts away from what the model was built for, so quality drops. Detect it by monitoring input distributions, output distributions, quality metrics on sampled traffic and user feedback over time.", "Medium"),
            ("How do you reduce LLM latency?", "Stream tokens, use smaller or faster models where quality allows, shorten prompts and retrieved context, cache results and prefixes, run independent calls in parallel and place services close to the model endpoint.", "Medium"),
            ("How would you roll out a new prompt or model safely?", "Pass the offline eval suite, then ship behind a feature flag to a small percentage of traffic, compare quality, latency and cost with the current version, and ramp up or roll back based on the data.", "Medium"),
            ("What should you log for each LLM call?", "A trace id, prompt version, model, inputs and outputs (redacted where needed), token counts, latency, cost, tool calls and errors, so any request can be replayed and analysed.", "Easy"),
            ("How do you handle provider rate limits and outages?", "Retries with exponential backoff and jitter, request queues, concurrency limits, fallbacks to another model or provider, graceful degraded responses and alerts.", "Hard"),
        ],
    ),
    dict(
        slug="system-design", title="System design for AI products", stage="ship", hours=16,
        summary="Designing complete AI systems the way interviewers and real teams expect.",
        why="Senior AI engineering interviews almost always include a design round. On the job, design decisions decide cost, reliability and user trust.",
        sections=[
            ("A framework for any design question", [
                ("ol", [
                    "**Clarify**: users, use cases, scale, latency and quality bar.",
                    "**Define success**: the metrics you would measure offline and online.",
                    "**Sketch the flow**: client, API, orchestration, models, data stores.",
                    "**Go deep** on the hardest part: retrieval, agents, or serving.",
                    "**Cover operations**: evals, monitoring, cost, safety and failure modes.",
                    "**Discuss trade-offs** and what you would build first.",
                ]),
            ]),
            ("Building blocks", [
                ("ul", [
                    "API gateway with auth and rate limits",
                    "Orchestration service for prompts, tools and retries",
                    "Model layer: hosted APIs, self-hosted models, a router between them",
                    "Retrieval: document store, vector index, re-ranker",
                    "Queues for long-running or batch jobs",
                    "Caches for responses, embeddings and prompt prefixes",
                    "Observability: traces, eval dashboards, feedback store",
                ]),
            ]),
            ("Example: a support assistant", [
                "Requests arrive from chat. A router classifies intent. Simple FAQs come from a cache. Account questions trigger tool calls to internal APIs with the user's own permissions. Policy questions use RAG over the help centre with citations. Risky actions, like refunds above a limit, need human approval. Every turn is traced, sampled for review and scored by an evaluator.",
                ("tip", "Say out loud what you'd build in week one versus month three. Interviewers value a sensible path more than a perfect diagram."),
            ]),
            ("Trade-offs to discuss", [
                ("ul", [
                    "Quality vs latency vs cost when choosing models",
                    "Real-time vs batch processing",
                    "Hosted APIs vs self-hosted models",
                    "Agent autonomy vs predictability",
                    "Freshness of the index vs ingestion cost",
                ]),
            ]),
        ],
        pitfalls=[
            "Jumping to a diagram before clarifying requirements.",
            "Ignoring evaluation and monitoring in the design.",
            "Forgetting permissions and data privacy.",
        ],
        checks=[
            "Design a RAG system for 10 million documents in 45 minutes.",
            "Estimate tokens, cost and latency for a design.",
            "Explain how you'd monitor quality after launch.",
        ],
        videos=["karpathy-software"],
        questions=[
            ("Design a document Q&A system for a large company.", "Clarify scale, freshness and access rules. Ingest from sources with connectors, chunk and embed, store vectors with permission metadata, use hybrid search plus re-ranking, generate with citations and an 'I don't know' path, cache frequent answers, trace everything, and evaluate retrieval and faithfulness offline and online.", "Hard"),
            ("How would you design an AI coding assistant's backend?", "Context gathering from the repo (search, embeddings, open files), a model router by task, tool calls for running tests and reading files in a sandbox, streaming responses, strict permissions, latency budgets per feature, telemetry on acceptance rates, and evals built from real tasks.", "Hard"),
            ("How do you estimate the cost of an LLM feature?", "Multiply expected requests by average input and output tokens per request and by per-token prices, add retries, tool calls and embedding costs, then apply caching and routing savings. Check against a usage forecast and set budget alerts.", "Medium"),
            ("How would you make an AI system degrade gracefully?", "Timeouts and fallbacks to smaller models or cached answers, a non-AI path for core tasks, clear user messaging, circuit breakers on failing dependencies, and queues so spikes delay rather than drop work.", "Medium"),
            ("What metrics would you track for a chatbot?", "Task resolution rate, escalation rate, user feedback, conversation length, latency (time to first token), cost per conversation, safety flags and eval scores on sampled traffic.", "Easy"),
        ],
    ),
]
