from urllib.parse import quote_plus
from research_model import ToolPlan, generate


def detect_project_type(project_idea):
    """Detect if it's a hardware, research, or software project."""
    project_idea_lower = project_idea.lower()
    
    hardware_keywords = ["arduino", "esp32", "sensor", "iot", "raspberry pi", "microcontroller", "circuit"]
    if any(keyword in project_idea_lower for keyword in hardware_keywords):
        return "hardware"
        
    research_keywords = ["research", "study", "paper", "clinical", "dataset", "experiment", "analysis", "covid"]
    if any(keyword in project_idea_lower for keyword in research_keywords):
        return "research"
        
    return "software"

def suggest_tools(project_idea):
    plan = generate(
        f"Suggest five focused research questions, three relevant dataset searches and three "
        f"applicable research techniques with named tools and their purposes for: {project_idea}",
        ToolPlan,
    )
    return {
        "success": True,
        "project_type": detect_project_type(project_idea),
        "tools": {
            "precise_topics": plan["precise_topics"],
            "data_links": [{
                "name": dataset["name"],
                "description": dataset["description"],
                "url": "https://datasetsearch.research.google.com/search?query=" + quote_plus(dataset["query"]),
            } for dataset in plan["datasets"]],
            "techniques": [{
                "main": technique["name"],
                "rest": " — " + technique["description"],
                "main_url": "https://www.youtube.com/results?search_query=" + quote_plus(technique["query"]),
            } for technique in plan["techniques"]],
        },
    }
