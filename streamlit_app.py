import json
import uuid
import streamlit as st

from contentblitz.runtime import run_query
from contentblitz.quality import quality_report_for_artifacts

st.set_page_config(page_title="ContentBlitz AI — MCP + A2A + LangGraph", layout="wide")

st.title("ContentBlitz AI — Content Marketing Assistant")
st.caption("MCP-style tools + A2A handoffs + LangGraph orchestration (No Perplexity).")

if "thread_id" not in st.session_state:
    st.session_state.thread_id = "ui-" + uuid.uuid4().hex[:8]

with st.sidebar:
    st.subheader("Session")
    st.write("Thread ID:", st.session_state.thread_id)
    if st.button("New session"):
        st.session_state.thread_id = "ui-" + uuid.uuid4().hex[:8]
        st.rerun()

    st.markdown("---")
    st.subheader("Tips")
    # st.write("• Use prefixes like **Write**, **Create**, **Generate**, or **Research** to guide routing.")
    st.write("""
• Use prefixes like  
**Write**  
**Create**  
**Generate**  
**Research**  
to guide routing.
""")
    st.write("• If SERPAPI_API_KEY is set, research can include live web snippets.")

q = st.text_area(
    "Enter your request",
    value="Write an SEO blog about AI content marketing for local restaurants.",
    height=120,
)

run = st.button("Run", type="primary")

if run:
    with st.spinner("Running ContentBlitz workflow..."):
        result = run_query(q, thread_id=st.session_state.thread_id)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Routing")
        st.write("**Route:**", result.get("route"))
        st.write("**Rationale:**", result.get("route_rationale"))

        if "research" in result:
            st.subheader("Research")
            st.markdown(result.get("research", ""))

        if "strategy" in result:
            st.subheader("Strategy")
            st.markdown(result.get("strategy", ""))

    with col2:
        st.subheader("Final Artifacts")
        arts = result.get("final_artifacts", [])
        if arts:
            for a in arts:
                st.markdown(f"### {a.type}")
                if a.type == "image_file":
                    # If an image file exists, display it
                    try:
                        st.image(a.content, caption=a.content)
                    except Exception:
                        st.code(a.content)
                else:
                    st.markdown(a.content)
        else:
            st.info("No final artifacts for this route (research-only flow).")

        if arts:
            st.subheader("Quality Report")
            st.json(quality_report_for_artifacts(arts))
