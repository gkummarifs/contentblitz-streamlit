import os
import json
import hashlib
from typing import Any, Dict, List

from .a2a import A2AMessage, Artifact, handoff
from .config import SETTINGS, OPENAI_API_KEY
from .llm import llm_text
from .mcp_tools import TOOLS, ToolCall
from .quality import BRAND_VOICE, meta_description, count_hashtags

class Agent:
    name: str
    def run(self, msg: A2AMessage) -> A2AMessage:
        raise NotImplementedError

class QueryHandlerAgent(Agent):
    name = "query_handler"
    def run(self, msg: A2AMessage) -> A2AMessage:
        query = msg.payload.get("query", "")
        system = (
            "You are a routing agent. Decide the best route.\n"
            "Valid routes: research, blog, linkedin, image.\n"
            "Return ONLY JSON: {\"route\":..., \"rationale\":...}\n"
        )
        user = f"Query: {query}\nBrand voice: {json.dumps(BRAND_VOICE)}"
        txt = llm_text(system, user)

        route, rationale = "research", "default"
        try:
            data = json.loads(txt.strip().strip("```").strip())
            route = data.get("route", route)
            rationale = data.get("rationale", rationale)
        except Exception:
            q = query.lower()
            if "linkedin" in q:
                route = "linkedin"
            elif "blog" in q or "seo" in q:
                route = "blog"
            elif "image" in q or "poster" in q or "visual" in q:
                route = "image"
            else:
                route = "research"
            rationale = "fallback keyword routing"

        return handoff(self.name, "orchestrator", "route_decision",
                       {"route": route, "rationale": rationale, "query": query})

class DeepResearchAgent(Agent):
    name = "research_agent"
    def run(self, msg: A2AMessage) -> A2AMessage:
        query = msg.payload["query"]
        cache_key = f"research:{query}"
        cached = TOOLS.invoke(ToolCall(name="cache_get", arguments={"key": cache_key})).data["data"]
        if cached:
            return handoff(self.name, "orchestrator", "research_done", {"query": query},
                           [Artifact(type="research", content=cached["report"])])

        sources = []
        if SETTINGS.serpapi_key:
            res = TOOLS.invoke(ToolCall(name="serp_search", arguments={"query": query, "num_results": 5}))
            if res.ok:
                sources = res.data["results"]

        if not sources:
            system = (
                "You are a research agent. You have SYNTHETIC sources only. "
                "Generate a research report clearly labeled as SYNTHETIC."
            )
            user = (
                f"Create a research report for: {query}\n\n"
                "Include:\n- 8-10 bullet insights\n- 5 synthetic citations (explicitly marked SYNTHETIC)\n"
                "- A short 'what to write next' plan (3 bullets)\n"
            )
            report = llm_text(system, user)
        else:
            system = "You are a research agent. Summarize sources into a structured report with citations."
            user = f"Query: {query}\n\nSources:\n{json.dumps(sources, indent=2)}\n\nWrite:\n- Key insights (8 bullets)\n- Sources list with title + link\n- Risks/unknowns (3 bullets)\n"
            report = llm_text(system, user)

        TOOLS.invoke(ToolCall(name="cache_set", arguments={"key": cache_key, "data": {"report": report}}))

        return handoff(self.name, "orchestrator", "research_done", {"query": query},
                       [Artifact(type="research", content=report)])

class ContentStrategistAgent(Agent):
    name = "content_strategist"
    def run(self, msg: A2AMessage) -> A2AMessage:
        query = msg.payload["query"]
        research = msg.payload.get("research", "")
        system = "You are a content strategist. Turn research into a practical content plan."
        user = (
            f"Topic: {query}\n\nResearch:\n{research}\n\n"
            "Create:\n- Target audience (2 bullets)\n- Key message pillars (4 bullets)\n"
            "- Content angles (5 bullets)\n- Recommended CTA (1-2 lines)\n- Suggested keywords (10)\n"
        )
        strategy = llm_text(system, user)
        return handoff(self.name, "orchestrator", "strategy_done", {"query": query},
                       [Artifact(type="strategy", content=strategy)])

