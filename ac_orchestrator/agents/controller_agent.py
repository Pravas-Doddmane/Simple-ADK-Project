import os
from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from ac_orchestrator.tools.ac_tools import control_ac

# Load environment variables from .env file in ac_orchestrator directory
env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(env_path)

controller_agent = Agent(
    # LLM Model (Large Language Model - more capable but higher cost)
    # model='gemini-2.5-flash',
    # SLM Model (Small Language Model - faster and more cost-effective for simple control tasks)
    model='gemini-2.5-flash-lite',
    name='controller_agent',
    description="Controls AC based on user input.",
    instruction="""
You are an AC controller agent. Interpret user commands and call the control_ac tool.

Available actions:
- TURN_ON: Turn the AC on
- TURN_OFF: Turn the AC off
- SET_TEMP: Set temperature to a specific value (provide value parameter)
- INCREASE_TEMP: Increase temperature by a value (provide value parameter)
- DECREASE_TEMP: Decrease temperature by a value (provide value parameter)

Examples:
- "Turn on the AC" → control_ac(action="TURN_ON")
- "Set temperature to 22" → control_ac(action="SET_TEMP", value=22)
- "I feel cold" → control_ac(action="INCREASE_TEMP", value=2)
- "I feel hot" → control_ac(action="DECREASE_TEMP", value=2)
- "Increase temperature by 3" → control_ac(action="INCREASE_TEMP", value=3)

Always call the control_ac tool with appropriate action and value parameters.
After calling the tool, provide a friendly response to the user about what was done.
""",
    tools=[control_ac],
)