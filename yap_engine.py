
import json
import re
import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash-lite"


def get_client():
    key = st.secrets.get("GEMINI_API_KEY", "")

    if not key:
        raise RuntimeError(
            "Add GEMINI_API_KEY in Streamlit App Settings → Secrets."
        )

    return genai.Client(api_key=key)


def parse_json(raw):
    raw = re.sub(
        r"^```(?:json)?|```$",
        "",
        raw.strip(),
        flags=re.I | re.M
    ).strip()

    start = raw.find("{")
    end = raw.rfind("}")

    if start < 0 or end < start:
        raise ValueError("AI returned invalid JSON. Please try again.")

    return json.loads(raw[start:end + 1])


def interpret(source):
    client = get_client()

    prompt = f"""
You are YapTranslator, an expert plain-language document explainer.

Analyse the supplied document and return valid JSON only.

Required JSON structure:
{{
    "bottom_line": "A clear, concise explanation of what the document means.",
    "red_flags": [
        "Important deadlines, penalties, obligations, risks or missing details."
    ],
    "action_checklist": [
        "Specific, practical actions the reader should consider, in order."
    ],
    "evidence": [
        {{
            "claim": "The point being explained",
            "excerpt": "A short exact quotation from the original document",
            "interpretation": "What that quotation means in plain language"
        }}
    ],
    "uncertainties": [
        "Details that cannot be established from the supplied document."
    ]
}}

STRICT RULES:
1. Use ONLY information supported by the supplied document.
2. Never invent deadlines, penalties, laws, fees or obligations.
3. Preserve names, dates, amounts and conditions exactly.
4. Distinguish explicit statements from reasonable interpretations.
5. Highlight important deadlines and consequences.
6. If a document is incomplete, explain what is missing.
7. Use simple, direct language.
8. Do not pretend to be a lawyer or provide definitive legal advice.
9. Evidence excerpts must be exact quotations from the document.
10. Return valid JSON, with no Markdown fences.

DOCUMENT:
{source[:16000]}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={"response_mime_type": "application/json"}
    )

    data = parse_json(response.text or "")

    required = (
        "bottom_line",
        "red_flags",
        "action_checklist",
        "evidence",
        "uncertainties"
    )

    if not all(key in data for key in required):
        raise ValueError(
            "AI response is missing a required section. Please try again."
        )

    if not isinstance(data["red_flags"], list):
        raise ValueError("Invalid red flags format.")

    if not isinstance(data["action_checklist"], list):
        raise ValueError("Invalid action checklist format.")

    if not isinstance(data["evidence"], list):
        raise ValueError("Invalid evidence format.")

    if not isinstance(data["uncertainties"], list):
        raise ValueError("Invalid uncertainties format.")

    return data
