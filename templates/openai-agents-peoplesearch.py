"""
OpenAI Agents SDK + PeopleSearch.im Remote MCP Server
Connects any OpenAI agent directly to https://peoplesearch.im/api/mcp over Streamable HTTP.

Install:
    pip install openai-agents

Run:
    export OPENAI_API_KEY="sk-..."
    export PEOPLESEARCH_API_KEY="sk_sift_..."  # get 10 free credits at https://peoplesearch.im/developers
    python openai-agents-peoplesearch.py
"""

import asyncio
import os
from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp


async def main() -> None:
    api_key = os.environ.get("PEOPLESEARCH_API_KEY", "")
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    async with MCPServerStreamableHttp(
        name="PeopleSearch.im",
        params={
            "url": "https://peoplesearch.im/api/mcp",
            "headers": headers,
        },
    ) as mcp_server:
        agent = Agent(
            name="B2B Prospecting Agent",
            instructions=(
                "You research B2B companies and decision makers using PeopleSearch.im tools. "
                "Use people_search to preview matches for free, then find_people or find_work_emails "
                "to unlock verified work emails. Use domain_intel for live tech stack and open jobs."
            ),
            mcp_servers=[mcp_server],
        )

        result = await Runner.run(
            agent,
            "Find 3 Heads of Engineering at developer-tool companies in San Francisco with verified work emails.",
        )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
