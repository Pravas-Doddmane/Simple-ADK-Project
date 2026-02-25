import time
from google.adk.agents.llm_agent import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from ac_orchestrator.agents.classifier_agent import classifier_agent
from ac_orchestrator.agents.controller_agent import controller_agent
from ac_orchestrator.tools.ac_tools import control_ac


# Create a simple root agent that uses the control_ac tool directly
# Using SLM (Small Language Model) for cost efficiency
root_agent = Agent(
    name="ac_orchestrator_root",
    # LLM Model (Large Language Model - more capable but higher cost)
    # model="gemini-2.5-flash",
    # SLM Model (Small Language Model - faster and more cost-effective)
    model="gemini-2.5-flash-lite",
    description="AC Control Orchestrator - controls AC based on natural language commands",
    instruction="""
You are an AC (Air Conditioner) control assistant. 

When users ask you to control the AC, use the control_ac tool with the appropriate action:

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

If the user asks about something not related to AC control, politely inform them you can only help with AC control.

Always provide a friendly response after executing commands.
""",
    tools=[control_ac]
)


# Session service for managing state
session_service = InMemorySessionService()

# Runners for each agent
classifier_runner = Runner(
    agent=classifier_agent,
    app_name="ac_orchestrator",
    session_service=session_service
)

controller_runner = Runner(
    agent=controller_agent,
    app_name="ac_orchestrator",
    session_service=session_service
)


async def orchestrate_ac_control(user_input: str, user_id: str = "default_user"):
    """
    Orchestrates AC control by first classifying the input,
    then executing the appropriate control action.
    """
    overall_start = time.time()
    
    # Create unique session IDs for each step
    classifier_session_id = f"classifier_{int(time.time() * 1000)}"
    controller_session_id = f"controller_{int(time.time() * 1000)}"
    
    # Create sessions
    await session_service.create_session(
        app_name="ac_orchestrator",
        user_id=user_id,
        session_id=classifier_session_id
    )
    
    # Step 1: Classification
    classification_start = time.time()
    user_content = types.Content(role='user', parts=[types.Part(text=user_input)])
    
    classification_text = ""
    async for event in classifier_runner.run_async(
        user_id=user_id,
        session_id=classifier_session_id,
        new_message=user_content
    ):
        if event.is_final_response() and event.content and event.content.parts:
            classification_text = event.content.parts[0].text.strip()
    
    classification_end = time.time()
    
    # Check if it's an AC command
    if "AC_COMMAND" in classification_text and "NOT_AC_COMMAND" not in classification_text:
        # Create session for controller
        await session_service.create_session(
            app_name="ac_orchestrator",
            user_id=user_id,
            session_id=controller_session_id
        )
        
        # Step 2: Control the AC
        control_start = time.time()
        user_content = types.Content(role='user', parts=[types.Part(text=user_input)])
        
        control_response = ""
        async for event in controller_runner.run_async(
            user_id=user_id,
            session_id=controller_session_id,
            new_message=user_content
        ):
            if event.is_final_response() and event.content and event.content.parts:
                control_response = event.content.parts[0].text.strip()
        
        control_end = time.time()
        overall_end = time.time()
        
        return {
            "status": "success",
            "response": control_response,
            "metrics": {
                "classification_time": round(classification_end - classification_start, 4),
                "control_time": round(control_end - control_start, 4),
                "total_time": round(overall_end - overall_start, 4)
            }
        }
    else:
        overall_end = time.time()
        return {
            "status": "not_ac_command",
            "response": "I can only help with AC control commands. Please ask me to turn on/off the AC or adjust the temperature.",
            "metrics": {
                "classification_time": round(classification_end - classification_start, 4),
                "total_time": round(overall_end - overall_start, 4)
            }
        }