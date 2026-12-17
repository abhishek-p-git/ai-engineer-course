"""Applied AI engineer syllabus: eight stages, in order.

This track builds products on top of existing models. It has no model
training, classic ML or deep-learning maths. Weeks assume about 10 hours a week.
"""

STAGES = [
    dict(
        key="builder", name="Software foundations", weeks=3,
        goal="Write the kind of Python and web code every AI feature sits on.",
        topics=["python-apps", "web-apis"],
        modules=[
            "Python functions, classes, type hints and dataclasses",
            "Virtual environments, packages and a clean project layout",
            "Reading and writing JSON; validating data with Pydantic",
            "HTTP basics: methods, status codes, headers, auth",
            "Calling APIs with timeouts, retries and backoff",
            "Building a small API with FastAPI",
            "async and await for many slow network calls",
        ],
        project="Build a FastAPI service that wraps a public weather API, with validation, retries and tests.",
    ),
    dict(
        key="models", name="How LLMs behave", weeks=2,
        goal="Know what a model can and can't do before you build on it.",
        topics=["llm-basics"],
        modules=[
            "Tokens, context windows and why length costs money",
            "Temperature, sampling and why answers vary",
            "Chat messages: system, user and assistant roles",
            "Calling a model API and streaming the reply",
            "Hallucinations, knowledge cut-offs and other failure modes",
            "Choosing a model: quality, speed, cost and privacy",
        ],
        project="Write a command-line chat app that streams replies and prints the token count and cost of each turn.",
    ),
    dict(
        key="prompting", name="Prompting and structured output", weeks=2,
        goal="Get reliable, machine-readable answers instead of lucky ones.",
        topics=["prompting", "structured-output"],
        modules=[
            "Writing a prompt like a clear brief",
            "Examples, delimiters and giving the model room to think",
            "System prompts and keeping instructions stable",
            "JSON output with a schema and validation",
            "Extraction and classification with structured output",
            "Versioning prompts and testing changes",
        ],
        project="Build an invoice or resume parser that returns validated JSON, with a test set of 20 real documents.",
    ),
    dict(
        key="retrieval", name="Search and RAG", weeks=4,
        goal="Answer questions from your own documents, with sources.",
        topics=["embeddings-search", "rag"],
        modules=[
            "What embeddings are and how similarity search works",
            "Storing vectors: pgvector, a vector database or an in-memory index",
            "Chunking documents and keeping useful metadata",
            "Hybrid search: keywords plus vectors",
            "Reranking and choosing how many passages to send",
            "Grounded answers with citations",
            "Permissions: only retrieve what the user may see",
        ],
        project="Build a 'chat with our docs' app over a real documentation site, with citations and a 'not found' answer.",
    ),
    dict(
        key="agents", name="Tools and agents", weeks=3,
        goal="Let models take actions through your code, safely and visibly.",
        topics=["tool-calling", "agents"],
        modules=[
            "Tool calling: describing functions the model can use",
            "Running tools, returning results and handling errors",
            "Model Context Protocol (MCP) servers and clients",
            "Workflows first: chains, routing and parallel steps",
            "The agent loop and when to stop it",
            "Human approval for risky actions",
        ],
        project="Build an assistant that can search, read a calendar and draft emails, asking before it sends anything.",
    ),
    dict(
        key="quality", name="Evals and guardrails", weeks=3,
        goal="Prove your feature works, and keep it safe when it doesn't.",
        topics=["evals", "guardrails"],
        modules=[
            "Collecting real examples and failure cases",
            "Code-based checks, reference answers and LLM-as-judge",
            "Running evals on every prompt or model change",
            "Prompt injection and how to limit the damage",
            "Input and output checks: PII, policy, format",
            "Red-teaming your own app",
        ],
        project="Add an eval suite and guardrails to your RAG app, and show a before-and-after score in the README.",
    ),
    dict(
        key="ship", name="Shipping to production", weeks=3,
        goal="Run AI features that are fast, affordable and observable.",
        topics=["production"],
        modules=[
            "Streaming responses to a web UI",
            "Caching, batching and choosing smaller models",
            "Rate limits, timeouts, retries and fallbacks",
            "Tracing every call: inputs, outputs, tokens, latency",
            "Cost tracking and budgets per user or feature",
            "Containers and deploying to a cloud service",
            "Secrets, keys and data privacy",
        ],
        project="Deploy your best project with tracing, a cost dashboard and a fallback model.",
    ),
    dict(
        key="design", name="Product and system design", weeks=2,
        goal="Design AI features people trust, and explain them in interviews.",
        topics=["ai-product", "system-design"],
        modules=[
            "Choosing problems where AI actually helps",
            "Designing for wrong answers: citations, undo, feedback",
            "Latency you can feel: streaming and progress",
            "A framework for AI system design questions",
            "Build versus buy: APIs, open models and platforms",
        ],
        project="Write a one-page design doc for an AI feature at a company you'd like to join, and present it in five minutes.",
    ),
]
