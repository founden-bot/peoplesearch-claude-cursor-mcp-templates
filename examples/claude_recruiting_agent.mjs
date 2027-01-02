/**
 * Claude + PeopleSearch.im Q1 Recruiting Agent via Vercel AI SDK (peoplesearch-ai-sdk@2.2.0).
 *
 * Install:
 *   npm install ai @ai-sdk/anthropic peoplesearch-ai-sdk
 * Env:
 *   ANTHROPIC_API_KEY=sk-ant-...
 *   PEOPLESEARCH_API_KEY=sk_sift_...
 */
import { generateText, isStepCount } from "ai";
import { anthropic } from "@ai-sdk/anthropic";
import { peopleSearchTools } from "peoplesearch-ai-sdk";

export async function runClaudeRecruitingSprint(prompt) {
  const { text, steps } = await generateText({
    model: anthropic("claude-sonnet-4-5"),
    prompt:
      prompt ||
      "Use findPeopleAtCompanies to find 2 Heads of Talent or Recruiting Leads with verified work emails at stripe.com, linear.app, and vercel.com.",
    tools: peopleSearchTools(),
    stopWhen: isStepCount(6),
  });
  return { text, stepCount: steps.length };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const out = await runClaudeRecruitingSprint(process.argv[2]);
  console.log(out.text);
}
