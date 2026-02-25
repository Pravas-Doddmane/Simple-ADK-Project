import asyncio
import os
from dotenv import load_dotenv

# Load environment variables first
load_dotenv('ac_orchestrator/.env')

from ac_orchestrator.agent import orchestrate_ac_control


async def main():
    """Main entry point for AC Orchestrator"""
    print("=" * 60)
    print("AC Control Orchestrator")
    print("=" * 60)
    print("\nType 'exit' or 'quit' to stop\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\nGoodbye!")
                break
            
            if not user_input:
                continue
            
            print("\nProcessing...\n")
            
            # Run the orchestrator
            result = await orchestrate_ac_control(user_input)
            
            # Display response
            print("-" * 60)
            print(f"Status: {result.get('status', 'unknown')}")
            print(f"Response: {result.get('response', 'No response')}")
            print(f"\nMetrics:")
            for key, value in result.get('metrics', {}).items():
                print(f"  {key}: {value}s")
            print("-" * 60)
            print()
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            import traceback
            traceback.print_exc()
            print()


if __name__ == "__main__":
    asyncio.run(main())
