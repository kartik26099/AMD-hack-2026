from urllib.parse import quote_plus
from research_model import Roadmap, generate


def generate_roadmap(topic, skill_level="beginner"):
    plan = generate(
        f"Create a research roadmap for a {skill_level} learner studying {topic}. "
        "Include a realistic timeline, three to five progressive modules, and two concrete "
        "tasks per module. Each task should describe a method and a verifiable deliverable.",
        Roadmap,
    )
    for module in plan["modules"]:
        for task in module["tasks"]:
            phrase = task.pop("query")
            query = quote_plus(phrase)
            task["resources"] = [
                {"title": "Search Google Scholar", "url": "https://scholar.google.com/scholar?q=" + query, "snippet": phrase},
                {"title": "Search YouTube", "url": "https://www.youtube.com/results?search_query=" + query, "snippet": phrase},
            ]
    return plan
