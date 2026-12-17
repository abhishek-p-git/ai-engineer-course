"""Videos for the applied AI engineer track, chosen by the site owner.

Each entry was checked on 17 Dec 2026 (title and channel). Entries with
`list` are YouTube playlists; `count` is the number of videos in them then.
"""

VIDEOS = {
    # Software foundations
    "fastapi-cac": dict(id="foGklduxhM0", title="FastAPI crash course in Hindi", channel="Chai aur Code", stage="builder", kind="Crash course"),
    # Prompting and structured output
    "langchain-campusx": dict(list="PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0", count=21, title="Generative AI using LangChain", channel="CampusX", stage="prompting", kind="Playlist"),
    # Search and RAG
    "rag-campusx": dict(list="PLKnIA16_Rmva0dRLWEHLznSHKbFD_RJfX", count=10, title="RAG Playlist", channel="CampusX", stage="retrieval", kind="Playlist"),
    # Tools and agents
    "mcp-piyush": dict(id="vYelTr1uQmA", title="MCP Servers - Next Big Thing in AI", channel="Piyush Garg", stage="agents", kind="Explainer"),
    "a2a-mcp-krish": dict(id="56BXHCkngss", title="All You Need To Know About Google Agent2Agent Protocol- A2A Vs MCP", channel="Krish Naik", stage="agents", kind="Explainer"),
    "langgraph-campusx": dict(list="PLKnIA16_RmvYsvB8qkUQuJmJNuiCUJFPL", count=28, title="Agentic AI using LangGraph", channel="CampusX", stage="agents", kind="Playlist"),
    "adk-mayank": dict(id="OZKrZXH79nk", title="Google ADK Crash Course: Build AI Agents Step-by-Step (From Scratch)", channel="Mayank Aggarwal", stage="agents", kind="Crash course"),
    # Shipping to production
    "bedrock-krish": dict(id="2maPaQutcWs", title="Generative AI In AWS-AWS Bedrock Crash Course", channel="Krish Naik", stage="ship", kind="Crash course"),
}
