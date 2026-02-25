import time
from google.adk.agents.llm_agent import Agent
from ac_orchestrator.agents.classifier_agent import classifier_agent
from ac_orchestrator.agents.controller_agent import controller_agent


class OrchestratorAgent(Agent):

    async def run(self, user_input: str):

        overall_start = time.time()

        # Step 1: Classification
        classification_start = time.time()
        classification_result = await classifier_agent.run(user_input)
        classification_end = time.time()

        if '"is_ac_command": true' in str(classification_result):

            control_start = time.time()
            control_result = await controller_agent.run(user_input)
            control_end = time.time()

            overall_end = time.time()

            return {
                "final_response": control_result,
                "metrics": {
                    "classification_time": round(classification_end - classification_start, 4),
                    "control_time": round(control_end - control_start, 4),
                    "total_time": round(overall_end - overall_start, 4)
                }
            }

        else:
            overall_end = time.time()
            return {
                "status": "false",
                "reason": "Not an AC control command",
                "metrics": {
                    "classification_time": round(classification_end - classification_start, 4),
                    "total_time": round(overall_end - overall_start, 4)
                }
            }


# 🚨 THIS IS THE IMPORTANT PART
root_agent = OrchestratorAgent(
    name="ac_orchestrator_root",
    model="gemini-3-flash-preview",
    description="AC Control Orchestrator Agent"
)