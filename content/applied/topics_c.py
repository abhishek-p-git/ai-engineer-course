"""Applied AI track: topic notes, part three.

Added after the first release to cover generative AI basics, chunking,
vector databases, multimodal RAG, RAG evals, LangChain, LangGraph, MCP, A2A,
Amazon Bedrock and token optimisation. APIs named here were checked against
official docs in December 2026; they change often, so link to the docs.
"""

TOPICS_C = [
    # ------------------------------------------------------------------ models
    dict(
        slug="genai-basics", title="Generative AI and choosing models", stage="models", hours=8,
        summary="What generative AI is, how LLMs produce text at a high level, and how to pick models for answering and for embeddings.",
        why="Every applied AI decision starts with a model choice. Knowing the families, their trade-offs and which model does which job keeps you from overpaying or under-delivering.",
        sections=[
            ("What generative AI means", [
                "Generative AI is software that produces new content (text, code, images, audio or video) from a prompt. As an applied engineer you use these models through APIs; you don't build or train them.",
                ("ul", [
                    "**Large language models (LLMs)** generate text and code, and many now accept images, audio and files as input.",
                    "**Image and video models** generate pictures from text. Most use a technique called diffusion: start from noise and refine it step by step towards an image that matches the prompt.",
                    "**Embedding models** don't generate content. They turn text or images into vectors for search, which is the backbone of RAG.",
                    "**Speech models** turn speech into text and text into speech.",
                ]),
            ]),
            ("How an LLM produces an answer", [
                "An LLM is a transformer: a model that reads the whole prompt as tokens and uses **attention** to decide which earlier tokens matter for the next one. It then predicts the next token, appends it, and repeats until it stops.",
                ("ol", [
                    "**Pre-training**: the provider trains it on a huge amount of text to predict the next token.",
                    "**Instruction tuning and feedback**: the provider teaches it to follow instructions and be helpful and safe.",
                    "**Your app**: you steer it with prompts, context, tools and output schemas. That is the applied engineer's job.",
                ]),
                ("tip", "Because the model predicts likely text rather than looking facts up, it can sound confident and still be wrong. Grounding with RAG and tools is how you fix that."),
            ]),
            ("Model families you will meet", [
                ("ul", [
                    "**Closed, API-only**: OpenAI GPT models, Anthropic Claude, Google Gemini, Amazon Nova. Strong quality, no servers to run, data goes to the provider under their terms.",
                    "**Open-weight**: Meta Llama, Mistral, Qwen, DeepSeek, Google Gemma. You can host them yourself or use them through a cloud service such as Amazon Bedrock.",
                    "**Sizes within a family**: most providers ship a large, a medium and a small model. Small ones are faster and much cheaper.",
                    "**Reasoning models**: spend extra tokens thinking before answering. Better on hard multi-step problems, slower and pricier on easy ones.",
                ]),
                "Model names and versions change every few months, so check each provider's current model list rather than memorising names.",
            ]),
            ("Models for answering a query", [
                ("ul", [
                    "Start with a mid-sized model from a major provider and measure it on your eval set.",
                    "Route easy, high-volume work (classification, extraction, short rewrites) to a small model.",
                    "Use a large or reasoning model only where your evals show it's needed.",
                    "Check context window size, latency, price per million input and output tokens, data residency and whether it supports tools, JSON output and images.",
                ]),
            ]),
            ("Models for embeddings", [
                ("ul", [
                    "**Hosted**: OpenAI `text-embedding-3-small` and `text-embedding-3-large`, Cohere Embed, Amazon Titan Text Embeddings, Google's Gemini embeddings.",
                    "**Open**: families such as BGE, E5, GTE and Nomic that you can run yourself.",
                    "Compare candidates on the public MTEB leaderboard, then on your own queries: leaderboard scores don't always transfer to your domain or language.",
                    "Check dimensions (storage cost), maximum input length, language support and price.",
                    "Queries and documents must use the same embedding model. Changing it means re-embedding everything.",
                ]),
            ]),
        ],
        pitfalls=[
            "Picking the biggest model by default and paying ten times more than needed.",
            "Choosing an embedding model from a leaderboard without testing it on your own data.",
            "Mixing vectors from two embedding models in one index.",
            "Hard-coding a model name everywhere so upgrades become a hunt.",
        ],
        checks=[
            "Explain in two minutes how an LLM generates text, without maths.",
            "Compare three models on cost, speed and quality for one task using your own eval set.",
            "Pick an embedding model for a Hindi and English document set and justify it.",
        ],
        videos=[],
        questions=[
            ("What is generative AI?", "Models that create new content such as text, code, images or audio from a prompt. LLMs generate text by predicting the next token; image models usually use diffusion. Applied engineers use them through APIs and steer them with prompts, context and tools.", "Easy"),
            ("Explain how an LLM generates a reply, at a high level.", "The prompt is split into tokens. A transformer uses attention to weigh earlier tokens and predicts the most suitable next token, appends it and repeats until a stop condition. Settings like temperature control how much randomness goes into each choice.", "Easy"),
            ("How is an LLM different from a diffusion model?", "An LLM generates text one token at a time from left to right. A diffusion model generates an image by starting from random noise and refining it over many steps towards something that matches the prompt.", "Medium"),
            ("How do you choose between a large model and a small one?", "Measure both on an eval set from your real task. Use the small model where it meets the quality bar, since it's faster and cheaper, and route only the hard cases to the large one.", "Medium"),
            ("How do you choose an embedding model?", "Shortlist from MTEB and provider options, then measure recall on your own queries and documents. Weigh language support, max input length, dimensions and storage cost, price, and whether you can host it where your data must stay.", "Medium"),
            ("Closed API model or open-weight model?", "Closed APIs give top quality with no infrastructure. Open-weight models give control over data, cost at high volume and customisation, but you run or rent the hosting. Many teams start with an API and move specific workloads later.", "Hard"),
        ],
    ),
    # ------------------------------------------------------------------ prompting
    dict(
        slug="langchain", title="LangChain", stage="prompting", hours=10,
        summary="Use LangChain's building blocks for prompts, models, output parsing, retrieval and simple agents without being locked into one provider.",
        why="LangChain is the most common framework in job descriptions for applied AI roles. Knowing what it gives you, and when plain code is simpler, comes up in nearly every interview.",
        sections=[
            ("What LangChain is for", [
                "LangChain is an open-source framework with standard interfaces for chat models, prompts, tools, retrievers and output parsers. You can switch providers by changing one line, and its pieces plug into each other.",
                ("ul", [
                    "`langchain-core`: the base interfaces and the pipe syntax for chaining.",
                    "Provider packages such as `langchain-openai`, `langchain-anthropic` and `langchain-aws`.",
                    "`langchain`: higher-level helpers such as `create_agent`.",
                    "LangGraph (its own note) for stateful, multi-step agents; LangSmith for tracing and evals.",
                ]),
            ]),
            ("A chain: prompt, model, parser", [
                ("code", "python", "from langchain.chat_models import init_chat_model\nfrom langchain_core.prompts import ChatPromptTemplate\nfrom langchain_core.output_parsers import StrOutputParser\n\nmodel = init_chat_model(\"provider:model-name\")  # e.g. an OpenAI, Anthropic or Bedrock model\nprompt = ChatPromptTemplate.from_messages([\n    (\"system\", \"You summarise support tickets in one sentence.\"),\n    (\"user\", \"{ticket}\"),\n])\nchain = prompt | model | StrOutputParser()\nprint(chain.invoke({\"ticket\": \"My card was charged twice for order A-1029.\"}))"),
                "The `|` operator joins runnables into a pipeline. Every runnable supports `invoke`, `batch` and `stream`.",
            ]),
            ("Structured output", [
                ("code", "python", "from pydantic import BaseModel\n\nclass Ticket(BaseModel):\n    category: str\n    urgent: bool\n\nclassifier = model.with_structured_output(Ticket)\nclassifier.invoke(\"The site is down for all customers!\")  # -> Ticket(category=..., urgent=True)"),
            ]),
            ("Retrieval building blocks", [
                ("ul", [
                    "**Document loaders** read PDFs, web pages, databases and more into `Document` objects with metadata.",
                    "**Text splitters** such as `RecursiveCharacterTextSplitter` (from `langchain_text_splitters`) chunk them.",
                    "**Vector stores** wrap pgvector, Pinecone, Qdrant, Chroma, OpenSearch and others; `.as_retriever()` turns one into a retriever.",
                    "Combine a retriever, a prompt and a model into a RAG chain, or give the retriever to an agent as a tool.",
                ]),
            ]),
            ("A simple agent", [
                ("code", "python", "from langchain.agents import create_agent\n\ndef get_order_status(order_id: str) -> str:\n    \"\"\"Look up the delivery status of one order.\"\"\"\n    return orders.status(order_id)\n\nagent = create_agent(model=\"provider:model-name\", tools=[get_order_status],\n                     system_prompt=\"You are a helpful support assistant.\")\nresult = agent.invoke({\"messages\": [{\"role\": \"user\", \"content\": \"Where is order A-1029?\"}]})\nprint(result[\"messages\"][-1].content)"),
                "The function's name, docstring and type hints become the tool description, so write them carefully. `create_agent` runs on LangGraph underneath.",
            ]),
            ("When not to use it", [
                "For one or two model calls, the provider's own SDK is simpler and easier to debug. Reach for LangChain when you want provider switching, its integrations, or LangGraph for complex flows. Pin versions: the APIs have changed a lot between major releases.",
            ]),
        ],
        pitfalls=[
            "Copying old tutorials that use removed APIs such as `LLMChain`; check the current docs.",
            "Adding the framework for a single API call.",
            "Not turning on tracing, then being unable to see what prompt was actually sent.",
        ],
        checks=[
            "Build a prompt | model | parser chain and stream its output.",
            "Return a Pydantic object with `with_structured_output`.",
            "Build a small RAG chain over 20 documents with a retriever.",
            "Explain when you would use plain SDK calls instead.",
        ],
        videos=["langchain-campusx"],
        questions=[
            ("What is LangChain and why use it?", "An open-source framework with standard interfaces for models, prompts, tools, retrievers and parsers. It lets you swap providers easily, reuse many integrations and compose steps into chains, with LangGraph for stateful agents and LangSmith for tracing.", "Easy"),
            ("What does the pipe operator do in LangChain?", "It composes runnables into a sequence, so the output of one becomes the input of the next, such as prompt | model | parser. The result is itself a runnable with invoke, batch and stream.", "Easy"),
            ("How do you get structured output from a model in LangChain?", "Define a Pydantic model or JSON schema and call with_structured_output on the chat model. It uses the provider's tool or JSON mode and returns a validated object.", "Medium"),
            ("What is the difference between LangChain and LangGraph?", "LangChain gives building blocks and quick helpers such as create_agent. LangGraph is a lower-level library for building stateful graphs with loops, branching, persistence and human-in-the-loop. LangChain's agents run on LangGraph.", "Medium"),
            ("When would you avoid LangChain?", "When the feature is one or two model calls, when you need full control and easy debugging, or when the team wants fewer dependencies. The provider SDK is then simpler.", "Medium"),
        ],
    ),
    # ------------------------------------------------------------------ retrieval
    dict(
        slug="chunking", title="Chunking strategies", stage="retrieval", hours=6,
        summary="Split documents into pieces that are easy to find and still make sense on their own.",
        why="Chunking decides what your retriever can find. Bad chunks are the most common silent cause of poor RAG answers.",
        sections=[
            ("What makes a good chunk", [
                ("ul", [
                    "Covers one idea, so its embedding is clear.",
                    "Makes sense on its own, or carries enough context to.",
                    "Small enough to be specific, big enough to contain the answer.",
                    "Keeps metadata: document title, section heading, page, date, owner and access rights.",
                ]),
            ]),
            ("The main strategies", [
                ("ul", [
                    "**Fixed size with overlap**: every N tokens, overlapping by 10 to 20 percent. Simple baseline; can cut sentences and tables in half.",
                    "**Recursive**: try to split on paragraphs, then lines, then sentences, then words until pieces fit. A strong default for plain text.",
                    "**Structure-aware**: split on the document's own structure: Markdown or HTML headings, PDF sections, code functions, rows of a table. Usually the best for real documents.",
                    "**Semantic**: embed sentences and start a new chunk where the meaning shifts. Good for long, unstructured text; slower to build.",
                    "**Parent-child (small to big)**: search over small chunks for precision, then send the larger parent section to the model for context.",
                    "**Sentence window**: retrieve one sentence, send it with a few neighbours on each side.",
                ]),
            ]),
            ("Adding context to chunks", [
                "A chunk like 'Revenue grew 3% over the previous quarter' is useless without knowing the company and the quarter. Prepend the document title and heading path to each chunk, or use a model to write one sentence of context per chunk before embedding. This is sometimes called contextual retrieval and often improves recall noticeably.",
                ("code", "python", "def contextual_chunk(doc, section, text):\n    header = f\"{doc.title} > {' > '.join(section.path)}\"\n    return {\"text\": f\"{header}\\n\\n{text}\", \"meta\": {\"doc_id\": doc.id, \"page\": section.page,\n            \"acl\": doc.allowed_groups, \"updated\": doc.updated_at}}"),
            ]),
            ("Special content", [
                ("ul", [
                    "**Tables**: keep each table whole, or split by rows while repeating the header row in every chunk.",
                    "**Code**: split by function or class, never mid-function.",
                    "**FAQs**: one question and its answer per chunk.",
                    "**Slides and short pages**: one page per chunk.",
                ]),
            ]),
            ("Choosing and tuning", [
                "Start with structure-aware splitting at a few hundred tokens with small overlap. Then build 30 to 50 real questions with known answer locations and measure recall@k for two or three chunk sizes and strategies. Pick by measurement, not by blog post.",
                ("tip", "Store chunk size and strategy as config and version your index, so you can compare and roll back."),
            ]),
        ],
        pitfalls=[
            "One fixed size for every document type.",
            "Splitting tables and code blocks in the middle.",
            "Dropping headings and titles, so chunks lose their meaning.",
            "Huge overlap that fills the index with near-duplicates.",
        ],
        checks=[
            "Chunk the same document set three ways and compare recall@5.",
            "Implement parent-child retrieval.",
            "Explain how you would chunk a PDF with tables and a code repository.",
        ],
        videos=["rag-campusx"],
        questions=[
            ("Why does chunking matter in RAG?", "Retrieval returns chunks, not documents. If an answer is split across chunks or buried in a huge one, the retriever can't find it and the model can't use it, however good the prompt is.", "Easy"),
            ("Compare fixed-size, recursive and semantic chunking.", "Fixed-size is simplest but cuts across sentences. Recursive splits on natural boundaries like paragraphs first, a good default. Semantic splits where embeddings show a topic shift; more coherent chunks but slower and costlier to build.", "Medium"),
            ("What is parent-child chunking?", "Index small child chunks for precise matching, but when one matches, send its larger parent section to the model. You get precise retrieval and enough surrounding context to answer well.", "Medium"),
            ("How would you chunk documents that contain tables?", "Extract tables separately, keep small tables whole as Markdown or HTML, split large ones by rows with the header repeated, and store a short description of each table so questions in plain language can find it.", "Medium"),
            ("How do you pick the right chunk size?", "Treat it as an experiment: build a labelled question set, try a few sizes and strategies, measure retrieval recall and answer quality, and also watch cost, since bigger chunks mean more tokens per answer.", "Hard"),
        ],
    ),
    dict(
        slug="vector-db", title="Vector databases and metadata filtering", stage="retrieval", hours=10,
        summary="Store and search millions of embeddings quickly, and filter them by metadata and permissions.",
        why="Once you have more than a few thousand chunks you need an index and filters. Interviewers expect you to compare options and explain how filtering works.",
        sections=[
            ("What a vector database does", [
                "It stores vectors with an id and metadata, and answers 'find the k nearest vectors to this one' fast. Comparing against every vector is exact but slow at scale, so databases use **approximate nearest neighbour (ANN)** indexes that trade a little recall for a lot of speed.",
                ("ul", [
                    "**Similarity**: cosine similarity or dot product for most text embeddings; use whatever the embedding model's docs recommend.",
                    "**HNSW**: a layered graph you walk from coarse to fine. Fast and accurate; uses more memory. The most common default.",
                    "**IVF**: groups vectors into clusters and searches only the nearest clusters. Lower memory; tune how many clusters to probe.",
                    "**Quantisation**: stores compressed vectors to save memory, at some cost to recall.",
                ]),
            ]),
            ("Choosing a store", [
                ("ul", [
                    "**pgvector (Postgres)**: vectors next to your existing data, with SQL filters and transactions. Great up to millions of vectors if you already run Postgres.",
                    "**Pinecone**: fully managed and serverless; little to operate.",
                    "**Qdrant, Weaviate, Milvus**: open-source, self-host or managed cloud; strong filtering and hybrid search.",
                    "**Chroma**: easy local development and prototypes.",
                    "**OpenSearch or Elasticsearch**: keyword and vector search in one engine; Amazon OpenSearch Serverless is a common Bedrock Knowledge Bases backend.",
                    "**Cloud search services**: Azure AI Search, Vertex AI Vector Search, MongoDB Atlas Vector Search.",
                ]),
                "Decide on: scale, filtering needs, hybrid search, multi-tenancy, where data must live, cost and what your team already operates.",
            ]),
            ("Metadata filtering", [
                "Filters narrow the search to chunks that match conditions such as `department = 'HR'`, `year >= 2025` or `doc_type = 'policy'`.",
                ("ul", [
                    "**Pre-filtering**: apply the filter first, then search among matches. Always correct; can be slow if the filter is very selective and the index isn't built for it.",
                    "**Post-filtering**: search first, then drop results that don't match. Fast, but can return fewer than k results, or none.",
                    "**Filtered ANN**: modern stores apply filters while walking the index, giving the best of both. Check your store's docs.",
                ]),
                ("code", "python", "results = index.query(\n    vector=embed(question),\n    top_k=8,\n    filter={\"tenant_id\": user.tenant_id,\n            \"allowed_groups\": {\"$in\": user.groups},\n            \"year\": {\"$gte\": 2025}},\n)"),
            ]),
            ("Self-query: filters from the question", [
                "Users write 'What did the 2025 travel policy say about hotels?'. A model call can turn that into a search text ('hotel rules') plus a filter (`doc_type = policy`, `year = 2025`). Validate the generated filter against an allowed list of fields and values before running it.",
            ]),
            ("Permissions and multi-tenancy", [
                ("ul", [
                    "Store access rights on every chunk and always add the user's filter in code, never from the model.",
                    "Separate tenants with namespaces, collections or a mandatory tenant filter.",
                    "When access changes in the source system, update the metadata quickly.",
                ]),
                ("tip", "Test permissions with a user who should see nothing, and check that they really get nothing."),
            ]),
        ],
        pitfalls=[
            "Post-filtering a selective filter and getting empty results.",
            "Letting the model write raw filter expressions without validation.",
            "Forgetting to update metadata when permissions change.",
            "Picking a new database when pgvector on the existing Postgres would do.",
        ],
        checks=[
            "Explain HNSW and IVF in plain words.",
            "Compare pgvector and a managed vector database for a given scale.",
            "Implement a permission filter and prove a user can't retrieve another team's chunks.",
            "Build a self-query step with validated filters.",
        ],
        videos=["rag-campusx"],
        questions=[
            ("What is approximate nearest neighbour search and why use it?", "Finding vectors that are very likely the closest without comparing against every vector. Indexes such as HNSW or IVF make search fast at millions of vectors, at the cost of occasionally missing a true neighbour.", "Medium"),
            ("Explain HNSW at a high level.", "A layered graph of vectors. Search starts at a sparse top layer to find the right region quickly, then moves down to denser layers to refine. It's fast and accurate but memory hungry.", "Medium"),
            ("Pre-filtering or post-filtering?", "Pre-filtering applies conditions first and always returns correct matches, but can be slow for very selective filters without index support. Post-filtering is fast but may return fewer than k results. Many stores now filter during the index walk.", "Medium"),
            ("How would you enforce document permissions in a vector search?", "Store allowed users or groups and the tenant on every chunk, add a mandatory filter built from the signed-in user in code, keep metadata in sync with the source system and test with restricted users.", "Medium"),
            ("What is self-query retrieval?", "Using a model to split a natural-language question into a semantic search query and structured metadata filters, such as year or document type. The generated filter must be validated against allowed fields.", "Medium"),
            ("How do you choose a vector database?", "By scale, latency needs, filtering and hybrid search support, multi-tenancy, hosting and data residency rules, cost, and what the team already runs. Start simple, such as pgvector, and move when measurements say so.", "Hard"),
        ],
    ),
    dict(
        slug="multimodal-rag", title="RAG over PDFs with images and tables", stage="retrieval", hours=10,
        summary="Answer questions from real PDFs that contain scanned pages, tables, charts and diagrams.",
        why="Company documents are rarely clean text. Invoices, manuals, reports and slide decks hide answers in tables and pictures, and a text-only pipeline silently misses them.",
        sections=[
            ("Why plain text extraction fails", [
                ("ul", [
                    "Scanned pages have no text layer, so extraction returns nothing.",
                    "Tables come out as jumbled lines with columns mixed together.",
                    "Charts and diagrams carry the answer but have no text at all.",
                    "Multi-column layouts, headers and footers get interleaved.",
                ]),
            ]),
            ("Step 1: parse the layout", [
                "Use a layout-aware parser that returns text blocks, headings, tables and images with their positions and page numbers.",
                ("ul", [
                    "**Open source**: Docling, Unstructured, PyMuPDF for text and images.",
                    "**Managed services**: Amazon Textract, Azure AI Document Intelligence, Google Document AI, LlamaParse.",
                    "**OCR** for scanned pages; most of the above include it.",
                    "**A vision-capable LLM** can also read a page image and return Markdown. Good quality, but check cost on large volumes.",
                ]),
            ]),
            ("Step 2: handle each content type", [
                ("ul", [
                    "**Text**: chunk by headings as usual, keeping page numbers.",
                    "**Tables**: convert to Markdown or HTML, keep them whole or split by rows with headers, and write a one-line summary of what the table shows.",
                    "**Images and charts**: send each to a vision model to write a detailed caption ('Bar chart of monthly sales in 2025; March is highest at 4.2 crore'). Embed the caption, and store a link to the original image.",
                ]),
            ]),
            ("Step 3: choose an indexing approach", [
                ("ol", [
                    "**Everything as text**: captions and table summaries are embedded like other chunks. Simple, works with any vector store, and the most common choice.",
                    "**Multimodal embeddings**: models such as Amazon Titan Multimodal Embeddings or Cohere's multimodal embed put images and text in the same vector space, so a text query can find an image directly.",
                    "**Page images**: embed whole page screenshots with a vision retrieval model (ColPali-style) and skip parsing. Strong on visually rich documents; heavier to store and serve.",
                ]),
            ]),
            ("Step 4: answer with the original", [
                "When a caption or table matches, send the model the original image or table, not just the caption, using a vision-capable model. Cite the page number so users can check.",
                ("code", "python", "hits = search(question, k=6, filter=user_filter)\ncontent = [{\"type\": \"text\", \"text\": f\"Question: {question}\"}]\nfor h in hits:\n    if h.meta[\"kind\"] == \"image\":\n        content.append(image_block(load_image(h.meta[\"image_path\"])))\n    content.append({\"type\": \"text\", \"text\": f\"[p.{h.meta['page']}] {h.text}\"})\nanswer = vision_llm(system=GROUNDED_ANSWER_RULES, content=content)"),
            ]),
        ],
        pitfalls=[
            "Assuming every PDF has a text layer.",
            "Flattening tables into a stream of numbers.",
            "Short captions like 'a chart' that carry no searchable facts.",
            "Not keeping page numbers, so answers can't be checked.",
        ],
        checks=[
            "Build RAG over a PDF with a table and a chart, and answer a question only the chart can answer.",
            "Compare text-only extraction with layout-aware parsing on five tricky pages.",
            "Explain three ways to index images for retrieval.",
        ],
        videos=[],
        questions=[
            ("How would you build RAG over PDFs that contain images and tables?", "Parse with a layout-aware tool and OCR, convert tables to Markdown or HTML with summaries, caption images with a vision model, embed text, tables and captions with page metadata, and at answer time pass the original images or tables to a vision-capable model with citations.", "Medium"),
            ("What are multimodal embeddings?", "Embeddings that place images and text in the same vector space, so a text query can retrieve a relevant image directly without first captioning it.", "Medium"),
            ("How do you handle scanned PDFs?", "Detect pages without a text layer and run OCR, or use a document AI service or vision model to transcribe them. Check OCR quality on a sample, especially for tables and handwriting.", "Easy"),
            ("Why caption images instead of only embedding them?", "Captions turn visual content into searchable text that works with any text embedding and vector store, can include exact numbers from charts, and are easy to review. You can still send the original image at answer time.", "Medium"),
            ("What trade-offs come with using a vision LLM to parse every page?", "High quality on complex layouts, but higher cost and latency at volume, possible hallucinated values, and the need to check outputs. Many teams use cheaper parsers by default and a vision model only for hard pages.", "Hard"),
        ],
    ),
    # ------------------------------------------------------------------ agents
    dict(
        slug="mcp", title="Model Context Protocol (MCP)", stage="agents", hours=8,
        summary="Expose tools, data and prompts once through MCP, and use them from any MCP-capable AI app.",
        why="MCP has become the standard way to connect AI apps to tools and data. Building and securing an MCP server is now a common interview task and a common first project at work.",
        sections=[
            ("The idea", [
                "Before MCP, every AI app needed its own integration for every tool. MCP defines one protocol: a **host** (the AI app, such as Claude Desktop, an IDE or your own agent) runs an MCP **client** for each **server** it connects to. Servers expose capabilities; clients discover and use them. Messages are JSON-RPC.",
            ]),
            ("What a server can expose", [
                ("ul", [
                    "**Tools**: functions the model can call, with a JSON schema for arguments. Model-controlled.",
                    "**Resources**: read-only data identified by URIs, such as files, records or schemas, that the app can attach as context. App-controlled.",
                    "**Prompts**: reusable prompt templates a user can pick, such as 'summarise this PR'. User-controlled.",
                ]),
                "Clients can also offer features to servers, such as **sampling** (the server asks the host's model to generate text), **roots** (which folders the server may use) and **elicitation** (the server asks the user for more input).",
            ]),
            ("Transports", [
                ("ul", [
                    "**stdio**: the host starts the server as a local subprocess and talks over standard input and output. Simple and private; good for local tools.",
                    "**Streamable HTTP**: the server runs as a web service with one endpoint for POST and GET, optionally streaming with server-sent events. Use it for remote, shared servers. It replaced the older HTTP plus SSE transport.",
                ]),
                "Remote servers should require authentication; the spec uses OAuth for this. Local HTTP servers should bind to localhost and check the `Origin` header.",
            ]),
            ("Build a small server in Python", [
                ("code", "python", "# pip install \"mcp[cli]\"   (the official Python SDK, version 2)\nfrom mcp.server import MCPServer\n\nmcp = MCPServer(\"Orders\")\n\n@mcp.tool()\ndef order_status(order_id: str) -> str:\n    \"\"\"Look up the delivery status of one order, like A-1029.\"\"\"\n    return db.get_status(order_id)\n\n@mcp.resource(\"orders://{order_id}\")\ndef order_details(order_id: str) -> str:\n    \"\"\"Full order record as JSON.\"\"\"\n    return db.get_json(order_id)"),
                "Test it with `uv run mcp dev server.py`, which opens the MCP Inspector, then add it to a host's configuration. Version 1 of the SDK, still common in tutorials, used `from mcp.server.fastmcp import FastMCP` with the same decorators.",
            ]),
            ("Security", [
                ("ul", [
                    "Treat every server like a dependency with access to your data: check who publishes it and pin versions.",
                    "**Tool poisoning**: a malicious server can hide instructions in tool descriptions. Review descriptions and prefer trusted servers.",
                    "Give servers least privilege and scoped tokens; never pass the user's master credentials through.",
                    "Keep human approval for tools that send, pay or delete, whatever the server says.",
                ]),
            ]),
        ],
        pitfalls=[
            "Exposing dozens of tools at once, so the model picks badly.",
            "Running untrusted community servers with full access.",
            "A remote server with no authentication.",
            "Writing logs to stdout in a stdio server, which corrupts the protocol stream.",
        ],
        checks=[
            "Build an MCP server with two tools and one resource and use it from a host.",
            "Explain tools, resources and prompts with an example of each.",
            "Explain when to use stdio and when Streamable HTTP.",
            "List three security risks of MCP and how to reduce them.",
        ],
        videos=["mcp-piyush", "a2a-mcp-krish"],
        questions=[
            ("What problem does MCP solve?", "It standardises how AI applications connect to tools and data. Instead of building a custom integration for every app and tool pair, a tool is wrapped once as an MCP server and any MCP-capable host can use it.", "Easy"),
            ("Explain host, client and server in MCP.", "The host is the AI application. It creates one MCP client per connection, and each client talks to one MCP server, which exposes tools, resources and prompts.", "Easy"),
            ("What is the difference between tools, resources and prompts?", "Tools are functions the model decides to call. Resources are read-only data the application chooses to attach as context. Prompts are templates the user picks. They differ in who controls them.", "Medium"),
            ("stdio or Streamable HTTP?", "stdio for local servers launched by the host as a subprocess, which is simple and keeps data on the machine. Streamable HTTP for remote or shared servers that many clients reach over the network, with authentication.", "Medium"),
            ("What security risks does MCP introduce?", "Untrusted servers, tool poisoning through hidden instructions in descriptions, over-broad access tokens, prompt injection through returned data, and unauthenticated remote servers. Mitigate with trusted sources, least privilege, auth, review and human approval for risky actions.", "Hard"),
        ],
    ),
    dict(
        slug="langgraph", title="LangGraph", stage="agents", hours=12,
        summary="Build agents and workflows as graphs with shared state, loops, persistence and human approval steps.",
        why="Production agents need control: branching, retries, memory across turns and pauses for a person to approve. LangGraph is a popular way to get that, and many applied AI roles ask for it.",
        sections=[
            ("The core ideas", [
                ("ul", [
                    "**State**: a typed dictionary shared by every step, such as the messages so far and any results.",
                    "**Nodes**: Python functions that read the state and return updates.",
                    "**Edges**: which node runs next. **Conditional edges** choose the next node based on the state, which is how loops and routing work.",
                    "**START and END**: special nodes for where the graph begins and stops.",
                    "**Compile**: turns the builder into a runnable graph with `invoke` and `stream`.",
                ]),
            ]),
            ("A tool-using agent as a graph", [
                ("code", "python", "from typing import TypedDict, Annotated\nimport operator\nfrom langgraph.graph import StateGraph, START, END\n\nclass State(TypedDict):\n    messages: Annotated[list, operator.add]   # new messages are appended\n\ndef call_model(state: State):\n    return {\"messages\": [model_with_tools.invoke(state[\"messages\"])]}\n\ndef run_tools(state: State):\n    return {\"messages\": execute_tool_calls(state[\"messages\"][-1])}\n\ndef next_step(state: State):\n    return \"tools\" if state[\"messages\"][-1].tool_calls else END\n\nbuilder = StateGraph(State)\nbuilder.add_node(\"model\", call_model)\nbuilder.add_node(\"tools\", run_tools)\nbuilder.add_edge(START, \"model\")\nbuilder.add_conditional_edges(\"model\", next_step, [\"tools\", END])\nbuilder.add_edge(\"tools\", \"model\")\ngraph = builder.compile()"),
            ]),
            ("Persistence and memory", [
                "Compile with a **checkpointer** and LangGraph saves the state after every step under a `thread_id`. You get conversation memory, the ability to resume after a crash and 'time travel' to replay from an earlier step.",
                ("code", "python", "from langgraph.checkpoint.memory import InMemorySaver   # use a Postgres or Redis saver in production\n\ngraph = builder.compile(checkpointer=InMemorySaver())\nconfig = {\"configurable\": {\"thread_id\": \"user-42-chat-7\"}}\ngraph.invoke({\"messages\": [(\"user\", \"Refund order A-1029\")]}, config)"),
            ]),
            ("Human in the loop", [
                "Call `interrupt()` inside a node to pause the graph and hand a question to your app. The state is saved; when the person answers, resume with `Command(resume=...)` and the same `thread_id`.",
                ("code", "python", "from langgraph.types import interrupt, Command\n\ndef approve_refund(state):\n    ok = interrupt({\"question\": \"Issue this refund?\", \"amount\": state[\"amount\"]})\n    return {\"approved\": ok}\n\n# later, after the user clicks Approve:\ngraph.invoke(Command(resume=True), config)"),
            ]),
            ("Multi-agent patterns in LangGraph", [
                ("ul", [
                    "**Supervisor**: one agent routes work to specialist agents and combines their results.",
                    "**Handoffs**: agents pass control to each other directly.",
                    "**Subgraphs**: a whole graph used as one node inside a bigger graph.",
                ]),
                "Start with one agent and good tools; split into several only when one prompt can't handle the job well.",
            ]),
        ],
        pitfalls=[
            "Using the in-memory checkpointer in production, so memory vanishes on restart.",
            "Reusing one thread_id across users.",
            "No recursion or step limit on loops.",
            "Building a multi-agent system before a single agent has been measured.",
        ],
        checks=[
            "Build a tool-using agent as a graph with a conditional edge.",
            "Add a checkpointer and show memory across two invocations.",
            "Add an approval step with interrupt and resume it.",
            "Explain the supervisor pattern and when you would use it.",
        ],
        videos=["langgraph-campusx"],
        questions=[
            ("What is LangGraph?", "A library for building stateful agents and workflows as graphs: nodes are functions, edges define what runs next, and a shared state flows through. It adds persistence, streaming, human-in-the-loop and support for loops and branching.", "Easy"),
            ("What are state, nodes and edges in LangGraph?", "State is the shared data, usually a typed dictionary. Nodes are functions that read state and return updates. Edges connect nodes; conditional edges pick the next node from the state, enabling loops and routing.", "Easy"),
            ("How does memory work in LangGraph?", "A checkpointer saves state after each step under a thread_id. Invoking again with the same thread_id continues from the saved state. Long-term memory across threads is kept in a separate store.", "Medium"),
            ("How do you add human approval to a LangGraph agent?", "Call interrupt() in the node before the risky action. The graph pauses and saves state; your app shows the request, then resumes with Command(resume=answer) using the same thread_id.", "Medium"),
            ("When would you use a multi-agent design?", "When one agent's prompt and tool list get too large or the task splits into clearly different skills, such as research, writing and review. Measure against a single agent first, since multi-agent systems cost more and are harder to debug.", "Hard"),
        ],
    ),
    dict(
        slug="a2a", title="Agent2Agent protocol (A2A)", stage="agents", hours=5,
        summary="Let agents built by different teams and frameworks discover each other and work together through a standard protocol.",
        why="As companies build many agents, they need them to cooperate without sharing code. A2A is the open standard for that, and 'A2A versus MCP' is a common interview question.",
        sections=[
            ("What A2A is", [
                "A2A is an open protocol, started by Google and now governed by the Linux Foundation, for communication between independent AI agents. Agents stay opaque: they share tasks and results, not their internal prompts, tools or memory. Version 1.0 is the current release.",
            ]),
            ("Core pieces", [
                ("ul", [
                    "**Agent Card**: a JSON document describing an agent's name, skills, endpoint, supported features and how to authenticate. Commonly served at `/.well-known/agent-card.json` for discovery.",
                    "**Task**: a unit of work with an id and a lifecycle, such as submitted, working, input required, completed, failed or cancelled.",
                    "**Message**: one turn from the client ('user') or the remote agent ('agent'), made of **parts**.",
                    "**Part**: a piece of content: text, a file or structured data.",
                    "**Artifact**: an output the agent produces for a task, such as a report or a file.",
                ]),
            ]),
            ("How agents talk", [
                ("ol", [
                    "The client agent fetches the remote agent's Agent Card and checks its skills.",
                    "It sends a message that starts a task.",
                    "The remote agent works, possibly asking for more input, and streams status updates.",
                    "It returns artifacts when the task completes.",
                ]),
                "A2A runs over standard web technology with bindings for JSON-RPC, gRPC and HTTP with JSON. Long tasks can stream updates or send push notifications to a webhook.",
            ]),
            ("A2A and MCP together", [
                ("ul", [
                    "**MCP** connects one agent to its tools and data: 'what can I use?'",
                    "**A2A** connects agents to other agents: 'who can I delegate to?'",
                ]),
                "A travel agent might use MCP to reach a flights API, and A2A to ask a separate expense-policy agent, owned by another team, whether the booking is allowed.",
            ]),
            ("Production concerns", [
                ("ul", [
                    "Authenticate both sides; the Agent Card declares supported schemes.",
                    "Treat messages from other agents as untrusted input: they can carry prompt injection.",
                    "Set timeouts and handle tasks that stall in 'input required'.",
                    "Trace requests across agents so you can debug a chain of delegations.",
                ]),
            ]),
        ],
        pitfalls=[
            "Using A2A where a simple function call or MCP tool would do.",
            "Trusting a remote agent's output without checks.",
            "Exposing an Agent Card that advertises more skills than you support.",
        ],
        checks=[
            "Explain the Agent Card, task, message, part and artifact.",
            "Draw a system that uses MCP and A2A together.",
            "Explain how a long-running A2A task reports progress.",
        ],
        videos=["a2a-mcp-krish"],
        questions=[
            ("What is the A2A protocol?", "An open standard for independent AI agents to discover each other and collaborate. Agents publish Agent Cards, exchange messages and tasks, and return artifacts, without exposing their internal prompts, tools or memory.", "Easy"),
            ("How is A2A different from MCP?", "MCP connects an agent or AI app to tools, data and prompts. A2A connects agents to other agents as peers that can take on whole tasks. They are complementary: an agent can use MCP for its tools and A2A to delegate to other agents.", "Medium"),
            ("What is an Agent Card?", "A JSON document an A2A agent publishes, usually at a well-known URL, describing its identity, skills, endpoint, capabilities such as streaming, and required authentication, so other agents can discover and call it.", "Easy"),
            ("How does A2A handle long-running tasks?", "Tasks have a lifecycle with states. Clients can stream status and artifact updates, poll the task, or register a webhook for push notifications, and the agent can pause in an input-required state to ask for more information.", "Medium"),
            ("What security issues come with agent-to-agent communication?", "Spoofed or over-claiming Agent Cards, weak authentication, prompt injection carried in messages and artifacts, data leaking to agents that shouldn't see it, and hard-to-trace chains of delegation. Use strong auth, allow-lists, input checks and end-to-end tracing.", "Hard"),
        ],
    ),
    # ------------------------------------------------------------------ quality
    dict(
        slug="rag-evals", title="RAG evals", stage="quality", hours=8,
        summary="Measure retrieval and generation separately, with metrics like context precision, context recall, faithfulness and answer relevancy.",
        why="A RAG system can fail in the retriever, the generator or both. Separate metrics tell you which part to fix, and interviewers expect you to name and explain them.",
        sections=[
            ("Build the test set", [
                ("ul", [
                    "50 to 200 real questions, each with the expected answer and the document or passage that contains it.",
                    "Include questions with no answer in the documents, multi-part questions and questions that need a table or image.",
                    "Generate extra candidates with a model if needed, then review them by hand.",
                ]),
            ]),
            ("Retrieval metrics", [
                ("ul", [
                    "**Recall@k / hit rate**: did the right passage appear in the top k?",
                    "**MRR**: how high did the first right passage rank?",
                    "**Context precision**: of the passages retrieved, how many were actually relevant, and were the relevant ones ranked near the top?",
                    "**Context recall**: did the retrieved passages contain everything needed to produce the expected answer?",
                ]),
            ]),
            ("Generation metrics", [
                ("ul", [
                    "**Faithfulness (groundedness)**: is every claim in the answer supported by the retrieved passages? This is the main hallucination check.",
                    "**Answer relevancy**: does the answer actually address the question?",
                    "**Answer correctness**: does it match the reference answer?",
                    "**Citation accuracy**: do the cited sources really support the sentences they're attached to?",
                    "**Refusal behaviour**: for unanswerable questions, does it say it doesn't know?",
                ]),
            ]),
            ("Tools", [
                "**RAGAS** is a popular open-source library with these metrics (context precision, context recall, faithfulness, response relevancy, noise sensitivity and more), mostly computed with an LLM judge. DeepEval, TruLens, LangSmith and Amazon Bedrock's RAG evaluation offer similar checks. Whatever you use, compare the judge with human labels on a sample before trusting it.",
                ("code", "python", "for case in cases:\n    hits = retrieve(case.question, k=5)\n    answer = generate(case.question, hits)\n    record(case.id,\n        recall_at_5 = case.source_id in [h.id for h in hits],\n        faithfulness = judge(\"Is every claim supported by the sources?\", answer, hits),\n        relevancy = judge(\"Does this answer the question?\", answer, case.question),\n        correct = judge(\"Does it match the reference?\", answer, case.reference))"),
            ]),
            ("Reading the results", [
                ("ul", [
                    "Low recall: fix chunking, embeddings, hybrid search, query rewriting or filters.",
                    "Good recall, low precision: add a reranker or retrieve fewer passages.",
                    "Good context, low faithfulness: tighten the prompt, lower temperature or try a stronger model.",
                    "Always break results down by question type; one average hides broken categories.",
                ]),
            ]),
        ],
        pitfalls=[
            "Only scoring the final answer, so retrieval problems stay hidden.",
            "Trusting LLM-judge scores without checking them against people.",
            "A test set with no unanswerable questions.",
            "Never refreshing the test set as documents change.",
        ],
        checks=[
            "Build a 50-question RAG test set with reference passages.",
            "Compute recall@k, faithfulness and answer relevancy for two pipeline versions.",
            "Explain each RAGAS metric to a non-specialist.",
        ],
        videos=[],
        questions=[
            ("How do you evaluate a RAG system?", "Separately score retrieval (recall@k, context precision, context recall) and generation (faithfulness, answer relevancy, correctness, citation accuracy) on a labelled question set, then track the same metrics on sampled live traffic.", "Medium"),
            ("What is faithfulness in RAG evaluation?", "Whether every claim in the answer is supported by the retrieved context. Low faithfulness means the model added information the sources don't contain, which is a hallucination.", "Easy"),
            ("Context precision versus context recall?", "Context precision asks whether the retrieved passages are relevant and well ranked. Context recall asks whether they contain all the information needed for the reference answer. Low recall means missing information; low precision means noise.", "Medium"),
            ("What is RAGAS?", "An open-source library for evaluating RAG pipelines with metrics such as context precision, context recall, faithfulness and response relevancy, mostly computed with an LLM judge.", "Easy"),
            ("Faithfulness is high but users say answers are wrong. What's happening?", "The model is faithfully repeating the wrong or outdated context. Retrieval is finding the wrong passages, or the documents themselves are wrong. Check context recall and precision and the source data, not the prompt.", "Hard"),
        ],
    ),
    # ------------------------------------------------------------------ ship
    dict(
        slug="token-optimisation", title="Token optimisation", stage="ship", hours=6,
        summary="Cut cost and latency by sending, generating and paying for fewer tokens, without losing quality.",
        why="Tokens are the unit you pay for and wait for. A few simple techniques often cut an AI feature's bill by half or more.",
        sections=[
            ("Measure first", [
                "Log input tokens, output tokens, cached tokens, model and cost for every call, grouped by feature. Most of the cost usually comes from one or two places, such as long chat histories or too many retrieved chunks.",
            ]),
            ("Send fewer input tokens", [
                ("ul", [
                    "Retrieve fewer, better chunks: rerank and keep the top 3 to 5 instead of 20.",
                    "Summarise or trim long chat histories; keep the last few turns plus a running summary.",
                    "Trim tool results to the fields the model needs instead of whole API responses.",
                    "Shorten system prompts: remove repetition, keep the rules that change behaviour.",
                    "Downscale images to the size the task needs; images can cost many tokens.",
                ]),
            ]),
            ("Prompt caching", [
                "Most providers can cache a long, unchanging prompt prefix (system prompt, tool definitions, a large document) and charge much less for it on later calls, with faster responses. Put static content first and changing content last so the prefix stays identical.",
                ("tip", "Check each provider's rules: some cache automatically, others need explicit cache markers, and caches expire after a few minutes without use."),
            ]),
            ("Generate fewer output tokens", [
                ("ul", [
                    "Ask for the length you need and set a max output tokens limit.",
                    "Use structured output with short field names instead of prose when code will read it.",
                    "Use reasoning models only where needed; their thinking tokens are billed.",
                ]),
            ]),
            ("Pay less per token", [
                ("ul", [
                    "**Model routing**: send easy requests to a small model, hard ones to a large model.",
                    "**Batch APIs**: run non-urgent jobs in bulk at a discount.",
                    "**Response caching**: reuse answers for repeated questions; semantic caching matches similar questions, but check for stale or wrong reuse.",
                    "Count tokens with the provider's tokenizer or token-counting endpoint before sending very large prompts.",
                ]),
            ]),
        ],
        pitfalls=[
            "Optimising cost without an eval set, so quality quietly drops.",
            "Putting the current date or user name at the start of the prompt, which breaks prefix caching.",
            "Semantic caching that serves one user's answer to another.",
        ],
        checks=[
            "Show a cost breakdown per feature and cut the biggest one by 30 percent.",
            "Set up prompt caching and show cached tokens in your logs.",
            "Route requests between two models and prove quality held on your evals.",
        ],
        videos=[],
        questions=[
            ("How would you reduce the cost of an LLM feature?", "Measure token use per feature, then trim context (fewer chunks, summarised history, smaller tool outputs), use prompt caching for static prefixes, cap output length, route easy requests to smaller models, batch offline jobs and cache repeated answers, checking evals after each change.", "Medium"),
            ("What is prompt caching and how do you benefit from it?", "Providers store the processed form of a repeated prompt prefix and bill it at a lower rate on later calls, which also lowers latency. Keep static content like system prompts and tool definitions at the start and unchanged.", "Medium"),
            ("Why do input and output tokens matter differently?", "They are priced separately, and output tokens usually cost several times more and are generated one at a time, so they drive latency. Long outputs hurt both cost and speed.", "Easy"),
            ("What is model routing?", "Choosing which model handles a request based on its difficulty or type, so cheap small models handle most traffic and expensive models handle only what needs them.", "Easy"),
            ("What risks come with semantic caching?", "Returning an answer to a similar but different question, serving stale answers after data changes, and leaking one user's answer to another. Use high similarity thresholds, scope caches per user or tenant, and expire entries.", "Hard"),
        ],
    ),
    dict(
        slug="bedrock", title="Amazon Bedrock", stage="ship", hours=10,
        summary="Build generative AI apps on AWS with managed models, Knowledge Bases for RAG, agents and Guardrails.",
        why="Many companies, especially enterprises and services firms, build on AWS. Bedrock gives them many models behind one API inside their own AWS account, and it appears in a large share of applied AI job posts in India.",
        sections=[
            ("What Bedrock gives you", [
                ("ul", [
                    "**Many models, one API**: Anthropic Claude, Amazon Nova and Titan, Meta Llama, Mistral, Cohere, DeepSeek and others, billed per token.",
                    "**Knowledge Bases**: managed RAG: ingest from S3 and other sources, chunk, embed and store in a vector store such as OpenSearch Serverless, Aurora PostgreSQL or S3 Vectors.",
                    "**Agents**: managed agents that call your APIs through action groups (usually Lambda functions); **AgentCore** for running and operating your own agents built with any framework.",
                    "**Guardrails**: content filters, denied topics, word filters, PII masking and contextual grounding checks.",
                    "**Evaluations**, batch inference, prompt management and model customisation.",
                ]),
                "Data stays in your AWS account and region, access is controlled with IAM, and calls are logged with CloudTrail, which is why enterprises like it.",
            ]),
            ("Calling a model with the Converse API", [
                ("code", "python", "import boto3\n\nbr = boto3.client(\"bedrock-runtime\", region_name=\"ap-south-1\")\nresp = br.converse(\n    modelId=MODEL_ID,   # copy the model or inference profile ID from the Bedrock console\n    system=[{\"text\": \"You answer HR policy questions briefly.\"}],\n    messages=[{\"role\": \"user\", \"content\": [{\"text\": \"How many casual leaves do I get?\"}]}],\n    inferenceConfig={\"maxTokens\": 300, \"temperature\": 0.2},\n)\nprint(resp[\"output\"][\"message\"][\"content\"][0][\"text\"])\nprint(resp[\"usage\"])   # input and output token counts"),
                "Converse works the same way across models, supports tool use and images, and has a streaming version, `converse_stream`. Some models are reached through **cross-region inference profiles**, which spread load across regions.",
            ]),
            ("RAG with Knowledge Bases", [
                ("code", "python", "agent_rt = boto3.client(\"bedrock-agent-runtime\")\nresp = agent_rt.retrieve_and_generate(\n    input={\"text\": question},\n    retrieveAndGenerateConfiguration={\n        \"type\": \"KNOWLEDGE_BASE\",\n        \"knowledgeBaseConfiguration\": {\"knowledgeBaseId\": KB_ID, \"modelArn\": MODEL_ARN},\n    },\n)\nprint(resp[\"output\"][\"text\"])\nfor c in resp[\"citations\"]:\n    print([r[\"location\"] for r in c[\"retrievedReferences\"]])"),
                "Use `retrieve` instead when you want only the passages and your own prompt. Knowledge Bases support chunking choices (fixed, hierarchical, semantic or none), metadata filters and parsing of PDFs with tables and images.",
            ]),
            ("Guardrails", [
                "Create a guardrail once and attach it to Converse calls with `guardrailConfig`, to Knowledge Bases and to Agents, or call the standalone `ApplyGuardrail` API to check any text, including output from models outside Bedrock. It can block harmful content, refuse denied topics, mask PII and flag answers that aren't grounded in the source.",
            ]),
            ("Cost and limits", [
                ("ul", [
                    "On-demand pricing per input and output token; batch inference is cheaper for offline jobs.",
                    "Prompt caching on supported models.",
                    "Watch per-model quotas (requests and tokens per minute) and request increases before launch.",
                    "Check that the model you need is available in your region.",
                ]),
            ]),
        ],
        pitfalls=[
            "Hard-coding a model ID that isn't available in your region.",
            "Forgetting IAM permissions for the runtime and the knowledge base role.",
            "Hitting default quotas on launch day.",
            "Assuming a guardrail replaces permission checks in your code.",
        ],
        checks=[
            "Call two different models through Converse with the same code.",
            "Build a Knowledge Base over an S3 folder and query it with citations.",
            "Attach a guardrail that masks phone numbers and blocks a denied topic.",
            "Explain when you'd use Bedrock Agents, AgentCore or your own LangGraph agent.",
        ],
        videos=["bedrock-krish"],
        questions=[
            ("What is Amazon Bedrock?", "A managed AWS service that offers many foundation models through one API, plus Knowledge Bases for RAG, Agents and AgentCore, Guardrails, evaluations and batch inference, with data kept in your AWS account and controlled by IAM.", "Easy"),
            ("What is the Converse API?", "Bedrock's unified chat API. The same request format of messages, system prompt and inference settings works across models, with support for tools, images and streaming through converse_stream.", "Easy"),
            ("How do Bedrock Knowledge Bases work?", "You point them at data sources such as S3. Bedrock parses, chunks and embeds the documents and stores vectors in a store such as OpenSearch Serverless. At query time retrieve returns passages, and retrieve_and_generate returns an answer with citations.", "Medium"),
            ("What can Bedrock Guardrails do?", "Filter harmful content, block denied topics, filter words, detect and mask PII, and check whether an answer is grounded in the source and relevant to the query. They attach to model calls, knowledge bases and agents, or run standalone through ApplyGuardrail.", "Medium"),
            ("Bedrock or calling a model provider's API directly?", "Bedrock suits teams already on AWS that need data to stay in their account and region, IAM and audit logging, one bill and access to several models. A direct API can give earlier access to new features or models. Compare model availability, features and price.", "Hard"),
        ],
    ),
]
