# import re
# from typing import TypedDict, Dict, Any

# from langgraph.graph import StateGraph, END
# from langgraph.checkpoint.memory import MemorySaver

# from .agents import AGENTS
# from .a2a import handoff
# from .quality import limit_hashtags

# def normalize(text: str) -> str:
#     return re.sub(r"\s+", " ", text.strip().lower())

# class GraphState(TypedDict, total=False):
#     query: str
#     route: str
#     route_rationale: str
#     research: str
#     strategy: str
#     final_artifacts: list

# def node_route_logic(state: GraphState) -> GraphState:
#     query = normalize(state["query"])

#     if query.startswith("research "):
#         route = "research"
#         rationale = "explicit research intent"

#     elif query.startswith(("write ", "create ", "generate ", "draft ")):
#         if re.search(r"\blinkedin post\b", query):
#             route = "linkedin"
#             rationale = "explicit linkedin post intent"
#         elif re.search(r"\b(image|poster|banner|visual|infographic)\b", query):
#             route = "image"
#             rationale = "explicit image generation intent"
#         else:
#             route = "blog"
#             rationale = "explicit content generation default → blog"

#     elif re.search(r"\blinkedin post\b", query):
#         route = "linkedin"
#         rationale = "channel keyword linkedin post"

#     elif re.search(r"\b(image|poster|banner|visual|infographic)\b", query):
#         route = "image"
#         rationale = "channel keyword image"

#     elif re.search(r"\b(blog|seo)\b", query):
#         route = "blog"
#         rationale = "blog/seo keyword"

#     else:
#         route = "research"
#         rationale = "default fallback"

#     return {**state, "route": route, "route_rationale": rationale}

# def node_research_logic(state: GraphState) -> GraphState:
#     out = AGENTS["research_agent"].run(
#         handoff("orchestrator", "research_agent", "research", {"query": state["query"]})
#     )
#     return {**state, "research": out.artifacts[0].content}

# def node_strategy_logic(state: GraphState) -> GraphState:
#     out = AGENTS["content_strategist"].run(
#         handoff("orchestrator", "content_strategist", "strategy", {"query": state["query"], "research": state.get("research", "")})
#     )
#     return {**state, "strategy": out.artifacts[0].content}

# def node_blog_logic(state: GraphState) -> GraphState:
#     out = AGENTS["blog_writer"].run(
#         handoff("orchestrator", "blog_writer", "blog", {"query": state["query"], "research": state.get("research", ""), "strategy": state.get("strategy", "")})
#     )
#     return {**state, "final_artifacts": out.artifacts}

# def node_linkedin_logic(state: GraphState) -> GraphState:
#     out = AGENTS["linkedin_writer"].run(
#         handoff("orchestrator", "linkedin_writer", "linkedin", {"query": state["query"], "research": state.get("research", ""), "strategy": state.get("strategy", "")})
#     )

#     # Enforce hashtag limits (8-12)
#     content = out.artifacts[0].content
#     content = limit_hashtags(content, 8, 12)
#     out.artifacts[0].content = content

#     return {**state, "final_artifacts": out.artifacts}

# def node_image_logic(state: GraphState) -> GraphState:
#     out = AGENTS["image_generator"].run(
#         handoff("orchestrator", "image_generator", "image", {"query": state["query"], "strategy": state.get("strategy", "")})
#     )
#     return {**state, "final_artifacts": out.artifacts}

# def after_strategy(state: GraphState) -> str:
#     route = state.get("route", "research")
#     if route == "blog":
#         return "blog_node"
#     if route == "linkedin":
#         return "linkedin_node"
#     if route == "image":
#         return "image_node"
#     return END

# def build_app():
#     graph = StateGraph(GraphState)

#     graph.add_node("route_node", node_route_logic)
#     graph.add_node("research_node", node_research_logic)
#     graph.add_node("strategy_node", node_strategy_logic)
#     graph.add_node("blog_node", node_blog_logic)
#     graph.add_node("linkedin_node", node_linkedin_logic)
#     graph.add_node("image_node", node_image_logic)

#     graph.set_entry_point("route_node")
#     graph.add_edge("route_node", "research_node")
#     graph.add_edge("research_node", "strategy_node")

#     graph.add_conditional_edges(
#         "strategy_node",
#         after_strategy,
#         {"blog_node": "blog_node", "linkedin_node": "linkedin_node", "image_node": "image_node", END: END},
#     )

#     graph.add_edge("blog_node", END)
#     graph.add_edge("linkedin_node", END)
#     graph.add_edge("image_node", END)

#     app = graph.compile(checkpointer=MemorySaver())
#     return app

import re
from typing import TypedDict

from langgraph.graph import StateGraph, END

from .agents import AGENTS
from .a2a import handoff
from .quality import limit_hashtags


# --------------------------------------------------
# Utility
# --------------------------------------------------

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


# --------------------------------------------------
# Graph State Definition
# --------------------------------------------------

