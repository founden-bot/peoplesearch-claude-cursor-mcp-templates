"""
CrewAI B2B Prospecting & Enrichment Crew powered by PeopleSearch.im
Pay-as-you-go credits from $5 (no subscriptions). Unfound emails auto-refunded.

Install:
    pip install crewai peoplesearch crewai-peoplesearch

Run:
    export PEOPLESEARCH_API_KEY="sk_sift_..."
    export OPENAI_API_KEY="sk-..."
    python crewai-peoplesearch-agent.py
"""

import os
from crewai import Agent, Crew, Task
from peoplesearch import PeopleSearchClient
from crewai.tools import tool

client = PeopleSearchClient(api_key=os.environ["PEOPLESEARCH_API_KEY"])


@tool("search_b2b_people")
def search_b2b_people(query: str, count: int = 5) -> str:
    """Search for B2B decision makers in plain English and return unlocked profiles with verified work emails."""
    res = client.deliver_people(query, count=count, with_email=True)
    lines = []
    for p in res.get("profiles", []):
        lines.append(
            f"- {p.get('name')} | {p.get('title')} at {p.get('company')} | email={p.get('email') or 'not_found'} | linkedin={p.get('linkedinUrl') or ''}"
        )
    return "\n".join(lines) or "No matching profiles found."


@tool("enrich_company_domain")
def enrich_company_domain(domain: str) -> str:
    """Run live 24/7 company and domain intelligence (contacts, tech stack, WHOIS, MX/SPF/DMARC, open ATS jobs)."""
    res = client.company_intel(domain)
    return str(res)


researcher = Agent(
    role="B2B Outbound Researcher",
    goal="Build accurate, verified decision-maker lists with live company signals.",
    backstory="You use PeopleSearch.im to find decision makers with verified work emails and live domain intelligence.",
    tools=[search_b2b_people, enrich_company_domain],
    verbose=True,
)

task = Task(
    description=(
        "Find 5 Heads of Revenue Operations or VPs of Sales at Series B SaaS companies in New York "
        "with verified work emails, and run domain intel on the top 2 companies."
    ),
    expected_output="A structured Markdown table of contacts with verified work emails and live tech-stack notes.",
    agent=researcher,
)

if __name__ == "__main__":
    crew = Crew(agents=[researcher], tasks=[task], verbose=True)
    print(crew.kickoff())
