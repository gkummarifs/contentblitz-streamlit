from typing import Optional, Dict, Any, List
import re

try:
    import textstat
except Exception:
    textstat = None

from .a2a import Artifact

def meta_description(text: str) -> str:
    t = " ".join(text.split())
    return t[:160].rstrip()

def keyword_density(text: str, keyword: str) -> float:
    words = text.lower().split()
    if not words:
        return 0.0
    kw = keyword.lower()
    count = sum(1 for w in words if w.strip(".,!?;:()[]\"'") == kw)
    return count / len(words)

def readability_score(text: str) -> Optional[float]:
    if not textstat:
        return None
    try:
        return float(textstat.flesch_reading_ease(text))
    except Exception:
        return None

def count_hashtags(text: str) -> int:
    return sum(1 for token in text.split() if token.startswith("#"))

BRAND_VOICE = {
    "tone": "confident, friendly, practical, non-fluffy",
    "style": "short paragraphs, crisp bullets when helpful, avoid hype",
    "do": ["be specific", "use examples", "include actionable steps", "keep a human voice"],
    "dont": ["sound robotic", "use excessive emojis", "make unverifiable claims"]
}

def quality_report_for_artifacts(artifacts: List[Artifact], target_keyword: str = "AI") -> Dict[str, Any]:
    rep = {"artifacts": []}
    for a in artifacts:
        item = {"type": a.type}
        if a.type == "blog":
            md = meta_description(a.content)
            item["meta_description_len"] = len(md)
            item["keyword_density_AI"] = round(keyword_density(a.content, target_keyword), 4)
            item["readability"] = readability_score(a.content)
        if a.type == "linkedin":
            item["char_len"] = len(a.content)
            item["hashtags"] = count_hashtags(a.content)
            item["readability"] = readability_score(a.content)
        rep["artifacts"].append(item)
    return rep

# def limit_hashtags(text: str, min_tags: int = 8, max_tags: int = 12) -> str:
#     """Clamp hashtags to a min/max range (used by the LinkedIn node)."""
#     hashtags = re.findall(r"#\w+", text)

#     # Remove duplicates while preserving order
#     seen = set()
#     unique = []
#     for h in hashtags:
#         key = h.lower()
#         if key not in seen:
#             unique.append(h)
#             seen.add(key)

#     clamped = unique[:max_tags]
#     while len(clamped) < min_tags:
#         clamped.append("#AI")

#     text_no_tags = re.sub(r"#\w+", "", text)
#     final_text = text_no_tags.strip() + "\n\n" + " ".join(clamped)
#     return final_text
import re

def limit_hashtags(text: str, min_tags: int = 8, max_tags: int = 12) -> str:
    """
    Hard-enforce hashtag count between min_tags and max_tags.
    Removes all existing hashtags and re-attaches a trimmed set.
    """

    # Extract hashtags (including hyphenated)
    hashtags = re.findall(r"#\w[\w-]*", text)

    # Remove duplicates while preserving order
    seen = set()
    unique = []
    for tag in hashtags:
        if tag not in seen:
            unique.append(tag)
            seen.add(tag)

    # Trim to max_tags
    trimmed = unique[:max_tags]

    # Remove ALL hashtags from original text
    clean_text = re.sub(r"#\w[\w-]*", "", text).strip()

    # Append exactly the trimmed set
    if trimmed:
        clean_text = clean_text + "\n\n" + " ".join(trimmed)

    return clean_text