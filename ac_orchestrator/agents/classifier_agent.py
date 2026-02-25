import os
from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent

# Load environment variables from .env file in ac_orchestrator directory
env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(env_path)

classifier_agent = Agent(
    # LLM Model (Large Language Model - more capable but higher cost)
    # model="gemini-2.5-flash",
    # SLM Model (Small Language Model - faster and more cost-effective for classification)
    model="gemini-2.5-flash-lite",
    name="classifier_agent",
    description="Determines whether input is AC-related.",
    instruction="""
You are an intent classifier for AC (Air Conditioner) control commands.

Analyze the user input and determine if it's related to controlling an air conditioner.

AC-related commands include:
- Turning AC on/off
- Setting temperature
- Adjusting temperature (increase/decrease)
- Feeling hot/cold (implies temperature adjustment)

If the input is AC-related, respond EXACTLY with: AC_COMMAND
If not AC-related, respond EXACTLY with: NOT_AC_COMMAND

Respond with ONLY one of those two strings, nothing else.
"""
)