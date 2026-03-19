from .runtime import run_query

def run_demo():
    demo_queries = [
        "Research AI content marketing ideas for a plumbing business and propose a content plan.",
        "Write an SEO blog about AI content marketing assistant for small businesses.",
        "Create a LinkedIn post about how multi-agent AI speeds up content creation.",
        "Create an image prompt for a marketing banner about ContentBlitz AI assistant.",
    ]

    for q in demo_queries:
        print("\n" + "="*90)
        print("USER:", q)
        result = run_query(q, thread_id="demo")
        print("ROUTE:", result.get("route"), "| rationale:", result.get("route_rationale"))
        if "final_artifacts" in result:
            for a in result["final_artifacts"]:
                print("\n--- ARTIFACT:", a.type, "---")
                print(a.content[:800], "...\n")
        else:
            print("\n--- RESEARCH ---")
            print((result.get("research","")[:700] + "...") if result.get("research") else "None")
            print("\n--- STRATEGY ---")
            print((result.get("strategy","")[:700] + "...") if result.get("strategy") else "None")

if __name__ == "__main__":
    run_demo()
