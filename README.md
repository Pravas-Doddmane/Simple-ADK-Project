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

### Running in Terminal (CLI Mode)

Run the interactive command-line interface:
```bash
python main.py
```

This starts an interactive session where you can type commands directly. Type `exit`, `quit`, or press `Ctrl+C` to stop.

### Running Tests

Run the automated test suite:
```bash
python test_orchestrator.py
```

This executes predefined test cases and displays results with performance metrics.

### Running as Web Server

To run the orchestrator as a web API, you'll need to create a web server wrapper. Here's a simple example using Flask:

1. Install Flask:
```bash
pip install flask
```

2. Create `web_server.py`:
```python
from flask import Flask, request, jsonify
import asyncio
from ac_orchestrator import orchestrate_ac_control

app = Flask(__name__)

@app.route('/control', methods=['POST'])
def control():
    data = request.json
    user_input = data.get('command', '')
    user_id = data.get('user_id', 'web_user')
    
    result = asyncio.run(orchestrate_ac_control(user_input, user_id))
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
```

3. Run the web server:
```bash
python web_server.py
```

4. Test with curl or Postman:
```bash
curl -X POST http://localhost:5000/control \
  -H "Content-Type: application/json" \
  -d '{"command": "Turn on the AC", "user_id": "user123"}'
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
