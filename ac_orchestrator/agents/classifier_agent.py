from google.adk.agents.llm_agent import Agent

classifier_agent = Agent(
    model="gemini-3-flash-preview",
    name="classifier_agent",
    description="Determines whether input is AC-related.",
    instruction="""
You are an intent classifier.

If the user input is related to AC control,
respond EXACTLY with: AC_COMMAND

If not related to AC control,
respond EXACTLY with: NOT_AC_COMMAND

Respond with ONLY one of those two strings.
"""
)