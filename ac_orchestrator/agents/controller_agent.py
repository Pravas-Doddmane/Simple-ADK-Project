from google.adk.agents.llm_agent import Agent
from ac_orchestrator.tools.ac_tools import control_ac

controller_agent = Agent(
    model='gemini-3-flash-preview',
    name='controller_agent',
    description="Controls AC based on user input.",
    instruction="""
    You are an AC controller.

    Interpret the user command and call the tool:
    control_ac(action, value)

    Actions:
    - TURN_ON
    - TURN_OFF
    - SET_TEMP
    - INCREASE_TEMP
    - DECREASE_TEMP

    If user says:
    "I feel cold" → increase temperature by 2
    "I feel hot" → decrease temperature by 2

    Always call the tool.
    """,
    tools=[control_ac],
)