class GraphState(TypedDict, total=False):
    query: str
    route: str
    route_rationale: str
    research: str
    strategy: str
    final_artifacts: list


# --------------------------------------------------
# Routing Node
# --------------------------------------------------

def node_route_logic(state: GraphState) -> GraphState:
    query = normalize(state["query"])

    if query.startswith("research "):
        route = "research"
        rationale = "explicit research intent"

    elif query.startswith(("write ", "create ", "generate ", "draft ")):
        if re.search(r"\blinkedin post\b", query):
            route = "linkedin"
            rationale = "explicit linkedin post intent"
        elif re.search(r"\b(image|poster|banner|visual|infographic)\b", query):
            route = "image"
            rationale = "explicit image generation intent"
        else:
            route = "blog"
            rationale = "explicit content generation default → blog"

    elif re.search(r"\blinkedin post\b", query):
        route = "linkedin"
        rationale = "channel keyword linkedin post"

    elif re.search(r"\b(image|poster|banner|visual|infographic)\b", query):
        route = "image"
        rationale = "channel keyword image"

    elif re.search(r"\b(blog|seo)\b", query):
        route = "blog"
        rationale = "blog/seo keyword"

    else:
        route = "research"
        rationale = "default fallback"

    return {**state, "route": route, "route_rationale": rationale}


# --------------------------------------------------
# Research Node
# --------------------------------------------------

def node_research_logic(state: GraphState) -> GraphState:
    out = AGENTS["research_agent"].run(
        handoff("orchestrator", "research_agent", "research", {"query": state["query"]})
    )
    return {**state, "research": out.artifacts[0].content}


# --------------------------------------------------
# Strategy Node
# --------------------------------------------------

def node_strategy_logic(state: GraphState) -> GraphState:
    out = AGENTS["content_strategist"].run(
        handoff(
            "orchestrator",
            "content_strategist",
            "strategy",
            {
                "query": state["query"],
                "research": state.get("research", "")
            }
        )
    )
    return {**state, "strategy": out.artifacts[0].content}


# --------------------------------------------------
# Blog Node
# --------------------------------------------------

def node_blog_logic(state: GraphState) -> GraphState:
    out = AGENTS["blog_writer"].run(
        handoff(
            "orchestrator",
            "blog_writer",
            "blog",
            {
                "query": state["query"],
                "research": state.get("research", ""),
                "strategy": state.get("strategy", "")
            }
        )
    )
    return {**state, "final_artifacts": out.artifacts}


# --------------------------------------------------
# LinkedIn Node
# --------------------------------------------------

def node_linkedin_logic(state: GraphState) -> GraphState:
    out = AGENTS["linkedin_writer"].run(
        handoff(
            "orchestrator",
            "linkedin_writer",
            "linkedin",
            {
                "query": state["query"],
                "research": state.get("research", ""),
                "strategy": state.get("strategy", "")
            }
        )
    )

    # Enforce hashtag limits (8-12)
    content = out.artifacts[0].content
    content = limit_hashtags(content, 8, 12)
    out.artifacts[0].content = content

    return {**state, "final_artifacts": out.artifacts}


# --------------------------------------------------
# Image Node
# --------------------------------------------------

def node_image_logic(state: GraphState) -> GraphState:
    out = AGENTS["image_generator"].run(
        handoff(
            "orchestrator",
            "image_generator",
            "image",
            {
                "query": state["query"],
                "strategy": state.get("strategy", "")
            }
        )
    )
    return {**state, "final_artifacts": out.artifacts}


# --------------------------------------------------
# Conditional Router After Strategy
# --------------------------------------------------

def after_strategy(state: GraphState) -> str:
    route = state.get("route", "research")

    if route == "blog":
        return "blog_node"

    if route == "linkedin":
        return "linkedin_node"

    if route == "image":
        return "image_node"

    return END


# --------------------------------------------------
# Build LangGraph App
# --------------------------------------------------

def build_app():
    graph = StateGraph(GraphState)

    graph.add_node("route_node", node_route_logic)
    graph.add_node("research_node", node_research_logic)
    graph.add_node("strategy_node", node_strategy_logic)
    graph.add_node("blog_node", node_blog_logic)
    graph.add_node("linkedin_node", node_linkedin_logic)
    graph.add_node("image_node", node_image_logic)

    graph.set_entry_point("route_node")

    graph.add_edge("route_node", "research_node")
    graph.add_edge("research_node", "strategy_node")

    graph.add_conditional_edges(
        "strategy_node",
        after_strategy,
        {
            "blog_node": "blog_node",
            "linkedin_node": "linkedin_node",
            "image_node": "image_node",
            END: END,
        },
    )

    graph.add_edge("blog_node", END)
    graph.add_edge("linkedin_node", END)
    graph.add_edge("image_node", END)

    # ✅ IMPORTANT: No checkpointer (avoids MemorySaver API crash)
    return graph.compile()