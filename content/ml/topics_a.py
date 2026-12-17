"""Topic notes, part one. Inline markup: `code` and **bold**.

Block types inside a section:
  "plain string"            -> paragraph
  ("ul", [items])           -> bullet list
  ("ol", [items])           -> numbered list (only for real sequences)
  ("code", "python", text)  -> code block
  ("tip", text)             -> highlighted note
"""

TOPICS_A = [
    dict(
        slug="python", title="Python for AI engineering", stage="foundations", hours=20,
        summary="The language almost every AI library speaks. Learn it well enough that it stops being the hard part.",
        why="Model APIs, data tools, training frameworks and serving stacks are all Python-first. Fluency here makes every later stage faster.",
        sections=[
            ("The core you actually need", [
                "You don't need every corner of Python. You need to read and write everyday code without looking things up.",
                ("ul", [
                    "Built-in types: `list`, `dict`, `set`, `tuple` and when each one fits",
                    "Functions with default and keyword arguments, plus `*args` and `**kwargs`",
                    "Comprehensions and generators for transforming data",
                    "Classes and `dataclasses` for holding structured state",
                    "Exceptions, context managers (`with`) and type hints",
                ]),
            ]),
            ("Project hygiene", [
                "Real projects live in virtual environments with pinned dependencies. Keep secrets like API keys in environment variables, never in code.",
                ("code", "bash", "python -m venv .venv\nsource .venv/bin/activate\npip install numpy pandas\npip freeze > requirements.txt"),
            ]),
            ("NumPy and pandas", [
                "NumPy gives you fast arrays and vectorised maths. pandas gives you labelled tables. Prefer whole-array operations over Python loops; they are often 100 times faster.",
                ("code", "python", "import numpy as np\nimport pandas as pd\n\nx = np.random.randn(1000, 3)\nprint(x.mean(axis=0))          # column means, no loop\n\ndf = pd.read_csv(\"reviews.csv\")\ndf = df.dropna(subset=[\"text\"])\ndf[\"length\"] = df[\"text\"].str.len()\nprint(df.groupby(\"rating\")[\"length\"].mean())"),
            ]),
            ("Async, briefly", [
                "LLM apps spend most of their time waiting on the network. `asyncio` lets one process wait on many requests at once, which matters when you call a model for hundreds of documents.",
                ("tip", "Learn `async`/`await` once you are comfortable with functions. You will meet it again in FastAPI and in batch LLM calls."),
            ]),
        ],
        pitfalls=[
            "Using mutable default arguments like `def f(x=[])`.",
            "Looping over DataFrame rows instead of using vectorised columns.",
            "Installing packages globally, then losing track of versions.",
        ],
        checks=[
            "Write a small CLI tool with functions, a class and tests.",
            "Load, clean and summarise a CSV with pandas in under 20 lines.",
            "Explain the difference between a list and a generator.",
        ],
        videos=["py-fcc"],
        questions=[
            ("What is the difference between a list and a tuple?", "Lists are mutable and tuples are immutable. Tuples can be dictionary keys and signal fixed-size records; lists suit collections that grow or change.", "Easy"),
            ("What does the GIL mean for AI workloads?", "The Global Interpreter Lock lets only one thread run Python bytecode at a time. It rarely hurts AI work: NumPy and PyTorch release it inside C/CUDA code, and network-bound LLM calls are best handled with asyncio or threads anyway. CPU-heavy pure-Python work needs multiprocessing.", "Medium"),
            ("When would you use a generator?", "When you process a stream or large dataset and don't need everything in memory at once, such as reading a big file line by line or yielding batches for training.", "Easy"),
            ("Why is vectorised NumPy code faster than a Python loop?", "The work runs in optimised C over contiguous memory, often with SIMD instructions, instead of paying Python's per-element interpreter overhead.", "Medium"),
            ("How would you call an LLM API for 10,000 documents efficiently?", "Use async requests with a concurrency limit (a semaphore), retry with exponential backoff on rate limits, batch where the API supports it, cache results by input hash, and write progress to disk so a crash doesn't lose work.", "Hard"),
        ],
    ),
    dict(
        slug="math", title="Maths for machine learning", stage="foundations", hours=24,
        summary="Just enough linear algebra, probability and calculus to understand why models work.",
        why="You will not derive proofs at work, but you will read papers, debug training and explain trade-offs. Those all lean on a handful of maths ideas.",
        sections=[
            ("Linear algebra", [
                "A model is mostly matrix multiplication. An embedding is a vector. Similarity is a dot product. Those three facts carry you a long way.",
                ("ul", [
                    "Vectors, matrices and their shapes",
                    "Dot product and cosine similarity",
                    "Matrix multiplication as a transformation",
                    "Rank, and why low-rank matrices are cheap (this powers LoRA later)",
                ]),
                ("code", "python", "import numpy as np\na, b = np.array([1, 2, 3]), np.array([2, 0, 1])\ncos = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))\nprint(round(cos, 3))"),
            ]),
            ("Probability and statistics", [
                "Language models predict a probability distribution over the next token. Evaluating any model means reasoning about samples, variance and confidence.",
                ("ul", [
                    "Random variables, expectation and variance",
                    "Common distributions: Bernoulli, categorical, Gaussian",
                    "Conditional probability and Bayes' rule",
                    "Softmax turns scores into probabilities",
                    "Sampling noise: why a 2% gain on 50 examples means little",
                ]),
            ]),
            ("Calculus", [
                "Training means nudging parameters to reduce a loss. The gradient tells you which way is downhill, and the chain rule lets you compute it through many layers.",
                ("tip", "If you can compute the derivative of `(wx + b - y)^2` with respect to `w`, you understand the heart of gradient descent."),
            ]),
        ],
        pitfalls=[
            "Trying to finish a whole maths textbook before writing any model code.",
            "Confusing cosine similarity with Euclidean distance on unnormalised vectors.",
            "Reading small benchmark differences as real improvements.",
        ],
        checks=[
            "Compute cosine similarity by hand for two short vectors.",
            "Explain what softmax does and why it uses exponentials.",
            "Walk through one step of gradient descent on a line fit.",
        ],
        videos=["linalg-vectors", "statquest-gd"],
        questions=[
            ("What is cosine similarity and why is it used for embeddings?", "It is the cosine of the angle between two vectors: their dot product divided by the product of their lengths. It compares direction and ignores magnitude, which suits embeddings where meaning is encoded in direction.", "Easy"),
            ("Why does softmax use exponentials?", "Exponentials make every score positive and amplify differences, so the largest logits get most of the probability mass. The outputs sum to one and the function is smooth and differentiable.", "Medium"),
            ("Explain the chain rule's role in training neural networks.", "The loss depends on parameters through a chain of layers. The chain rule multiplies local derivatives along that chain, which is exactly what backpropagation computes efficiently from the output back to the inputs.", "Medium"),
            ("What is overfitting in statistical terms?", "The model captures noise specific to the training sample, so it has low training error but high variance and poor generalisation to new samples from the same distribution.", "Easy"),
            ("You see a 1.5 point accuracy gain on a 100-example eval. Is it real?", "Probably not on its own. With 100 examples, each item is a full point and the standard error of accuracy is roughly 4 to 5 points. Use a larger eval set, repeat runs, or a paired significance test before trusting it.", "Hard"),
        ],
    ),
    dict(
        slug="ml-fundamentals", title="Machine learning fundamentals", stage="ml", hours=30,
        summary="How models learn from data, how to measure them, and how to avoid fooling yourself.",
        why="LLM work still runs on classic ML thinking: data splits, metrics, baselines and overfitting. Interviewers check this first.",
        sections=[
            ("The learning setup", [
                "Supervised learning maps inputs to known labels. Unsupervised learning finds structure without labels. Most production systems mix both.",
                ("ul", [
                    "**Regression** predicts a number, like a price.",
                    "**Classification** predicts a category, like spam or not spam.",
                    "**Clustering** groups similar items without labels.",
                ]),
            ]),
            ("Splitting data honestly", [
                "Train on one set, tune on a validation set, and touch the test set once at the end. Leakage, where test information sneaks into training, is the most common way teams fool themselves.",
                ("code", "python", "from sklearn.model_selection import train_test_split\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import LogisticRegression\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.2, stratify=y, random_state=42)\n\nmodel = make_pipeline(StandardScaler(), LogisticRegression())\nmodel.fit(X_train, y_train)\nprint(model.score(X_test, y_test))"),
                ("tip", "Fit scalers and encoders inside a pipeline so they only ever see training data."),
            ]),
            ("Choosing a metric", [
                "Accuracy hides problems when classes are imbalanced. Pick the metric that matches the cost of mistakes.",
                ("ul", [
                    "**Precision**: of the items you flagged, how many were right.",
                    "**Recall**: of the true items, how many you found.",
                    "**F1**: the balance of the two.",
                    "**ROC-AUC**: ranking quality across thresholds.",
                ]),
            ]),
            ("Bias, variance and regularisation", [
                "Underfitting means the model is too simple (high bias). Overfitting means it memorises noise (high variance). Regularisation, more data and simpler features pull an overfit model back.",
            ]),
            ("Strong baselines", [
                "Gradient-boosted trees such as XGBoost and LightGBM are hard to beat on tabular data. Always compare a fancy model with a simple baseline before shipping it.",
            ]),
        ],
        pitfalls=[
            "Reporting accuracy on a 95/5 imbalanced dataset.",
            "Tuning hyperparameters on the test set.",
            "Shuffling time-series data before splitting.",
        ],
        checks=[
            "Explain precision vs recall with a real example.",
            "Spot data leakage in a pipeline.",
            "Beat a dummy baseline with a properly validated model.",
        ],
        videos=["cs229-l1"],
        questions=[
            ("Explain the bias-variance trade-off.", "Error from a model splits into bias (wrong assumptions, underfitting), variance (sensitivity to the training sample, overfitting) and irreducible noise. More flexible models lower bias but raise variance; regularisation and more data help manage the balance.", "Medium"),
            ("When would you prefer recall over precision?", "When missing a positive is costly, such as cancer screening or fraud detection, where a human can review false alarms cheaply but a missed case is expensive.", "Easy"),
            ("What is data leakage? Give an example.", "Leakage is when training uses information that wouldn't be available at prediction time. Example: scaling features using statistics from the full dataset including the test set, or including a 'refund issued' column when predicting fraud.", "Medium"),
            ("How does L1 differ from L2 regularisation?", "L1 adds the absolute value of weights to the loss and pushes many weights to exactly zero, giving sparse models. L2 adds squared weights and shrinks all weights smoothly without zeroing them.", "Medium"),
            ("Why might gradient boosting beat a neural network on tabular data?", "Trees handle mixed feature types, missing values and non-smooth interactions well with little tuning, and they are data-efficient. Neural nets need more data and careful preprocessing to match them on small to medium tables.", "Hard"),
            ("How do you handle class imbalance?", "Choose suitable metrics (PR-AUC, F1), use stratified splits, try class weights or resampling, and tune the decision threshold for the business cost of errors.", "Medium"),
        ],
    ),
    dict(
        slug="deep-learning", title="Deep learning", stage="dl", hours=32,
        summary="Neural networks from a single neuron to a full PyTorch training loop.",
        why="Transformers are deep networks. Knowing how gradients flow, why training diverges and what each layer does lets you reason about LLMs instead of guessing.",
        sections=[
            ("From neuron to network", [
                "A neuron computes a weighted sum plus a bias, then applies a non-linear activation. Stack layers of them and the network can approximate very complex functions.",
                ("ul", [
                    "**ReLU** and **GELU** are common activations in modern nets.",
                    "Without non-linearities, a deep network collapses into one linear map.",
                ]),
            ]),
            ("How learning works", [
                ("ol", [
                    "Run a forward pass to get predictions.",
                    "Compute a loss, such as cross-entropy for classification.",
                    "Backpropagate to get the gradient of the loss for every weight.",
                    "Update weights with an optimiser such as SGD or AdamW.",
                ]),
            ]),
            ("A PyTorch training loop", [
                ("code", "python", "import torch, torch.nn as nn\n\nmodel = nn.Sequential(nn.Linear(784, 128), nn.ReLU(), nn.Linear(128, 10))\nopt = torch.optim.AdamW(model.parameters(), lr=3e-4)\nloss_fn = nn.CrossEntropyLoss()\n\nfor xb, yb in train_loader:\n    logits = model(xb)\n    loss = loss_fn(logits, yb)\n    opt.zero_grad()\n    loss.backward()\n    opt.step()"),
                ("tip", "First make the model overfit one small batch. If it can't, there is a bug before there is a tuning problem."),
            ]),
            ("Keeping training stable", [
                ("ul", [
                    "Learning-rate warm-up and decay schedules",
                    "Normalisation layers (BatchNorm, LayerNorm)",
                    "Dropout and weight decay against overfitting",
                    "Sensible weight initialisation and gradient clipping",
                ]),
            ]),
            ("Architectures at a glance", [
                "CNNs share weights across space and suit images. RNNs process sequences step by step but struggle with long-range memory. Transformers replaced RNNs for language because attention connects any two positions directly and trains in parallel.",
            ]),
        ],
        pitfalls=[
            "Forgetting `opt.zero_grad()`, so gradients accumulate.",
            "Leaving the model in training mode during evaluation.",
            "Using a learning rate that is far too high and blaming the architecture.",
        ],
        checks=[
            "Implement backprop for a two-layer net by hand.",
            "Write a training loop with validation and early stopping.",
            "Explain why LayerNorm suits transformers.",
        ],
        videos=["3b1b-nn", "3b1b-gd", "3b1b-bp", "micrograd", "pytorch-fcc", "mit-6s191", "makemore"],
        questions=[
            ("What is the vanishing gradient problem?", "In deep or recurrent networks, gradients multiplied through many layers can shrink towards zero, so early layers barely learn. ReLU-family activations, residual connections, normalisation and good initialisation reduce it.", "Medium"),
            ("Why do we need non-linear activation functions?", "Composing linear layers gives another linear layer, so the network could only learn linear functions. Non-linearities let it represent complex decision boundaries.", "Easy"),
            ("Compare SGD and Adam.", "SGD uses one global learning rate, optionally with momentum. Adam keeps running averages of gradients and squared gradients for per-parameter adaptive steps, which usually converges faster with less tuning. AdamW decouples weight decay and is the default for transformers.", "Medium"),
            ("What do residual connections do?", "They add a layer's input to its output, giving gradients a direct path backwards and letting the layer learn a small correction. This makes very deep networks trainable.", "Medium"),
            ("Your training loss is NaN after a few steps. How do you debug it?", "Lower the learning rate, add gradient clipping, check inputs for NaNs or extreme values, look for log of zero or division by zero in the loss, check mixed-precision scaling, and overfit a single batch to isolate the bug.", "Hard"),
            ("What is the difference between BatchNorm and LayerNorm?", "BatchNorm normalises each feature across the batch, so it depends on batch size and behaves differently at inference. LayerNorm normalises across features within each example, which works for any batch size and suits sequence models.", "Medium"),
        ],
    ),
    dict(
        slug="transformers", title="Transformers and attention", stage="llm", hours=16,
        summary="The architecture behind every modern language model, explained one block at a time.",
        why="If you can draw a transformer block and explain attention, you can reason about context limits, costs and most model behaviour you will meet.",
        sections=[
            ("Tokens and embeddings", [
                "Text is split into tokens, usually sub-word pieces from byte-pair encoding. Each token id maps to a learned embedding vector. Position information is added so the model knows word order.",
            ]),
            ("Self-attention", [
                "Each token makes a query, a key and a value. A token's query is compared with every key to decide how much to read from each value. The result mixes in context from the whole sequence.",
                ("code", "python", "import torch, math\n\ndef attention(q, k, v, mask=None):\n    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))\n    if mask is not None:\n        scores = scores.masked_fill(mask == 0, float(\"-inf\"))\n    weights = scores.softmax(dim=-1)\n    return weights @ v"),
                ("tip", "Dividing by the square root of the key size keeps the scores from growing with dimension, which would push softmax into saturated, tiny-gradient regions."),
            ]),
            ("The transformer block", [
                ("ul", [
                    "Multi-head attention runs several attentions in parallel, each free to focus on different patterns.",
                    "A feed-forward network then processes each position independently.",
                    "Residual connections and LayerNorm wrap both parts.",
                    "Decoder-only models (GPT-style) use a causal mask so tokens only see the past.",
                ]),
            ]),
            ("Why it scales", [
                "Attention connects any two positions in one step and runs in parallel on GPUs. The cost is quadratic in sequence length, which is why long contexts are expensive and why tricks like KV caching and efficient attention kernels matter.",
            ]),
        ],
        pitfalls=[
            "Thinking a model reads words; it reads tokens, which explains odd spelling and counting errors.",
            "Forgetting the causal mask when building a decoder.",
            "Assuming a bigger context window is free.",
        ],
        checks=[
            "Draw a decoder block from memory and label each part.",
            "Implement scaled dot-product attention.",
            "Explain why attention cost grows quadratically.",
        ],
        videos=["3b1b-transformers", "3b1b-attention", "karpathy-gpt", "karpathy-tokenizer"],
        questions=[
            ("Explain self-attention in simple terms.", "Every token asks a question (query), advertises what it contains (key) and offers information (value). Comparing queries to keys gives weights, and each token's new representation is the weighted mix of values from the tokens it found relevant.", "Easy"),
            ("Why scale attention scores by the square root of d_k?", "Dot products grow with vector size, so unscaled scores become large and softmax saturates, giving near one-hot weights and vanishing gradients. Scaling keeps the variance stable.", "Medium"),
            ("What is the purpose of multi-head attention?", "Several smaller attention heads can each learn different relationships, such as syntax, coreference or position, and their outputs are combined. It is more expressive than one large head at similar cost.", "Medium"),
            ("Encoder-only vs decoder-only vs encoder-decoder?", "Encoder-only models like BERT see the whole input and suit classification and embeddings. Decoder-only models like GPT generate left to right with a causal mask. Encoder-decoder models like T5 encode an input and decode an output, suiting translation and summarisation.", "Medium"),
            ("What is the KV cache and why does it matter?", "During generation, keys and values for past tokens don't change, so they are stored instead of recomputed. This makes each new token much cheaper but uses memory that grows with context length and batch size.", "Hard"),
            ("How do transformers know token order?", "Attention itself is order-agnostic, so position is injected with positional encodings: fixed sinusoids, learned position embeddings, or rotary embeddings (RoPE) that rotate queries and keys by position.", "Medium"),
        ],
    ),
    dict(
        slug="llms", title="Large language models", stage="llm", hours=14,
        summary="How LLMs are trained, how they generate text, and what that means for the products you build.",
        why="Choosing a model, setting sampling parameters and predicting cost and failure modes all depend on knowing how these models were made.",
        sections=[
            ("How an LLM is made", [
                ("ol", [
                    "**Pre-training**: predict the next token over a huge text corpus. This builds knowledge and fluency.",
                    "**Supervised fine-tuning**: train on example conversations to follow instructions.",
                    "**Preference tuning**: RLHF or similar methods push the model towards answers people prefer and away from harmful ones.",
                ]),
            ]),
            ("How generation works", [
                "The model outputs a probability for every token in its vocabulary. A sampler picks one, appends it, and repeats.",
                ("ul", [
                    "**Temperature** sharpens or flattens the distribution. Low for facts and code, higher for ideas.",
                    "**Top-p** samples only from the smallest set of tokens whose probability adds up to p.",
                    "**Max tokens** caps the output length and your cost.",
                    "**Stop sequences** end generation at a marker.",
                ]),
            ]),
            ("Context, cost and latency", [
                "Everything the model sees counts towards the context window: system prompt, history, retrieved documents and output. Pricing is per token, input and output priced separately. Time to first token and tokens per second shape how fast your product feels.",
                ("tip", "Put stable instructions first and changing content last so providers' prompt caching can reuse the shared prefix."),
            ]),
            ("Known failure modes", [
                ("ul", [
                    "Hallucination: fluent but false statements, especially about niche facts.",
                    "Knowledge cut-off: no awareness of recent events without retrieval.",
                    "Sensitivity to phrasing and to the order of examples.",
                    "Weakness at exact counting and character-level tasks because of tokenisation.",
                ]),
            ]),
            ("Choosing a model", [
                "Weigh quality on your own task, latency, cost, context length, data and privacy needs, and whether you need open weights for self-hosting. Start with a strong hosted model to prove value, then optimise.",
            ]),
        ],
        pitfalls=[
            "Using a high temperature for extraction or code tasks.",
            "Ignoring output tokens when estimating cost.",
            "Choosing a model from leaderboards instead of your own eval set.",
        ],
        checks=[
            "Explain pre-training vs instruction tuning vs RLHF.",
            "Estimate the monthly cost of a feature from token counts.",
            "Pick sampling settings for three different tasks and justify them.",
        ],
        videos=["karpathy-intro-llm", "karpathy-deep-dive", "state-of-gpt", "karpathy-gpt2"],
        questions=[
            ("What is RLHF and why is it used?", "Reinforcement learning from human feedback trains a reward model on human preference comparisons, then optimises the language model to score well on it. It makes outputs more helpful and safer than next-token training alone.", "Medium"),
            ("How does temperature affect output?", "It divides the logits before softmax. Below 1 the distribution sharpens and output becomes more deterministic; above 1 it flattens and output becomes more varied and more error-prone.", "Easy"),
            ("Why do LLMs hallucinate?", "They are trained to produce likely text, not verified truth. When knowledge is missing or weak, the most fluent continuation can still be wrong. Retrieval, citations, constrained output and evals reduce it.", "Medium"),
            ("What determines inference cost for an LLM feature?", "Input and output token counts multiplied by per-token prices, the number of calls per user action, retries, and model size. Caching, shorter prompts, smaller models for easy steps and batching all cut it.", "Medium"),
            ("Open-weight vs hosted API models: how do you choose?", "Hosted APIs give top quality and zero infrastructure. Open weights give control, data residency, customisation and possibly lower cost at high volume, but need GPU ops skills. Decide on quality on your eval set, privacy needs, volume and team capacity.", "Hard"),
        ],
    ),
    dict(
        slug="prompting", title="Prompt engineering", stage="apps", hours=10,
        summary="Writing instructions that make models reliable, not just impressive in a demo.",
        why="Prompts are the cheapest lever you have. Good prompting often closes most of the gap before you reach for RAG or fine-tuning.",
        sections=[
            ("Write like a clear brief", [
                "Treat the model like a capable new colleague with no context. Say who the output is for, what good looks like, and what to avoid.",
                ("ul", [
                    "Put the role and rules in the system prompt.",
                    "Separate instructions from data with clear tags or delimiters.",
                    "Show two or three examples of the exact output you want.",
                    "Ask for the format you will parse, such as JSON matching a schema.",
                ]),
            ]),
            ("A reliable template", [
                ("code", "text", "You review customer emails for a support team.\n\nClassify the email in <email> into one of: billing, bug, feature, other.\nReturn JSON: {\"category\": ..., \"urgency\": 1-3, \"summary\": \"one sentence\"}.\nIf the email is not in English, still answer in English.\n\n<email>\n{email_text}\n</email>"),
            ]),
            ("Let the model think", [
                "For multi-step problems, asking the model to reason before answering improves accuracy. Many current models have a built-in reasoning mode; use it for hard tasks and skip it for simple ones to save latency.",
            ]),
            ("Structured output", [
                "Most providers can constrain output to a JSON schema. Use it instead of hoping the text parses, and validate it anyway with a library such as Pydantic.",
            ]),
            ("Treat prompts as code", [
                "Version prompts, test them against an eval set, and change one thing at a time. A prompt that works on three examples can fail on the fourth.",
                ("tip", "Keep a file of real inputs that broke your prompt. It becomes your first eval set."),
            ]),
        ],
        pitfalls=[
            "Vague instructions like 'make it better'.",
            "Mixing untrusted user text into instructions without delimiters.",
            "Tweaking prompts by feel with no test set.",
        ],
        checks=[
            "Turn a vague request into a prompt with a role, rules, examples and a schema.",
            "Measure a prompt change on 30 or more examples.",
            "Explain few-shot vs zero-shot prompting.",
        ],
        videos=["anthropic-prompting"],
        questions=[
            ("What is few-shot prompting and when does it help?", "Including a few input-output examples in the prompt. It helps when the format or style is hard to describe in words, or when the task has subtle labelling rules.", "Easy"),
            ("How do you get reliable JSON from an LLM?", "Use the provider's structured-output or tool-calling feature with a schema, give an example, keep temperature low, validate with a schema library and retry with the validation error when it fails.", "Medium"),
            ("What is prompt injection and how do you defend against it?", "Untrusted content, like a web page or email, contains instructions the model follows. Defences: separate and label untrusted data, limit the tools and permissions available, require human approval for risky actions, filter outputs, and never rely on the prompt alone for security.", "Hard"),
            ("Chain-of-thought: what is it and what does it cost?", "Asking the model to reason step by step before answering. It improves accuracy on multi-step problems but adds output tokens, latency and cost, so it should be used selectively.", "Medium"),
            ("How do you evaluate a prompt change?", "Run old and new prompts on the same representative eval set, compare with clear metrics or a rubric, check regressions per category, and only ship when the gain holds across runs.", "Medium"),
        ],
    ),
]
