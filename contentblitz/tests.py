from typing import List, Dict, Any
import json

from .runtime import run_query
from .quality import meta_description, count_hashtags
from .config import SETTINGS

TEST_CASES = [
    {"id":"TC01","query":"Research content marketing ideas for a landscaping business.","expect_route":"research","expect_artifact_types":None},
    {"id":"TC02","query":"Write an SEO blog about best DIY home improvement content ideas.","expect_route":"blog","expect_artifact_types":["blog"],"meta_len_range":(120,180)},
    {"id":"TC03","query":"Create a LinkedIn post about multi-agent AI for marketing teams.","expect_route":"linkedin","expect_artifact_types":["linkedin"],"hashtags_range":(0,20) if SETTINGS.mock_mode else (8,12)},
    {"id":"TC04","query":"Generate an image prompt for a blog header about SEO optimization.","expect_route":"image","expect_artifact_types":["image_prompt"]},
    {"id":"TC05","query":"Write an SEO blog on how to plan a 30-day content calendar.","expect_route":"blog","expect_artifact_types":["blog"]},
    {"id":"TC06","query":"Create a LinkedIn post announcing a new AI content assistant product launch.","expect_route":"linkedin","expect_artifact_types":["linkedin"]},
    {"id":"TC07","query":"Research competitor platforms like Jasper and Copy.ai and summarize gaps.","expect_route":"research","expect_artifact_types":None},
    {"id":"TC08","query":"Write an SEO blog: SERP API vs Perplexity for research pipelines.","expect_route":"blog","expect_artifact_types":["blog"]},
    {"id":"TC09","query":"Create a LinkedIn post with a strong hook about research fatigue and AI help.","expect_route":"linkedin","expect_artifact_types":["linkedin"]},
    {"id":"TC10","query":"Create an image prompt for a minimalist infographic about content strategy pillars.","expect_route":"image","expect_artifact_types":["image_prompt"]},
    {"id":"TC11","query":"Research current SEO best practices for long-form blog posts.","expect_route":"research","expect_artifact_types":None},
    {"id":"TC12","query":"Write an SEO blog about LinkedIn hashtag strategy for B2B companies.","expect_route":"blog","expect_artifact_types":["blog"]},
    {"id":"TC13","query":"Create a LinkedIn post: 5 tips to keep brand voice consistent with AI tools.","expect_route":"linkedin","expect_artifact_types":["linkedin"]},
    {"id":"TC14","query":"Create an image prompt for a friendly chatbot mascot in a marketing dashboard.","expect_route":"image","expect_artifact_types":["image_prompt"]},
    {"id":"TC15","query":"Research how to avoid generic AI content and keep it authentic.","expect_route":"research","expect_artifact_types":None},
    {"id":"TC16","query":"Write an SEO blog: How to measure content performance metrics and iterate.","expect_route":"blog","expect_artifact_types":["blog"]},
    {"id":"TC17","query":"Create a LinkedIn post about content templates for repeatable workflows.","expect_route":"linkedin","expect_artifact_types":["linkedin"]},
    {"id":"TC18","query":"Create an image prompt for a before vs after content optimization visual.","expect_route":"image","expect_artifact_types":["image_prompt"]},
    {"id":"TC19","query":"Research and propose a 3-post content series on AI for local realtors.","expect_route":"research","expect_artifact_types":None},
    {"id":"TC20","query":"Write an SEO blog on fallback strategies when an LLM or API fails.","expect_route":"blog","expect_artifact_types":["blog"]},
]

def assert_true(cond: bool, msg: str):
    if not cond:
        raise AssertionError(msg)

def run_tests() -> int:
    passed = 0
    for tc in TEST_CASES:
        out = run_query(tc["query"], thread_id="tests")
        route = out.get("route")
        assert_true(route == tc["expect_route"], f"{tc['id']}: expected route {tc['expect_route']}, got {route}")

        if tc["expect_artifact_types"] is None:
            assert_true("research" in out and "strategy" in out, f"{tc['id']}: expected research+strategy")
        else:
            arts = out.get("final_artifacts", [])
            types = [a.type for a in arts]
            for t in tc["expect_artifact_types"]:
                assert_true(t in types, f"{tc['id']}: expected {t}, got {types}")

            for a in arts:
                if a.type == "blog" and "meta_len_range" in tc:
                    lo, hi = tc["meta_len_range"]
                    md = meta_description(a.content)
                    assert_true(lo <= len(md) <= hi, f"{tc['id']}: meta len {len(md)} not in {lo}-{hi}")
                if a.type == "linkedin" and "hashtags_range" in tc:
                    lo, hi = tc["hashtags_range"]
                    h = count_hashtags(a.content)
                    assert_true(lo <= h <= hi, f"{tc['id']}: hashtags {h} not in {lo}-{hi}")

        passed += 1
    return passed
