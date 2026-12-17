"""Company-wise interview preparation.

These are representative practice questions written to match the themes
candidates commonly describe for each kind of company. They are not leaked
or official questions, and formats change often. Always check the job post
and what the recruiter tells you.
"""

COMPANIES = [
    dict(
        key="google", name="Google", kind="Big tech",
        format="Candidates commonly describe coding rounds on data structures and algorithms, an ML or ML-systems design round, ML fundamentals discussion, and a behavioural round on collaboration and impact.",
        focus=["Algorithms and clean code", "ML fundamentals and metrics", "Large-scale ML system design", "Search and ranking intuition"],
        questions=[
            "Design a system that suggests replies in an email client. How do you measure if it helps?",
            "Implement top-k frequent elements in a stream, then discuss memory limits.",
            "How would you detect and reduce bias in a ranking model?",
            "Explain how you would evaluate a retrieval system offline and online.",
            "Your model's offline metric improved but the A/B test is flat. What do you check?",
            "Tell me about a time you changed a project's direction based on data.",
        ],
    ),
    dict(
        key="microsoft", name="Microsoft", kind="Big tech",
        format="Candidates commonly describe coding rounds, a design round that increasingly covers LLM-based features, and conversations about past projects and customer focus.",
        focus=["Coding and problem solving", "LLM app design (RAG, copilots)", "Responsible AI practices", "Shipping in large products"],
        questions=[
            "Design a copilot feature inside a spreadsheet app. How does it get context safely?",
            "Implement an LRU cache and explain where you'd use one in an LLM service.",
            "How would you stop a document assistant from leaking files a user can't access?",
            "What responsible-AI checks would you run before launching a chat feature?",
            "Walk me through how you'd debug a RAG system giving outdated answers.",
            "Describe a project where you balanced quality against latency.",
        ],
    ),
    dict(
        key="amazon", name="Amazon", kind="Big tech",
        format="Candidates commonly describe coding, ML depth, a system design round and strong emphasis on behavioural questions mapped to Amazon's Leadership Principles.",
        focus=["Leadership Principles stories (STAR format)", "ML depth on past projects", "Scalable system design", "Customer-focused metrics"],
        questions=[
            "Design a product-question answering system for a shopping site using reviews and specs.",
            "How would you build a recommendation model and avoid a feedback loop?",
            "Tell me about a time you disagreed with your manager and what happened.",
            "Tell me about a time you made a decision with incomplete data.",
            "How would you reduce the inference cost of an LLM feature by half?",
            "Explain precision and recall to a non-technical product manager.",
        ],
    ),
    dict(
        key="meta", name="Meta", kind="Big tech",
        format="Candidates commonly describe coding rounds, an ML system design round focused on large-scale ranking or generative features, and a behavioural round.",
        focus=["Fast, correct coding", "Ranking and recommendation design", "Generative AI features at scale", "Experimentation and metrics"],
        questions=[
            "Design a feed ranking system. What features, labels and metrics would you use?",
            "How would you detect harmful content in images and text at scale?",
            "Design an AI assistant inside a messaging app with low latency.",
            "How do you choose between a two-tower model and a cross-encoder?",
            "Merge k sorted lists and analyse the complexity.",
            "How would you run an A/B test for a new generative feature?",
        ],
    ),
    dict(
        key="nvidia", name="NVIDIA", kind="Hardware and AI platforms",
        format="Candidates commonly describe deep technical discussions on deep learning, performance and GPUs, plus coding in Python or C++ depending on the team.",
        focus=["Deep learning internals", "GPU memory and performance", "Inference optimisation", "Distributed training"],
        questions=[
            "Explain what limits LLM inference speed on a GPU: compute or memory bandwidth?",
            "How do quantisation and KV caching speed up inference, and what do they cost?",
            "Compare data, tensor and pipeline parallelism.",
            "Why is mixed-precision training stable with loss scaling?",
            "Implement softmax in a numerically stable way.",
            "How would you profile a slow training job?",
        ],
    ),
    dict(
        key="ai-labs", name="AI labs and model companies", kind="AI-first",
        format="Candidates commonly describe practical coding exercises, deep discussion of LLM behaviour and evaluation, system design, and questions about safety and values.",
        focus=["Practical coding with model APIs", "Evals and reliability", "Agents and tool use", "Safety and misuse thinking"],
        questions=[
            "Build a small tool-calling loop in 45 minutes and handle errors from the tool.",
            "How would you evaluate whether a model follows instructions better after a change?",
            "Design an agent that books meetings. Where do you require human approval?",
            "How would you detect prompt injection in retrieved web pages?",
            "What are the failure modes of LLM-as-a-judge and how do you calibrate it?",
            "Why do you want to work on AI, and what risks worry you?",
        ],
    ),
    dict(
        key="flipkart", name="Flipkart", kind="Indian product company",
        format="Candidates commonly describe a coding or machine-coding round, an ML or problem-solving round tied to e-commerce, a design round and a hiring-manager round.",
        focus=["DSA and machine coding", "Search, ranking and recommendations", "Demand forecasting", "Multilingual and low-latency features"],
        questions=[
            "Design semantic product search that handles Hinglish queries.",
            "How would you forecast demand for a sale event with little history?",
            "Build a model to detect fake reviews. Which features and metrics?",
            "Design a shopping assistant chatbot grounded in the product catalogue.",
            "How would you keep search latency under 100 ms with a re-ranker?",
            "Implement a rate limiter for an API.",
        ],
    ),
    dict(
        key="services", name="IT services (TCS, Infosys, Accenture, Wipro)", kind="Services and consulting",
        format="Candidates commonly describe a technical interview on fundamentals and past projects, sometimes a coding test, and a managerial or HR round. GenAI roles often ask about client use cases and tools.",
        focus=["Explaining fundamentals clearly", "RAG and chatbots for clients", "Cloud AI services", "Communication and client handling"],
        questions=[
            "Explain RAG to a client who wants a chatbot over their policy documents.",
            "What is the difference between machine learning, deep learning and generative AI?",
            "How would you protect a client's confidential data in an LLM solution?",
            "Walk me through an AI project from your resume end to end.",
            "Which metrics would you report to a client for a document-extraction project?",
            "How would you estimate the effort and cost for a GenAI proof of concept?",
        ],
    ),
    dict(
        key="startups", name="AI startups", kind="Early stage",
        format="Candidates commonly describe a take-home or live build, a deep dive into something they shipped, and a conversation with founders about speed and ownership.",
        focus=["Shipping end to end, fast", "Pragmatic LLM engineering", "Owning cost and reliability", "Product sense"],
        questions=[
            "Build a working RAG demo over these PDFs in two hours. What would you do next?",
            "Our LLM bill doubled last month. How do you find out why and fix it?",
            "How would you decide between fine-tuning and better prompting for our use case?",
            "Show us something you built. What broke and how did you fix it?",
            "How would you add evals to a product that has none today?",
            "How do you decide what not to build?",
        ],
    ),
]
