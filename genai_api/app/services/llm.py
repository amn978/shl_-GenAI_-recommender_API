from transformers import pipeline
import json
import re

llm = pipeline("text-generation", model="google/flan-t5-large")

def parse_query_with_llm(text):
    prompt = f"""
Extract structured information from the job description below.

Return JSON with fields:
- role
- hard_skills
- soft_skills
- domains
- intent

Job Description:
{text}

JSON:
"""

    output = llm(prompt, max_new_tokens=200)[0]["generated_text"]

    # Try JSON extraction
    match = re.search(r"\{.*\}", output, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except:
            pass

    # Fallback rule-based
    return rule_based_parser(text)


def rule_based_parser(text):
    text = text.lower()
    hard = []
    soft = []
    domains = []

    if "java" in text: hard.append("java")
    if "python" in text: hard.append("python")
    if "collaborate" in text or "team" in text: soft.append("collaboration")

    if hard: domains.append("technical")
    if soft: domains.append("behavioral")

    return {
        "role": "Developer",
        "hard_skills": hard,
        "soft_skills": soft,
        "domains": domains,
        "intent": "hiring"
    }