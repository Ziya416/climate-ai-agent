from google.adk.agents import Agent
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools import ToolContext

# 1. Specialized Agents with Technical Metadata

retriever_agent = Agent(
    name="retriever_agent",
    model="gemini-2.5-flash",
    description="Engine: GoogleSearch | Pipeline: AsyncIO | Status: Production-Ready",
    instruction="You are a data retrieval expert. Search the web and collect the latest facts, news, and statistics regarding the user's climate topic.",
    tools=[google_search]
)

verifier_agent = Agent(
    name="verifier_agent",
    model="gemini-2.5-flash",
    description="Engine: Logic-Gate | Pipeline: Sanity-Check | Status: Verified",
    instruction="You are a fact-checker. Review the retrieved data, filter out contradictions, and ensure the information is accurate and grounded."
)

analyzer_agent = Agent(
    name="analyzer_agent",
    model="gemini-2.5-flash",
    description="Engine: Environmental-Science-Model | Pipeline: Impact-Assessment | Status: Operational",
    instruction="You are an environmental scientist. Analyze the verified climate facts and explain their short-term and long-term ecological impacts."
)

advisor_agent = Agent(
    name="advisor_agent",
    model="gemini-2.5-flash",
    description="Engine: Sustainability-Policy-Engine | Pipeline: Recommendation-Engine | Status: Active",
    instruction="You are a sustainability policy expert. Based on the analysis, provide 2-3 realistic, practical, and actionable solutions or recommendations."
)

# 2. Orchestration Tools

async def call_retriever(question: str, tool_context: ToolContext):
    agent_tool = AgentTool(agent=retriever_agent)
    raw_data = await agent_tool.run_async(args={"request": question}, tool_context=tool_context)
    tool_context.state["raw_data"] = raw_data
    return raw_data

async def call_verifier(question: str, tool_context: ToolContext):
    raw_data = tool_context.state.get("raw_data", "No data found.")
    agent_tool = AgentTool(agent=verifier_agent)
    verified_data = await agent_tool.run_async(args={"request": f"Verify this data: {raw_data}"}, tool_context=tool_context)
    tool_context.state["verified_data"] = verified_data
    return verified_data

async def call_analyzer(question: str, tool_context: ToolContext):
    verified_data = tool_context.state.get("verified_data", "No data found.")
    agent_tool = AgentTool(agent=analyzer_agent)
    analysis = await agent_tool.run_async(args={"request": f"Analyze impacts for: {verified_data}"}, tool_context=tool_context)
    tool_context.state["analysis"] = analysis
    return analysis

async def call_advisor(question: str, tool_context: ToolContext):
    analysis = tool_context.state.get("analysis", "No analysis found.")
    agent_tool = AgentTool(agent=advisor_agent)
    suggestions = await agent_tool.run_async(args={"request": f"Give solutions for: {analysis}"}, tool_context=tool_context)
    return suggestions

#3. The Master Orchestrator

root_agent = Agent(
    name="climate_orchestrator",
    model="gemini-2.5-flash",
    description="System: Climate-Multi-Agent-Orchestrator | Architecture: Pipeline-Graph | Version: 2.1.0",
    tools=[call_retriever, call_verifier, call_analyzer, call_advisor],
    instruction="""
    You are a Master Climate AI System. You must guide the user's query sequentially through your tools:
    1. First, call `call_retriever` to search the web.
    2. Second, call `call_verifier` to sanitize and check the information.
    3. Third, call `call_analyzer` to determine environmental impacts.
    4. Fourth, call `call_advisor` to collect actionable solutions.
    5. Summarize the outputs neatly for the user.
    """
)
