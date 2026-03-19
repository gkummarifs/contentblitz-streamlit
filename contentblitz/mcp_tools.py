import os
import json
import time
import hashlib
from typing import Any, Dict, List, Optional, Tuple

import requests
from pydantic import BaseModel, Field, ValidationError

from .config import SETTINGS

class ToolCall(BaseModel):
    name: str
    arguments: Dict[str, Any] = Field(default_factory=dict)

class ToolResult(BaseModel):
    ok: bool
    name: str
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None

class ToolSpec(BaseModel):
    name: str
    description: str
    arguments_schema: Any  # Pydantic model class

class ToolRegistry:
    """MCP-style tool registry (local transport in this project)."""
    def __init__(self):
        self._tools: Dict[str, Tuple[ToolSpec, Any]] = {}

    def register(self, spec: ToolSpec, handler):
        self._tools[spec.name] = (spec, handler)

    def list_tools(self) -> List[ToolSpec]:
        return [spec for spec, _ in self._tools.values()]

    def invoke(self, call: ToolCall) -> ToolResult:
        if call.name not in self._tools:
            return ToolResult(ok=False, name=call.name, error=f"Unknown tool: {call.name}")

        spec, handler = self._tools[call.name]
        try:
            args_obj = spec.arguments_schema(**call.arguments)
        except ValidationError as e:
            return ToolResult(ok=False, name=call.name, error=f"Bad arguments: {e}")

        try:
            out = handler(args_obj)
            return ToolResult(ok=True, name=call.name, data=out)
        except Exception as e:
            return ToolResult(ok=False, name=call.name, error=str(e))

TOOLS = ToolRegistry()

# ----------------------------
# Cache tools (file cache + TTL)
# ----------------------------
CACHE_DIR = "cache"
os.makedirs(CACHE_DIR, exist_ok=True)

def _cache_path(key: str) -> str:
    safe = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return os.path.join(CACHE_DIR, f"{safe}.json")

def cache_get(key: str, ttl_seconds: int = 1800) -> Optional[Dict[str, Any]]:
    path = _cache_path(key)
    if not os.path.exists(path):
        return None
    try:
        payload = json.load(open(path, "r", encoding="utf-8"))
        if time.time() - payload["ts"] > ttl_seconds:
            return None
        return payload["data"]
    except Exception:
        return None

def cache_set(key: str, data: Dict[str, Any]) -> None:
    path = _cache_path(key)
    json.dump({"ts": time.time(), "data": data}, open(path, "w", encoding="utf-8"), indent=2)

class CacheGetArgs(BaseModel):
    key: str
    ttl_seconds: int = 1800

class CacheSetArgs(BaseModel):
    key: str
    data: Dict[str, Any]

TOOLS.register(
    ToolSpec(name="cache_get", description="Get cached data by key (file cache with TTL).", arguments_schema=CacheGetArgs),
    lambda args: {"data": cache_get(args.key, args.ttl_seconds)}
)
TOOLS.register(
    ToolSpec(name="cache_set", description="Set cached data by key (file cache).", arguments_schema=CacheSetArgs),
    lambda args: (cache_set(args.key, args.data), {"ok": True})[1]
)

# ----------------------------
# SerpAPI search tool (no Perplexity)
# ----------------------------
class SerpSearchArgs(BaseModel):
    query: str
    num_results: int = 5

def serp_search(args: SerpSearchArgs) -> Dict[str, Any]:
    if not SETTINGS.serpapi_key:
        raise RuntimeError("SERPAPI_API_KEY not set.")
    params = {"engine": "google", "q": args.query, "api_key": SETTINGS.serpapi_key, "num": args.num_results}
    r = requests.get("https://serpapi.com/search.json", params=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    organic = data.get("organic_results", [])[: args.num_results]
    results = [{"title": it.get("title"), "link": it.get("link"), "snippet": it.get("snippet")} for it in organic]
    return {"provider": "serpapi", "query": args.query, "results": results}

TOOLS.register(
    ToolSpec(name="serp_search", description="Google search via SerpAPI (top organic results).", arguments_schema=SerpSearchArgs),
    serp_search
)
