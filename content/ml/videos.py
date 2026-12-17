"""Curated YouTube videos.

Every entry was checked against its YouTube watch page (title and channel)
on 17 Dec 2026. When you add a video, open it first and copy the exact title.
"""

VIDEOS = {
    # Foundations
    "py-fcc": dict(id="rfscVS0vtbw", title="Learn Python - Full Course for Beginners", channel="freeCodeCamp.org", stage="foundations", kind="Course"),
    "linalg-vectors": dict(id="fNk_zzaMoSs", title="Vectors | Chapter 1, Essence of linear algebra", channel="3Blue1Brown", stage="foundations", kind="Explainer"),
    "statquest-gd": dict(id="sDv4f4s2SB8", title="Gradient Descent, Step-by-Step", channel="StatQuest with Josh Starmer", stage="foundations", kind="Explainer"),
    # Machine learning
    "cs229-l1": dict(id="jGwO_UgTS7I", title="Stanford CS229: Machine Learning Lecture 1 - Andrew Ng (Autumn 2018)", channel="Stanford Online", stage="ml", kind="Lecture"),
    # Deep learning
    "3b1b-nn": dict(id="aircAruvnKk", title="But what is a neural network? | Deep learning chapter 1", channel="3Blue1Brown", stage="dl", kind="Explainer"),
    "3b1b-gd": dict(id="IHZwWFHWa-w", title="Gradient descent, how neural networks learn | Deep Learning Chapter 2", channel="3Blue1Brown", stage="dl", kind="Explainer"),
    "3b1b-bp": dict(id="Ilg3gGewQ5U", title="Backpropagation, intuitively | Deep Learning Chapter 3", channel="3Blue1Brown", stage="dl", kind="Explainer"),
    "micrograd": dict(id="VMj-3S1tku0", title="The spelled-out intro to neural networks and backpropagation: building micrograd", channel="Andrej Karpathy", stage="dl", kind="Build along"),
    "makemore": dict(id="PaCmpygFfXo", title="The spelled-out intro to language modeling: building makemore", channel="Andrej Karpathy", stage="dl", kind="Build along"),
    "pytorch-fcc": dict(id="V_xro1bcAuA", title="PyTorch for Deep Learning & Machine Learning – Full Course", channel="freeCodeCamp.org", stage="dl", kind="Course"),
    "mit-6s191": dict(id="ErnWZxJovaM", title="MIT Introduction to Deep Learning (2024) | 6.S191", channel="Alexander Amini", stage="dl", kind="Lecture"),
    # Transformers and LLMs
    "3b1b-transformers": dict(id="wjZofJX0v4M", title="Transformers, the tech behind LLMs | Deep Learning Chapter 5", channel="3Blue1Brown", stage="llm", kind="Explainer"),
    "3b1b-attention": dict(id="eMlx5fFNoYc", title="Attention in transformers, step-by-step | Deep Learning Chapter 6", channel="3Blue1Brown", stage="llm", kind="Explainer"),
    "karpathy-intro-llm": dict(id="zjkBMFhNj_g", title="[1hr Talk] Intro to Large Language Models", channel="Andrej Karpathy", stage="llm", kind="Talk"),
    "karpathy-deep-dive": dict(id="7xTGNNLPyMI", title="Deep Dive into LLMs like ChatGPT", channel="Andrej Karpathy", stage="llm", kind="Lecture"),
    "karpathy-gpt": dict(id="kCc8FmEb1nY", title="Let's build GPT: from scratch, in code, spelled out.", channel="Andrej Karpathy", stage="llm", kind="Build along"),
    "karpathy-tokenizer": dict(id="zduSFxRajkE", title="Let's build the GPT Tokenizer", channel="Andrej Karpathy", stage="llm", kind="Build along"),
    "karpathy-gpt2": dict(id="l8pRSuU81PU", title="Let's reproduce GPT-2 (124M)", channel="Andrej Karpathy", stage="llm", kind="Build along"),
    "state-of-gpt": dict(id="bZQun8Y4L2A", title="State of GPT | BRK216HFS", channel="Microsoft Developer", stage="llm", kind="Talk"),
    # Building with LLMs
    "anthropic-prompting": dict(id="T9aRN5JkmL8", title="AI prompt engineering: A deep dive", channel="Anthropic", stage="apps", kind="Discussion"),
    "fireship-vectordb": dict(id="klTvEwg3oJ4", title="Vector databases are so hot right now. WTF are they?", channel="Fireship", stage="apps", kind="Explainer"),
    "rag-fcc": dict(id="sVcwVQRHIc8", title="Learn RAG From Scratch – Python AI Tutorial from a LangChain Engineer", channel="freeCodeCamp.org", stage="apps", kind="Course"),
    # Agents
    "ng-agentic": dict(id="sal78ACtGTc", title="What's next for AI agentic workflows ft. Andrew Ng of AI Fund", channel="Sequoia Capital", stage="agents", kind="Talk"),
    "anthropic-agents": dict(id="LP5OCa20Zpg", title="Tips for building AI agents", channel="Anthropic", stage="agents", kind="Discussion"),
    "mcp-talebi": dict(id="N3vHJcHBS-w", title="Model Context Protocol (MCP) Explained in 20 Minutes", channel="Shaw Talebi", stage="agents", kind="Explainer"),
    # Adapting models
    "finetune-talebi": dict(id="eC6Hd1hFvos", title="Fine-tuning Large Language Models (LLMs) | w/ Example Code", channel="Shaw Talebi", stage="adapt", kind="Tutorial"),
    "lora-coffee": dict(id="KEv-F5UkhxU", title="What is LoRA? Low-Rank Adaptation for finetuning LLMs EXPLAINED", channel="AI Coffee Break with Letitia", stage="adapt", kind="Explainer"),
    "evals-hamel": dict(id="eLXF0VojuSs", title="How to Construct Domain Specific LLM Evaluation Systems: Hamel Husain and Emil Sedgh", channel="AI Engineer", stage="adapt", kind="Talk"),
    # Shipping
    "fastapi-fcc": dict(id="tLKKmouUams", title="FastAPI Course for Beginners", channel="freeCodeCamp.org", stage="ship", kind="Course"),
    "docker-nana": dict(id="3c-iBn73dDE", title="Docker Tutorial for Beginners [FULL COURSE in 3 Hours]", channel="TechWorld with Nana", stage="ship", kind="Course"),
    "mlops-fcc": dict(id="-dJPoLm_gtE", title="MLOps Course – Build Machine Learning Production Grade Projects", channel="freeCodeCamp.org", stage="ship", kind="Course"),
    "karpathy-software": dict(id="LCEmiRjPEtQ", title="Andrej Karpathy: Software Is Changing (Again)", channel="Y Combinator", stage="ship", kind="Talk"),
}
