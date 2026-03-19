# ContentBlitz AI (MCP + A2A + LangGraph) — Streamlit App

This project is a **modularized** version of the provided notebook (**no Perplexity**), keeping the same flow:

- MCP-style tool registry (cache + SerpAPI search)
- A2A structured handoffs between 6 agents
- LangGraph orchestration + memory
- Synthetic source data generation
- Quality report + regression tests
- Streamlit frontend to simulate a real-time application

## 1) Create & activate venv (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 2) Install dependencies (uv or pip)

**uv (recommended)**

```bash
uv pip install -r requirements.txt
```

**pip**

```bash
pip install -r requirements.txt
```

## 3) Configure environment

Copy `.env.example` → `.env` and fill keys:

```bash
copy .env.example .env   # Windows
# cp .env.example .env   # macOS/Linux
```

## 4) (Optional) Generate synthetic source data

```bash
python generate_data.py
```

## 5) Run regression tests (20 cases)

```bash
python run_tests.py
```

## 6) Launch Streamlit (real-time UI)

```bash
streamlit run streamlit_app.py
```

## Notes

- If `SERPAPI_API_KEY` is set, research can include live web snippets via SerpAPI.
- If `MOCK_MODE=true`, the Image agent won’t call the image API and tests become less strict.


---

# After the step 6: follow the below for testing Streamlit app for different agents

## 6) Launch Streamlit (real-time UI)

```bash
streamlit run streamlit_app.py
```


After running the attached, provide me the steps on how to test this?

Perfect 👍 you’ve launched Streamlit:

<pre class="overflow-visible! px-0!" data-start="39" data-end="81"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>streamlit run streamlit_app.py</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Now here’s **exactly how to test your full multi-agent system end-to-end** like you would in an interview demo.

---

# 🚀 STEP 1 — Confirm App Loaded

After running:

<pre class="overflow-visible! px-0!" data-start="251" data-end="293"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>streamlit run streamlit_app.py</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

You should see:

<pre class="overflow-visible! px-0!" data-start="312" data-end="352"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>Local URL: http://localhost:8501</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Open it in your browser.

If it opens → backend + graph + LLM connection is working.

---

# 🧪 STEP 2 — Test Each Agent Route

Your graph supports:

* research
* blog
* linkedin
* image

We’ll test one by one.

---

## ✅ Test 1 — Research Route

Input:

<pre class="overflow-visible! px-0!" data-start="609" data-end="675"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>Research content marketing ideas for landscaping companies</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

### Expected:

* Route: research
* Should display:
  * Research section
  * Strategy section
* No final artifacts yet

✔ This verifies:

* Router
* Research agent
* Strategy agent

---

## ✅ Test 2 — Blog Route

Input:

<pre class="overflow-visible! px-0!" data-start="896" data-end="957"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>Write an SEO blog about AI for small local businesses</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

### Expected:

* Route: blog
* Should output:
  * Blog content
  * Proper structure (Title, intro, body, conclusion)
* Meta description length ~ 120–180 chars

✔ This verifies:

* Conditional branching after strategy
* Blog writer agent
* Artifact return

---

## ✅ Test 3 — LinkedIn Route

Input:

<pre class="overflow-visible! px-0!" data-start="1257" data-end="1328"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>Create a LinkedIn post about multi-agent AI for marketing teams</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

### Expected:

* Route: linkedin
* Final content includes:
  * Hook
  * Short paragraphs
  * 8–12 hashtags (strictly enforced)

✔ This verifies:

* Hashtag limiter
* Deterministic post-processing
* LinkedIn agent

---

## ✅ Test 4 — Image Route

Input:

<pre class="overflow-visible! px-0!" data-start="1583" data-end="1667"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>Generate an image prompt for a minimalist AI marketing dashboard infographic</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

### Expected:

* Route: image
* Should return:
  * A structured image prompt
  * No hashtags
  * No blog formatting

✔ This verifies:

* Image agent
* Conditional routing

---

# 🔍 STEP 3 — Observe Routing Logic (Optional Debug)

Add temporary debug display in Streamlit:

<pre class="overflow-visible! px-0!" data-start="1942" data-end="2017"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span class="ͼ11">st</span><span class="ͼv">.</span><span>write(</span><span class="ͼ11">result</span><span>[</span><span class="ͼz">"route"</span><span>])</span><br/><span class="ͼ11">st</span><span class="ͼv">.</span><span>write(</span><span class="ͼ11">result</span><span>[</span><span class="ͼz">"route_rationale"</span><span>])</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

This helps demonstrate:

> “The system uses deterministic intent routing before agent execution.”

Interview gold.

---

# 🧪 STEP 4 — Edge Case Testing (Important)

Test these:

### 1️⃣ Ambiguous Query

<pre class="overflow-visible! px-0!" data-start="2222" data-end="2262"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>Tell me about AI marketing tools</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Expected:

* Default → research

---

### 2️⃣ Explicit LinkedIn

<pre class="overflow-visible! px-0!" data-start="2327" data-end="2384"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>Write a LinkedIn post about AI content automation</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Expected:

* linkedin route

---

### 3️⃣ Keyword Only

<pre class="overflow-visible! px-0!" data-start="2440" data-end="2475"><div class="w-full my-4"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border corner-superellipse/1.1 border-token-border-light bg-token-bg-elevated-secondary rounded-3xl"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="pointer-events-none absolute inset-x-px top-0 bottom-96"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-bg-elevated-secondary"></div></div></div><div class="corner-superellipse/1.1 rounded-3xl bg-token-bg-elevated-secondary"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>SEO blog ideas for startups</span></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Expected:

* blog route

---

# 🧠 STEP 5 — Validate Hashtag Guardrail

For LinkedIn:

Count hashtags manually.

You should NEVER see:

* More than 12
* Less than 8 (unless mock mode)

This confirms post-processing control works.

---

# ⚡ STEP 6 — Performance Check

In terminal, observe:

* No crashes
* No memory saver errors
* No proxy errors
* No API key errors

---

# 🎯 STEP 7 — Interview-Ready Demo Script (30 sec)

You can say:

> “This Streamlit UI is connected to a LangGraph-based multi-agent system. The router first classifies intent, then dynamically orchestrates research, strategy, and channel-specific agents. We enforce deterministic guardrails like hashtag limits and meta description constraints to ensure production reliability despite LLM variability.”

That’s senior-level explanation.

---

# 🛠 If Something Fails

Tell me:

* What you typed
* What appeared
* Any error in terminal

And I’ll fix it immediately.

---

You’re now fully operational.

Let’s test it 💪
