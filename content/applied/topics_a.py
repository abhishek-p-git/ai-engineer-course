"""Applied AI track: topic notes, part one.

Same block format as the AI/ML track: a section is (heading, blocks), and a
block is a paragraph string, ("ul"/"ol", [items]), ("code", lang, text) or
("tip", text). Videos are left empty until they are chosen.
"""

TOPICS_A = [
    dict(
        slug="python-apps", title="Python for AI apps", stage="builder", hours=14,
        summary="The Python you need to build services around models, without the data-science detour.",
        why="Almost every AI feature is ordinary software: input validation, API calls, error handling and tests. Models are one call inside it.",
        sections=[
            ("The core you actually need", [
                ("ul", [
                    "Functions, classes and modules, and when a plain function is enough.",
                    "Type hints everywhere. They make code readable and let tools catch mistakes.",
                    "`dataclasses` for simple records, Pydantic models for data that comes from outside.",
                    "Exceptions: raise specific errors, catch them where you can do something useful.",
                    "f-strings, list and dict comprehensions, and `pathlib` for files.",
                ]),
            ]),
            ("Project hygiene", [
                "Keep each project in its own virtual environment and pin its dependencies. Use a tool such as `uv` or `pip` with a lock file so a teammate gets the same versions.",
                ("code", "text", "my-app/\n  pyproject.toml\n  src/my_app/\n    __init__.py\n    main.py\n    llm.py\n  tests/\n    test_llm.py\n  .env.example"),
                ("tip", "Never commit API keys. Read them from environment variables and commit only a `.env.example` with empty values."),
            ]),
            ("Validating data with Pydantic", [
                "Data from users, files and models is untrusted. Pydantic turns it into typed objects or tells you exactly what is wrong.",
                ("code", "python", "from pydantic import BaseModel, Field\n\nclass Ticket(BaseModel):\n    title: str\n    priority: int = Field(ge=1, le=4)\n    tags: list[str] = []\n\nticket = Ticket.model_validate_json(raw_json)  # raises ValidationError if bad"),
            ]),
            ("async, briefly", [
                "Model calls are slow network calls. `async` lets one process wait on many of them at once instead of one after another.",
                ("code", "python", "import asyncio\n\nasync def summarise_all(docs):\n    tasks = [summarise(d) for d in docs]\n    return await asyncio.gather(*tasks)"),
                "Use async when you make many concurrent calls or run an async web framework. For a simple script, plain synchronous code is fine.",
            ]),
            ("Testing code that calls models", [
                ("ul", [
                    "Keep the model call behind one small function so tests can replace it with a fake.",
                    "Unit-test everything around the call: parsing, validation, retries, formatting.",
                    "Keep a separate, slower eval suite for answer quality (see the Evals notes).",
                ]),
            ]),
        ],
        pitfalls=[
            "Installing everything globally, then fighting version conflicts.",
            "Passing raw dicts around instead of validated models.",
            "Hard-coding API keys in source files or notebooks.",
            "Calling a model in a loop one item at a time when calls could run concurrently.",
        ],
        checks=[
            "Set up a new project with a virtual environment and a lock file.",
            "Validate a nested JSON payload with Pydantic and show a helpful error.",
            "Run ten slow API calls concurrently with asyncio.",
        ],
        videos=[],
        questions=[
            ("Why validate model output with something like Pydantic?", "A model can return text that looks right but has missing fields, wrong types or extra keys. Validation turns that into a clear error you can retry or handle, instead of a crash three functions later.", "Easy"),
            ("When would you use async in an AI service?", "When one request fans out to several slow I/O calls, such as retrieval plus a model call plus a tool call, or when the web framework is async. It improves throughput while waiting on the network; it does not speed up CPU-bound work.", "Medium"),
            ("How do you keep API keys safe in a Python project?", "Read them from environment variables or a secrets manager, never commit them, add `.env` to `.gitignore`, rotate any key that leaks, and give each environment its own key with the least access it needs.", "Easy"),
            ("How do you unit-test a function that calls an LLM?", "Wrap the call in a small client function, inject or patch it in tests with a fake that returns fixed text, and assert on the surrounding logic. Test real model quality separately with evals.", "Medium"),
            ("What is the difference between a dataclass and a Pydantic model?", "A dataclass is a lightweight container with no runtime validation. A Pydantic model validates and converts input at runtime and can parse and produce JSON, which suits data from outside your code.", "Easy"),
        ],
    ),
    dict(
        slug="web-apis", title="Web APIs and backends", stage="builder", hours=14,
        summary="How to call APIs reliably and build the small backend that holds your AI feature.",
        why="Model providers, vector databases and your own product all talk over HTTP. Most production incidents in AI apps are timeouts, rate limits and bad retries, not bad prompts.",
        sections=[
            ("HTTP in five minutes", [
                ("ul", [
                    "**Methods**: GET reads, POST creates or triggers, PUT and PATCH update, DELETE removes.",
                    "**Status codes**: 2xx worked, 4xx you sent something wrong, 5xx the server failed, 429 slow down.",
                    "**Headers** carry auth (`Authorization: Bearer ...`), content type and rate-limit hints.",
                    "**Bodies** are usually JSON.",
                ]),
            ]),
            ("Calling APIs reliably", [
                ("code", "python", "import httpx\n\nclient = httpx.Client(timeout=30)\n\ndef call_with_retry(payload, attempts=4):\n    for i in range(attempts):\n        r = client.post(URL, json=payload, headers=HEADERS)\n        if r.status_code in (429, 500, 502, 503, 504):\n            time.sleep(min(2 ** i, 20))  # back off, then try again\n            continue\n        r.raise_for_status()\n        return r.json()\n    raise RuntimeError(\"gave up after retries\")"),
                ("ul", [
                    "Always set a timeout.",
                    "Retry only errors that can succeed later (429 and 5xx), with exponential backoff.",
                    "Don't retry 400s: the request itself is wrong.",
                    "Make retried operations idempotent so a repeat can't double-charge or double-send.",
                ]),
            ]),
            ("A small backend with FastAPI", [
                ("code", "python", "from fastapi import FastAPI\nfrom pydantic import BaseModel\n\napp = FastAPI()\n\nclass Question(BaseModel):\n    text: str\n\n@app.post(\"/ask\")\nasync def ask(q: Question):\n    answer = await answer_question(q.text)\n    return {\"answer\": answer}"),
                "FastAPI validates the request body from the type hints and generates interactive docs at `/docs`, which makes it a common choice for AI services.",
            ]),
            ("Streaming", [
                "Users wait less when they see words appear. Model APIs can stream tokens; your backend passes them on, usually with Server-Sent Events, and the browser renders them as they arrive.",
            ]),
        ],
        pitfalls=[
            "No timeout, so one stuck call holds a worker forever.",
            "Retrying instantly in a tight loop and making a rate limit worse.",
            "Returning raw provider errors, including request details, to users.",
            "Letting the browser call the model provider directly with your secret key.",
        ],
        checks=[
            "Explain what 401, 403, 404, 429 and 503 mean.",
            "Write a client with timeouts and exponential backoff.",
            "Build and document a FastAPI endpoint with a validated body.",
        ],
        videos=["fastapi-cac"],
        questions=[
            ("Which errors should you retry when calling a model API?", "Rate limits (429) and transient server errors (500, 502, 503, 504), and network timeouts, with exponential backoff and jitter. Not 400-level errors like a bad request or failed auth, which will fail again.", "Easy"),
            ("What does idempotent mean, and why does it matter with retries?", "An idempotent operation has the same effect whether it runs once or many times. If a retry might repeat an action like sending an email or charging a card, use an idempotency key so the repeat is ignored.", "Medium"),
            ("Why shouldn't the frontend call the LLM provider directly?", "It would expose your secret key to every user, remove your control over prompts, limits and logging, and let anyone run up your bill. The backend should hold the key and enforce rules.", "Easy"),
            ("How would you stream an LLM response to a browser?", "Request a streamed response from the provider, forward chunks from the backend using Server-Sent Events or a streaming HTTP response, and append them in the UI as they arrive. Handle disconnects and send a final event with metadata.", "Medium"),
            ("Your service gets 429 errors at peak traffic. What do you do?", "Back off and retry with jitter, queue or limit concurrent calls, cache repeated requests, move some traffic to a smaller or secondary model, ask for higher limits, and show users a clear wait message instead of an error.", "Hard"),
        ],
    ),
    dict(
        slug="llm-basics", title="How LLMs behave", stage="models", hours=12,
        summary="A builder's view of language models: tokens, context, randomness, cost and the ways they fail.",
        why="You don't need to train a model to build with one, but you do need to predict how it behaves. That is what keeps features reliable and affordable.",
        sections=[
            ("Tokens and context", [
                "Models read and write tokens, which are word pieces. A rough rule for English is about four characters per token. Everything you send (instructions, history, documents) and everything the model writes counts toward the **context window** and the bill.",
                ("tip", "Long prompts are slower and cost more on every call. Send what the task needs, not everything you have."),
            ]),
            ("Messages and roles", [
                ("ul", [
                    "**System**: standing instructions such as role, rules and format.",
                    "**User**: what the person asked.",
                    "**Assistant**: earlier model replies, so the model sees the conversation.",
                ]),
                "The model has no memory between calls. A chat 'remembers' only because you resend the history each time.",
            ]),
            ("Randomness", [
                "Models pick each next token from a probability distribution. **Temperature** controls how adventurous that choice is: near 0 for extraction and classification, higher for brainstorming. Even at 0, outputs can differ slightly, so design for variation.",
            ]),
            ("How they fail", [
                ("ul", [
                    "**Hallucination**: confident, fluent and wrong, especially on facts, numbers and citations.",
                    "**Stale knowledge**: they know nothing after their training cut-off unless you provide it.",
                    "**Instruction drift**: long or conflicting prompts get partly ignored.",
                    "**Prompt injection**: text inside documents or web pages can try to give the model new orders.",
                ]),
            ]),
            ("Choosing a model", [
                "Compare candidates on your own examples, not on leaderboards alone. Weigh quality, latency, price per million tokens, context length, tool-calling support, data-handling terms and whether you need to run it yourself. Start with a strong model to prove the feature, then try cheaper ones against your evals.",
            ]),
        ],
        pitfalls=[
            "Treating the model as a database of facts.",
            "Resending a huge chat history on every turn without trimming or summarising.",
            "Picking a model from a leaderboard without testing it on your task.",
            "Ignoring the provider's data retention and privacy terms.",
        ],
        checks=[
            "Estimate the token count and cost of a request before sending it.",
            "Explain why the same prompt can give different answers.",
            "Compare two models on ten of your own examples and justify a choice.",
        ],
        videos=[],
        questions=[
            ("What is a context window?", "The maximum number of tokens a model can consider in one request, counting the input (instructions, history, documents) and the output. Anything beyond it must be trimmed, summarised or retrieved selectively.", "Easy"),
            ("Why does an LLM sometimes give different answers to the same prompt?", "It samples each token from a probability distribution. Temperature and other sampling settings control the spread; even at low temperature, small differences can appear. Features should tolerate variation or constrain output.", "Easy"),
            ("What is a hallucination and how do you reduce it?", "A fluent but unsupported or false answer. Reduce it by grounding the model in retrieved sources, asking it to cite them and to say when it doesn't know, constraining output formats, and checking claims with code or evals.", "Medium"),
            ("How do you decide between a large and a small model?", "Build an eval set from real tasks, measure quality, latency and cost per request for each, and pick the cheapest model that meets the quality bar. Route only hard requests to the larger model if needed.", "Medium"),
            ("How does a chatbot remember earlier messages?", "It doesn't, between calls. The application resends the conversation history with each request, often trimmed or summarised to fit the context window, or stores facts and retrieves them when relevant.", "Easy"),
        ],
    ),
    dict(
        slug="prompting", title="Prompting", stage="prompting", hours=10,
        summary="Write prompts like clear briefs, then treat them as code you test and version.",
        why="The prompt is the cheapest lever you have. A clearer brief often fixes what a bigger model or more code would not.",
        sections=[
            ("Write like a clear brief", [
                "Imagine a smart new colleague with no context. Tell them the goal, who it's for, what good looks like, the constraints and the format you need back.",
            ]),
            ("A reliable template", [
                ("code", "text", "You are helping {audience} with {task}.\n\nGoal: {what a good result achieves}\nRules:\n- {constraint 1}\n- {constraint 2}\n\n<document>\n{input}\n</document>\n\nReturn: {exact format}"),
                "Delimiters like XML-style tags keep instructions apart from the text the model works on, which helps both quality and safety.",
            ]),
            ("Show, don't only tell", [
                "Two or three examples of input and ideal output (few-shot) teach tone and format faster than paragraphs of rules. Make the examples varied so the model doesn't copy one pattern.",
            ]),
            ("Give it room to think", [
                "For multi-step problems, ask the model to work through the steps before answering, or split the job into several smaller calls. Many current models have a built-in reasoning mode; use it for hard tasks and skip it for simple ones, where it only adds cost.",
            ]),
            ("Treat prompts as code", [
                ("ul", [
                    "Keep prompts in files under version control, not scattered strings.",
                    "Change one thing at a time and rerun your evals.",
                    "Log the prompt version with every response so you can trace regressions.",
                ]),
            ]),
        ],
        pitfalls=[
            "Vague goals like 'make it better'.",
            "Piling on rules until they contradict each other.",
            "Tuning a prompt on two examples and shipping it.",
            "Putting user text and instructions together with no delimiters.",
        ],
        checks=[
            "Rewrite a weak prompt into a clear brief and show the difference on five inputs.",
            "Use few-shot examples to fix a formatting problem.",
            "Explain how you would test a prompt change before release.",
        ],
        videos=["langchain-campusx"],
        questions=[
            ("What makes a good prompt?", "A clear goal, relevant context, explicit constraints, examples where helpful, delimiters around inputs and an exact output format. It reads like a brief you'd give a capable new colleague.", "Easy"),
            ("When would you use few-shot examples?", "When the task has a specific format, tone or judgement that's easier to show than describe, such as labelling tickets or writing in a house style. Use a few varied examples and check that the model generalises.", "Easy"),
            ("How do you roll out a prompt change safely?", "Version the prompt, run it against an eval set of real cases, compare with the current version, review regressions, then release gradually and monitor live metrics with the version logged.", "Medium"),
            ("Why put delimiters around user input in a prompt?", "They separate instructions from data, which makes the task clearer and reduces the chance that text inside the input is followed as an instruction. It's one layer of defence against prompt injection, not a full fix.", "Medium"),
            ("A prompt works in testing but fails for some users. How do you debug it?", "Collect the failing inputs, reproduce them, look for patterns such as length, language or format, add them to the eval set, adjust the prompt or split the task, and confirm the fix doesn't break the passing cases.", "Hard"),
        ],
    ),
    dict(
        slug="structured-output", title="Structured output", stage="prompting", hours=8,
        summary="Get JSON your code can trust, for extraction, classification and form-filling.",
        why="Most AI features feed other code. A reply your program can parse every time is worth more than a beautiful paragraph.",
        sections=[
            ("Ask for a schema, not a vibe", [
                "Define the exact fields and types you need. Many model APIs can constrain output to a JSON schema (often called structured outputs or JSON mode); use that when it's available, and still validate.",
                ("code", "python", "from pydantic import BaseModel\nfrom typing import Literal\n\nclass Triage(BaseModel):\n    category: Literal[\"billing\", \"bug\", \"account\", \"other\"]\n    urgency: Literal[\"low\", \"medium\", \"high\"]\n    summary: str\n\nresult = Triage.model_validate_json(llm_json_reply)"),
            ]),
            ("Design schemas the model can fill", [
                ("ul", [
                    "Use enums for categories instead of free text.",
                    "Allow `null` or an 'unknown' option so the model isn't forced to invent a value.",
                    "Keep nesting shallow and field names self-explanatory.",
                    "Put a short reasoning field before the decision if you want the model to think first.",
                ]),
            ]),
            ("When parsing fails", [
                ("ol", [
                    "Validate the reply.",
                    "If it fails, send the error back once and ask for a corrected version.",
                    "If it still fails, fall back: a default, a human queue or a clear error.",
                ]),
            ]),
            ("Common uses", [
                ("ul", [
                    "Extracting fields from invoices, resumes or emails.",
                    "Classifying and routing support tickets.",
                    "Turning a request into parameters for a search or an API call.",
                ]),
            ]),
        ],
        pitfalls=[
            "Parsing model output with regular expressions.",
            "Forcing a value when the source doesn't contain it, which invites invention.",
            "Trusting schema-constrained output without checking the values make sense.",
        ],
        checks=[
            "Extract structured data from 20 real documents and measure field accuracy.",
            "Handle a validation failure with one repair attempt and a fallback.",
            "Explain why an 'unknown' option reduces hallucinated values.",
        ],
        videos=["langchain-campusx"],
        questions=[
            ("How do you get reliable JSON from an LLM?", "Use the provider's structured output or JSON schema feature where available, give a clear schema with enums and nullable fields, validate every reply, retry once with the error, and have a fallback.", "Easy"),
            ("Why include an 'unknown' or null option in an extraction schema?", "Without it the model may fill every field even when the document doesn't say, inventing values. A permitted 'unknown' lets it be honest, and you can route those cases for review.", "Medium"),
            ("Schema-constrained output passed validation but the data is wrong. Why?", "Constraining format doesn't guarantee correct content. The model can still misread the source or guess. Check values against the source, add business-rule validation and measure field-level accuracy with evals.", "Medium"),
            ("How would you measure an extraction system's quality?", "Build a labelled set of real documents, compute per-field precision and recall or exact match, look at errors by field and document type, and track the rate of 'unknown' and failed parses.", "Medium"),
            ("Design a ticket triage feature that routes emails to teams.", "Define a schema with category, urgency and a short summary; classify with a small model at low temperature; validate; send low-confidence or 'other' cases to a human queue; log decisions; and evaluate monthly against agent corrections.", "Hard"),
        ],
    ),
    dict(
        slug="embeddings-search", title="Embeddings and search", stage="retrieval", hours=10,
        summary="Search by meaning, not just keywords, using embedding APIs and a vector store.",
        why="Semantic search is the retrieval half of RAG and powers recommendations, deduplication and 'find similar' features, all without training anything.",
        sections=[
            ("What an embedding is", [
                "An embedding API turns text into a list of numbers (a vector). Texts with similar meaning get vectors that point in similar directions, so 'reset my password' lands near 'I can't log in'.",
                ("code", "python", "vecs = embed([\"reset my password\", \"I can't log in\", \"pizza recipe\"])\nprint(cosine(vecs[0], vecs[1]))   # high\nprint(cosine(vecs[0], vecs[2]))   # low"),
            ]),
            ("Where to store vectors", [
                ("ul", [
                    "**In memory** (for example with FAISS) for prototypes and small sets.",
                    "**pgvector** if you already run Postgres: one database for data and vectors.",
                    "**A managed vector database** when you need scale, filtering and operations handled for you.",
                ]),
                ("tip", "Store metadata such as source, date and access rights next to every vector. You'll need it for filters and citations."),
                "The **Vector databases and metadata filtering** note compares stores and explains indexes and filters in depth. **Generative AI and choosing models** covers which embedding model to pick.",
            ]),
            ("Hybrid search and reranking", [
                "Keyword search (BM25) is better for exact terms like error codes, product names and IDs. Combine keyword and vector results, then use a reranker model or API to reorder the top 20 to 50 before you pick the best few.",
            ]),
            ("Measuring search", [
                "Write 30 to 50 real questions with the document that should answer each. Measure **recall@k** (was the right document in the top k?) before and after every change.",
            ]),
        ],
        pitfalls=[
            "Mixing vectors from two embedding models in one index.",
            "Skipping access filters, so users find documents they shouldn't see.",
            "Judging search quality by trying three queries by hand.",
        ],
        checks=[
            "Build semantic search over 1,000 documents with metadata filters.",
            "Show a query where hybrid search beats vector search.",
            "Measure recall@5 on a small labelled question set.",
        ],
        videos=["rag-campusx"],
        questions=[
            ("What is an embedding, in practical terms?", "A vector produced by an embedding model so that texts with similar meaning are close together. You store vectors for your documents and find the nearest ones to a query's vector.", "Easy"),
            ("pgvector or a dedicated vector database?", "pgvector is simplest when you already use Postgres and have moderate scale, since data, metadata and vectors live together with transactions. A dedicated service helps with very large indexes, high query rates or when you want it fully managed.", "Medium"),
            ("When does keyword search beat vector search?", "For exact strings like error codes, part numbers, names and rare terms. Hybrid search combines both and usually beats either alone.", "Easy"),
            ("You change embedding models. What happens to your index?", "Every document must be re-embedded and the index rebuilt, because vectors from different models aren't comparable. Plan it as a migration and compare recall before switching.", "Medium"),
            ("How would you evaluate a search feature?", "Build a set of real queries with known relevant documents, measure recall@k and MRR, review failures by type, and track click-through or 'no result' rates once live.", "Medium"),
        ],
    ),
    dict(
        slug="rag", title="Retrieval-augmented generation", stage="retrieval", hours=18,
        summary="Answer from your own documents with citations, and say 'I don't know' when they don't cover it.",
        why="RAG is the most common pattern in applied AI. It adds private and up-to-date knowledge to a model without any training.",
        sections=[
            ("The full architecture", [
                "A production RAG system is two pipelines that share an index. The ingestion pipeline runs in the background whenever documents change; the query pipeline runs for every question.",
                ("code", "text", "INGESTION (offline, on every document change)\n  sources (S3, SharePoint, Confluence, DB)\n    -> load and parse (layout, OCR, tables, images)\n    -> clean (remove boilerplate, deduplicate)\n    -> chunk (structure-aware) + add context headers\n    -> enrich metadata (title, section, page, date, owner, access groups)\n    -> embed -> upsert into vector index (+ keyword index)\n\nQUERY (online, per question)\n  question + chat history + user identity\n    -> rewrite into a stand-alone query (optional: multi-query, HyDE)\n    -> build filters (tenant, permissions, self-query fields)\n    -> hybrid retrieve top 20-50 (vector + BM25)\n    -> rerank -> keep top 3-8\n    -> prompt: rules + sources with ids + question\n    -> LLM answer with citations, or \"I don't know\"\n    -> guardrails (grounding, PII) -> response + logged trace"),
            ]),
            ("Ingestion in detail", [
                ("ul", [
                    "**Connectors**: pull from each source on a schedule or on change events, and keep a document id, version and last-modified time.",
                    "**Parsing**: use layout-aware parsing for PDFs; see the **RAG over PDFs with images and tables** note.",
                    "**Chunking**: see the **Chunking strategies** note.",
                    "**Incremental updates**: re-embed only changed documents and delete chunks of removed ones, so the index never serves deleted content.",
                    "**Versioning**: record the embedding model and chunking settings with each index version so you can rebuild and roll back.",
                ]),
            ]),
            ("The query pipeline in detail", [
                ("ul", [
                    "**Query rewriting**: turn 'and what about Pune?' into 'What is the travel allowance for Pune?' using the chat history.",
                    "**Multi-query**: generate two or three phrasings and merge their results, which helps vague questions.",
                    "**HyDE**: ask the model to write a hypothetical answer, embed that, and search with it. Answers look more like documents than questions do, which can improve recall.",
                    "**Decomposition**: split a comparison question into sub-questions, retrieve for each, then combine.",
                    "**Hybrid retrieval**: merge vector and keyword results, often with reciprocal rank fusion.",
                    "**Reranking**: a cross-encoder reranker (such as Cohere Rerank, a BGE reranker or a Bedrock rerank model) reads the question and each passage together and reorders them far more accurately than vector similarity alone.",
                    "**Context assembly**: order passages by relevance, remove duplicates, stay within a token budget and give each an id for citations.",
                ]),
            ]),
            ("A minimal version", [
                ("code", "python", "def answer(question, user):\n    hits = search(question, k=5, allowed_for=user)\n    sources = \"\\n\\n\".join(f\"[{h.id}] {h.text}\" for h in hits)\n    prompt = (\n        \"Answer using only the sources. Cite them like [id]. \"\n        \"If they don't contain the answer, say so.\\n\\n\"\n        f\"<sources>\\n{sources}\\n</sources>\\n\\nQuestion: {question}\"\n    )\n    return llm(prompt)"),
            ]),
            ("Making retrieval good", [
                ("ul", [
                    "Add the document title and section heading to each chunk.",
                    "Rewrite follow-up questions into stand-alone queries using the chat history.",
                    "Use hybrid search plus a reranker.",
                    "Filter by permissions before the model sees anything.",
                ]),
                ("tip", "Most RAG failures are retrieval failures. Check whether the right passage was retrieved before you change the prompt."),
            ]),
            ("Evaluating RAG", [
                "Score the halves separately. Retrieval: was the right passage in the top k? Generation: is the answer faithful to the sources, does it answer the question, and are the citations correct? The **RAG evals** note covers the metrics and tools.",
            ]),
            ("When the basics aren't enough", [
                ("ul", [
                    "Very long documents: summarise sections or use a model with a larger context for the final step.",
                    "Questions that need several lookups: let an agent search more than once.",
                    "Tables and structured data: query a database with generated SQL instead of embedding rows.",
                    "**Agentic RAG**: give an agent search as a tool so it can decide what to look up, check results and search again.",
                    "**Graph RAG**: extract entities and relationships into a knowledge graph for questions about how things connect across many documents.",
                ]),
            ]),
        ],
        pitfalls=[
            "Huge chunks that bury the answer, or tiny ones that lose context.",
            "No 'I don't know' path, so the model guesses.",
            "Evaluating only the final answer, which hides retrieval problems.",
            "Forgetting to re-index when documents change.",
        ],
        checks=[
            "Build a RAG app over a real document set with citations.",
            "Measure retrieval recall and answer faithfulness on 30 questions.",
            "Explain three fixes for a RAG app that gives wrong answers.",
        ],
        videos=["rag-campusx"],
        questions=[
            ("Explain RAG and why teams use it.", "Retrieval-augmented generation finds relevant passages from your own data and gives them to the model to answer from. It adds private and current knowledge without training, reduces hallucination and lets answers cite sources.", "Easy"),
            ("How do you choose a chunk size?", "Start with chunks around a few hundred tokens split on natural boundaries with slight overlap, then tune by measuring recall on real questions. Too large dilutes relevance; too small loses context.", "Medium"),
            ("Users say the RAG bot gives wrong answers. How do you debug it?", "Take failing questions and check retrieval first: was the right passage in the top k? If not, fix chunking, query rewriting, hybrid search or reranking. If it was, fix the prompt, citations or model. Add the cases to the eval set.", "Medium"),
            ("How do you stop a RAG system from leaking documents a user can't see?", "Store access rights as metadata and filter at retrieval time based on the signed-in user, before anything reaches the model. Never rely on the prompt to hide content.", "Medium"),
            ("When is RAG the wrong tool?", "When the answer needs aggregation over structured data (use SQL or an API), when knowledge is small enough to fit in the prompt, or when the problem is about style or format rather than missing facts.", "Hard"),
            ("Walk through the full architecture of a production RAG system.", "An ingestion pipeline loads, parses, cleans, chunks, adds metadata, embeds and upserts documents incrementally. A query pipeline rewrites the question, applies permission and metadata filters, runs hybrid retrieval, reranks, assembles a token-budgeted context with ids, generates a cited answer or a refusal, applies guardrails and logs a trace for evaluation.", "Hard"),
            ("What is HyDE?", "Hypothetical Document Embeddings: the model first writes a plausible answer to the question, and you embed that answer to search, because it looks more like the stored documents than the short question does. It can raise recall but adds a model call and can mislead on very specific questions.", "Medium"),
            ("Why use a reranker?", "Vector search compares a query vector and a passage vector independently, which is fast but rough. A cross-encoder reranker reads the query and each candidate passage together and scores relevance much more accurately, so you retrieve broadly and keep only the best few.", "Medium"),
            ("How would you evaluate a RAG system end to end?", "Build a set of real questions with expected sources and answers. Measure retrieval recall@k, answer faithfulness to sources, answer relevance and citation accuracy, using code checks and an LLM judge validated against human labels.", "Hard"),
        ],
    ),
]
