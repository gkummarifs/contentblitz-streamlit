# import os
# import hashlib
# import textwrap
# from typing import Any, List
# from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

# from langchain_core.messages import HumanMessage, SystemMessage
# from langchain_openai import ChatOpenAI

# from .config import SETTINGS, OPENAI_API_KEY

# class FakeLLM:
#     """Kept for deterministic dev/testing parity with the notebook (not used by default)."""
#     def invoke(self, messages: List[Any]) -> Any:
#         text = "\n".join(getattr(m, "content", str(m)) for m in messages)
#         h = hashlib.sha256(text.encode("utf-8")).hexdigest()[:10]
#         class Resp:
#             content = f"[FAKE_LLM:{h}] " + textwrap.shorten(text, width=600, placeholder="...")
#         return Resp()

# def get_llm():
#     """
#     Real OpenAI chat model (clean initialization).
#     Removes proxy environment variables that break new OpenAI SDK.
#     """

#     # 🚨 Remove proxy variables that cause `proxies` injection
#     for key in ["HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"]:
#         os.environ.pop(key, None)

#     return ChatOpenAI(
#         model=SETTINGS.openai_model,
#         temperature=0.4,
#         api_key=OPENAI_API_KEY,
#     )

# LLM = get_llm()

# @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=8), retry=retry_if_exception_type(Exception))
# def llm_text(system: str, user: str) -> str:
#     resp = LLM.invoke([SystemMessage(content=system), HumanMessage(content=user)])
#     return resp.content

import os
import hashlib
import textwrap
from typing import Any, List
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from openai import OpenAI
from .config import SETTINGS, OPENAI_API_KEY


# ------------------------------
# Fake LLM (for mock mode)
# ------------------------------
class FakeLLM:
    def invoke(self, messages: List[Any]) -> Any:
        text = "\n".join(getattr(m, "content", str(m)) for m in messages)
        h = hashlib.sha256(text.encode("utf-8")).hexdigest()[:10]

        class Resp:
            content = f"[FAKE_LLM:{h}] " + textwrap.shorten(text, width=600, placeholder="...")

        return Resp()


# ------------------------------
# Real OpenAI LLM (NO LangChain)
# ------------------------------
def get_llm():
    if SETTINGS.mock_mode:
        print("🧪 Using FakeLLM (mock mode enabled)")
        return FakeLLM()

    print(f"🤖 Using OpenAI model: {SETTINGS.openai_model}")
    client = OpenAI(api_key=OPENAI_API_KEY)

    class OpenAIWrapper:
        def invoke(self, messages):
            formatted = []
            for m in messages:
                if hasattr(m, "content"):
                    formatted.append({"role": "user", "content": m.content})
                else:
                    formatted.append({"role": "user", "content": str(m)})

            response = client.chat.completions.create(
                model=SETTINGS.openai_model,
                messages=formatted,
                temperature=0.4,
            )

            class Resp:
                content = response.choices[0].message.content

            return Resp()

    return OpenAIWrapper()


LLM = get_llm()


# ------------------------------
# Retry wrapper
# ------------------------------
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(min=1, max=8),
    retry=retry_if_exception_type(Exception),
)
def llm_text(system: str, user: str) -> str:
    messages = [
        type("Msg", (), {"content": system})(),
        type("Msg", (), {"content": user})(),
    ]
    resp = LLM.invoke(messages)
    return resp.content