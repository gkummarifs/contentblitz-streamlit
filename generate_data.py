"""
Generate synthetic research sources.
Modular version of Notebook Cell 7.
Run this file directly to generate data.
"""

import os
# import shutil; shutil.rmtree("cache", ignore_errors=True)

from dotenv import load_dotenv
load_dotenv(override=True)

# Load environment variables
load_dotenv()

# Import the already implemented function from your package
from contentblitz.data_gen import generate_synthetic_corpus


def main():
    """
    Entry point for synthetic data generation.
    """

    topic = "AI content marketing for small businesses"
    n_docs = 60

    print("🚀 Generating synthetic research corpus...")
    print(f"📌 Topic: {topic}")
    print(f"📄 Number of documents: {n_docs}")

    path = generate_synthetic_corpus(topic, n_docs=n_docs)

    print("\n✅ Synthetic corpus created successfully!")
    print("📂 Location:", os.path.abspath(path))


if __name__ == "__main__":
    main()