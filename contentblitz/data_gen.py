import os
from .llm import llm_text

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

def generate_synthetic_corpus(topic: str, n_docs: int = 60) -> str:
    """Generate a labeled SYNTHETIC corpus to simulate a knowledge base."""
    out_dir = os.path.join(DATA_DIR, "synthetic_sources")
    os.makedirs(out_dir, exist_ok=True)

    system = (
        "You are a helpful content research assistant. "
        "Generate synthetic research notes. DO NOT claim they are real sources. "
        "Label everything as SYNTHETIC."
    )

    for i in range(1, n_docs + 1):
        user = (
            f"Create 1 synthetic research note about: {topic}\n\n"
            "Requirements:\n"
            "- Output in markdown\n"
            "- Include: Title, 5 bullet insights\n"
            "- Include 3 'SYNTHETIC citations' formatted like:\n"
            "  - [SYNTHETIC] Source Name - short description (YYYY)\n"
            "- 200-350 words\n"
        )
        md = llm_text(system, user)
        path = os.path.join(out_dir, f"source_{i:03d}.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(md)

    return out_dir
