"""
Google Gemini + Google ADK Agent with PeopleSearch.im (google-adk-peoplesearch>=0.1.1).

Install:
  pip install google-adk google-adk-peoplesearch>=0.1.1
Env:
  GOOGLE_API_KEY=...
  PEOPLESEARCH_API_KEY=sk_sift_...
"""

from google.adk.agents import Agent
from google_adk_peoplesearch import create_peoplesearch_tools


def build_agent() -> Agent:
    return Agent(
        name="peoplesearch_q1_outbound_agent",
        model="gemini-2.5-pro",
        description="Finds B2B decision makers, hiring managers, and live-verified work emails via PeopleSearch.im.",
        instruction=(
            "Always preview free searches first when exploring an ICP. For lists of up to 25 target company domains, "
            "batch them with find_people_at_companies. Only report work emails with verified status."
        ),
        tools=create_peoplesearch_tools(),
    )


if __name__ == "__main__":
    agent = build_agent()
    print(f"Loaded Gemini ADK agent '{agent.name}' with {len(agent.tools)} PeopleSearch.im tools.")
