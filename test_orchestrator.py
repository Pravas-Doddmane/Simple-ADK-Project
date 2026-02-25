import asyncio
from ac_orchestrator.agent import orchestrate_ac_control


async def test_commands():
    """Test various AC control commands"""
    
    test_cases = [
        "Turn on the AC",
        "Set temperature to 22",
        "I feel cold",
        "What's the weather like?",  # Non-AC command
        "Turn off the AC"
    ]
    
    print("=" * 60)
    print("Testing AC Orchestrator")
    print("=" * 60)
    
    for i, command in enumerate(test_cases, 1):
        print(f"\n[Test {i}] Input: {command}")
        print("-" * 60)
        
        try:
            result = await orchestrate_ac_control(command, user_id=f"test_user_{i}")
            print(f"Status: {result.get('status')}")
            print(f"Response: {result.get('response')}")
            print(f"Metrics: {result.get('metrics')}")
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()
        
        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(test_commands())
