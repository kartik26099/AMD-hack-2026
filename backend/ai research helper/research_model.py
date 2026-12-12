import os
import requests
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()


class Resource(BaseModel):
    name: str
    description: str
    query: str


class ToolPlan(BaseModel):
    precise_topics: list[str] = Field(min_length=1)
    datasets: list[Resource] = Field(min_length=1)
    techniques: list[Resource] = Field(min_length=1)


class Task(BaseModel):
    title: str
    description: str
    type: str
    query: str


class Module(BaseModel):
    title: str
    description: str
    weeks: str
    tasks: list[Task] = Field(min_length=1)


class Roadmap(BaseModel):
    title: str
    description: str
    timeline: str
    modules: list[Module] = Field(min_length=1)


def generate(prompt, schema):
    import json
    prompt += "\nReturn only JSON matching this schema. Use specific search phrases for query fields.\n"
    prompt += json.dumps(schema.model_json_schema())
    if os.getenv("GEMINI_API_KEY"):
        import google.generativeai as genai
        genai.configure(api_key=os.environ["GEMINI_API_KEY"], transport="rest")
        model = genai.GenerativeModel(os.getenv("RESEARCH_MODEL") or "gemini-flash-lite-latest")
        response = model.generate_content(prompt, generation_config={"response_mime_type": "application/json"},
                                          request_options={"timeout": 75, "retry": None})
        content = response.text
    else:
        key = os.getenv("MISTRAL_API_KEY")
        if not key:
            raise RuntimeError("Research Helper requires a model API key.")
        response = requests.post("https://api.mistral.ai/v1/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json={"model": "mistral-small-latest", "messages": [{"role": "user", "content": prompt}],
                  "response_format": {"type": "json_object"}}, timeout=75)
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"]
    return schema.model_validate_json(content).model_dump()
