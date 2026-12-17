"""Company-wise prep for applied AI engineer roles.

These are representative practice questions written to match themes that
candidates commonly describe for applied AI, GenAI and AI product engineering
roles. They are not leaked or official questions, and formats change often.
Always check the job post and what the recruiter tells you.
"""

COMPANIES = [
    dict(
        key="google", name="Google", kind="Big tech",
        format="Candidates commonly describe coding rounds, a system design round that can centre on an LLM-powered feature, and behavioural questions about collaboration and impact.",
        focus=["Clean coding under time pressure", "Designing LLM features at scale", "Evaluation and quality", "Latency and cost trade-offs"],
        questions=[
            "Design an assistant that summarises long email threads. How do you evaluate the summaries?",
            "Implement a rate limiter for calls to a model API.",
            "How would you add citations to a generated answer and check they're correct?",
            "Your feature is accurate but too slow. Walk through what you'd change.",
            "How would you stop a document assistant from showing content a user can't access?",
            "Tell me about a launch you shipped and how you measured it.",
        ],
    ),
    dict(
        key="microsoft", name="Microsoft", kind="Big tech",
        format="Candidates commonly describe coding rounds, a design round on copilot-style features or Azure AI services, and conversations about customer focus and past projects.",
        focus=["Copilot-style assistants", "RAG over enterprise data", "Responsible AI and safety", "Cloud services and deployment"],
        questions=[
            "Design a copilot for a spreadsheet app that can explain and edit formulas.",
            "How do you ground answers in a company's SharePoint documents while respecting permissions?",
            "What responsible AI checks would you add before launching a customer-facing assistant?",
            "How would you handle prompt injection in emails the assistant reads?",
            "Build an API endpoint that streams model output and handles client disconnects.",
            "Tell me about a time you turned customer feedback into a product change.",
        ],
    ),
    dict(
        key="amazon", name="Amazon and AWS", kind="Big tech",
        format="Candidates commonly describe coding rounds, a design round, and behavioural questions structured around the Leadership Principles in nearly every interview.",
        focus=["Leadership Principles stories", "Customer-facing GenAI features", "Cost-aware design", "Operational excellence"],
        questions=[
            "Design a shopping assistant that answers questions about a product from its listing and reviews.",
            "How would you keep the cost of a GenAI feature under a fixed budget per customer?",
            "Your model provider has an outage at peak. What should your service do?",
            "How would you decide between a managed model service and running an open model yourself?",
            "Tell me about a time you disagreed with a decision and what you did.",
            "Tell me about a time you simplified something complex for a customer.",
        ],
    ),
    dict(
        key="ai-labs", name="AI labs (applied and solutions roles)", kind="Model providers",
        format="Candidates commonly describe practical coding exercises using the company's own API, a design or debugging round on a realistic customer scenario, and deep discussion of prompting, evals and safety.",
        focus=["Hands-on API building", "Prompting and evals in depth", "Agents and tool use", "Customer problem-solving"],
        questions=[
            "Build a small tool-using assistant in 45 minutes and explain your design choices.",
            "A customer's RAG app hallucinates. Diagnose it from these traces.",
            "How would you design evals for an agent that edits code?",
            "When would you recommend a workflow over an agent to a customer?",
            "Explain prompt injection to a non-technical customer and how they should mitigate it.",
            "How would you help a customer cut latency in half without losing quality?",
        ],
    ),
    dict(
        key="saas", name="Enterprise SaaS", kind="Product companies",
        format="Candidates commonly describe a coding round, a take-home or live build of a small AI feature, and a product-focused design discussion. Examples of such employers include CRM, IT service and collaboration software companies.",
        focus=["AI features inside existing products", "Multi-tenant data and permissions", "Product sense", "Shipping fast with quality"],
        questions=[
            "Add an 'AI summary' to support tickets. What do you build first and how do you measure it?",
            "How do you keep one customer's data out of another customer's prompts?",
            "Design a natural-language search over a customer's records.",
            "How would you let admins turn AI features on or off per team?",
            "What would you log for an AI feature, and what would you never log?",
            "Walk us through your take-home: what would you change with another week?",
        ],
    ),
    dict(
        key="product-india", name="Indian product companies", kind="Consumer and fintech",
        format="Candidates commonly describe DSA or machine-coding rounds, a low-level or high-level design round, and an AI-feature discussion. Examples of such employers include e-commerce, food delivery and payments companies.",
        focus=["Machine coding and clean design", "High-traffic, low-latency systems", "Support and catalogue automation", "Cost at scale"],
        questions=[
            "Design an assistant that answers 'where is my order?' for millions of users a day.",
            "Use an LLM to clean and categorise product listings. How do you control quality and cost?",
            "Build an in-memory cache with expiry for model responses.",
            "How would you support questions in Hindi and English mixed together?",
            "How do you decide which requests go to a small model and which to a large one?",
            "Tell me about a production issue you debugged end to end.",
        ],
    ),
    dict(
        key="services", name="IT services and consulting", kind="Services companies",
        format="Candidates commonly describe a technical interview on GenAI concepts and past projects, scenario questions about client use cases, and an HR round. Examples of such employers include TCS, Infosys, Accenture and Wipro.",
        focus=["Explaining GenAI clearly", "Client use cases and proofs of concept", "Cloud AI platforms", "Data privacy for clients"],
        questions=[
            "Explain RAG to a client's business team in two minutes.",
            "A client wants a chatbot over their policy PDFs. Outline the solution and the timeline.",
            "How would you keep a client's confidential data safe when using a hosted model?",
            "What would you include in a proof of concept, and how would you show it worked?",
            "Compare two cloud AI platforms you have used.",
            "Describe a GenAI project you built: architecture, challenges and results.",
        ],
    ),
    dict(
        key="startups", name="AI startups", kind="Startups",
        format="Candidates commonly describe a practical build or paid trial task, a conversation with founders about product thinking, and a review of what you've shipped. Expect to show working code.",
        focus=["Shipping end to end", "Owning a feature from idea to production", "Speed with judgement", "Your portfolio and GitHub"],
        questions=[
            "Here's our product. What AI feature would you build first, and why?",
            "Walk me through the best AI project on your GitHub. What would you redo?",
            "Build a working prototype of this feature by tomorrow. What do you cut?",
            "How do you know your prompt change made things better and not worse?",
            "How would you keep our model bill from doubling every month?",
            "What do you do when there's no spec?",
        ],
    ),
]