class SEOBlogWriterAgent(Agent):
    name = "blog_writer"
    def run(self, msg: A2AMessage) -> A2AMessage:
        query = msg.payload["query"]
        research = msg.payload.get("research", "")
        strategy = msg.payload.get("strategy", "")
        system = "You are an SEO blog writer. Produce a high-quality blog post in Markdown."
        user = (
            f"Write an SEO blog post on: {query}\n\n"
            f"Brand voice: {json.dumps(BRAND_VOICE)}\n\n"
            f"Strategy:\n{strategy}\n\nResearch notes:\n{research}\n\n"
            "Requirements:\n"
            "- Start with an H1\n"
            "- Include SEO title, meta description (150-160 chars), and target keyword\n"
            "- Use H2/H3 sections with actionable tips\n"
            "- End with an FAQ (5 Q/A)\n"
            "- Output in Markdown\n"
        )
        blog_md = llm_text(system, user)
        return handoff(self.name, "orchestrator", "blog_done",
                       {"query": query, "meta_description": meta_description(blog_md)},
                       [Artifact(type="blog", content=blog_md)])

class LinkedInPostWriterAgent(Agent):
    name = "linkedin_writer"
    def run(self, msg: A2AMessage) -> A2AMessage:
        query = msg.payload["query"]
        research = msg.payload.get("research", "")
        strategy = msg.payload.get("strategy", "")
        system = "You are a LinkedIn content writer. Create an engaging professional post."
        user = (
            f"Create a LinkedIn post on: {query}\n\n"
            f"Brand voice: {json.dumps(BRAND_VOICE)}\n\n"
            f"Strategy:\n{strategy}\n\nResearch notes:\n{research}\n\n"
            "Requirements:\n"
            "- 1300-1600 characters (approx)\n"
            "- 8-12 relevant hashtags\n"
            "- 1 strong hook line\n"
            "- 1 question to invite comments\n"
        )
        post = llm_text(system, user)
        return handoff(self.name, "orchestrator", "linkedin_done",
                       {"query": query, "hashtags": count_hashtags(post)},
                       [Artifact(type="linkedin", content=post)])

class ImageGenerationAgent(Agent):
    name = "image_generator"
    def run(self, msg: A2AMessage) -> A2AMessage:
        query = msg.payload["query"]
        strategy = msg.payload.get("strategy", "")
        system = "You are a visual prompt engineer for marketing images."
        user = (
            f"Create a high-quality image prompt for: {query}\n\n"
            f"Brand voice:\n{json.dumps(BRAND_VOICE)}\n\n"
            f"Strategy:\n{strategy}\n\n"
            "Return:\n- 1 best image prompt\n- 1 negative prompt\n- 1 caption suggestion\n"
        )
        prompt_pack = llm_text(system, user)

        image_path = None
        if not SETTINGS.mock_mode:
            try:
                from openai import OpenAI
                import base64
                client = OpenAI(api_key=OPENAI_API_KEY)
                img = client.images.generate(
                    model=SETTINGS.openai_image_model,
                    prompt=f"{query}\n\n{prompt_pack}",
                    size="1024x1024",
                )
                b64 = img.data[0].b64_json
                img_bytes = base64.b64decode(b64)
                out_dir = os.path.join("data", "images")
                os.makedirs(out_dir, exist_ok=True)
                image_path = os.path.join(out_dir, f"image_{hashlib.md5(query.encode()).hexdigest()[:8]}.png")
                with open(image_path, "wb") as f:
                    f.write(img_bytes)
            except Exception:
                image_path = None

        artifacts = [Artifact(type="image_prompt", content=prompt_pack)]
        if image_path:
            artifacts.append(Artifact(type="image_file", content=image_path))

        return handoff(self.name, "orchestrator", "image_done", {"query": query}, artifacts)

AGENTS = {
    "query_handler": QueryHandlerAgent(),
    "research_agent": DeepResearchAgent(),
    "content_strategist": ContentStrategistAgent(),
    "blog_writer": SEOBlogWriterAgent(),
    "linkedin_writer": LinkedInPostWriterAgent(),
    "image_generator": ImageGenerationAgent(),
}
