# AC Control Orchestrator

An intelligent AC (Air Conditioner) control system using Google ADK agents.

## Features

- **Intent Classification**: Automatically detects if user input is AC-related
- **Natural Language Control**: Control AC using natural language commands
- **Multi-Agent Architecture**: Separate agents for classification and control
- **Performance Metrics**: Track execution time for each operation

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure your Google API key in `ac_orchestrator/.env`:
```
GOOGLE_GENAI_USE_VERTEXAI=0
GOOGLE_API_KEY=your_api_key_here
```

## Usage

Run the orchestrator:
```bash
python main.py
```

### Example Commands

- "Turn on the AC"
- "Set temperature to 22"
- "I feel cold" (increases temperature by 2)
- "I feel hot" (decreases temperature by 2)
- "Turn off the AC"
- "Increase temperature by 3"

## Architecture

The orchestrator uses Google ADK's Runner pattern:

```
main.py
└── orchestrate_ac_control()
    ├── classifier_runner → ClassifierAgent
    │   └── Determines if input is AC-related
    └── controller_runner → ControllerAgent
        └── Executes AC control commands
            └── control_ac tool
```

## Project Structure

```
ac_orchestrator/
├── agent.py                    # Main orchestration logic
├── agents/
│   ├── classifier_agent.py     # Intent classification
│   └── controller_agent.py     # AC control logic
├── tools/
│   └── ac_tools.py            # AC control tool (mock implementation)
└── .env                        # API configuration
main.py                         # Entry point
test_orchestrator.py            # Test script
requirements.txt                # Dependencies
```

## How It Works

1. User input is sent to the classifier agent via a Runner
2. Classifier determines if it's an AC-related command
3. If yes, the controller agent processes the command
4. Controller agent uses the `control_ac` tool to execute actions
5. Results and metrics are returned to the user

## AC State

The system maintains a mock AC state with:
- Power status (ON/OFF)
- Temperature (default: 24°C)

## Available Actions

- `TURN_ON`: Turn the AC on
- `TURN_OFF`: Turn the AC off
- `SET_TEMP`: Set specific temperature
- `INCREASE_TEMP`: Increase temperature by value
- `DECREASE_TEMP`: Decrease temperature by value
