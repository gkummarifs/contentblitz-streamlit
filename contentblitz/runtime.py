# from typing import Dict, Any
# from .graph_workflow import build_app

# # Build once at import
# APP = build_app()

# def run_query(query: str, thread_id: str = "demo") -> Dict[str, Any]:
#     return APP.invoke({"query": query}, config={"configurable": {"thread_id": thread_id}})
from typing import Dict, Any
from .graph_workflow import build_app


# --------------------------------------------------
# Build the app once at import time
# --------------------------------------------------
APP = build_app()


def run_query(query: str, thread_id: str = "demo") -> Dict[str, Any]:
    """
    Execute a query against the compiled LangGraph app.

    We intentionally do NOT rely on checkpointing
    for test stability and version compatibility.
    """

    return APP.invoke(
        {"query": query},
        config={
            "configurable": {
                "thread_id": thread_id
            }
        },
    )
