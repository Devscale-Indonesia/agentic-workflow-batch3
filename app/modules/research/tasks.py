from markdown import markdown
from weasyprint import HTML

from app.celery_app import celery_app
from app.modules.research.methods import generate_queries, generate_report, search_web


def research(topic: str):
    research_context = ""
    queries = generate_queries(topic)

    for query in queries.queries:
        result = search_web(query)
        research_context += f"Query: {query} \n\n Result: {result} \n\n\n"

    research_result = generate_report(topic=topic, research_context=research_context)
    if not research_result:
        raise ValueError("No research result generated")

    # Generate as markdown
    result = markdown(text=research_result, output_format="html")
    HTML(string=result).write_pdf("output-1.pdf")


@celery_app.task
def research_task(topic: str):
    research(topic)
