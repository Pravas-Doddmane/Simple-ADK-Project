# Model Configuration

This project supports both LLM (Large Language Model) and SLM (Small Language Model) configurations.

## Current Configuration: SLM (Small Language Model)

**Active Model:** `gemini-2.5-flash-lite`

### Benefits of SLM:
- **Faster response times** - Lower latency for real-time AC control
- **Lower cost** - More cost-effective for simple control tasks
- **Sufficient capability** - Adequate for AC control classification and command execution
- **Better for production** - More suitable for high-volume, simple tasks

## Alternative Configuration: LLM (Large Language Model)

**Model:** `gemini-2.5-flash` (currently commented out)

### Benefits of LLM:
- **More capable** - Better understanding of complex or ambiguous commands
- **Better reasoning** - Can handle edge cases and unusual requests
- **More context-aware** - Better at understanding conversational context

## How to Switch Between Models

### Switch to LLM (Large Language Model):

In each agent file, uncomment the LLM model and comment the SLM model:

```python
# LLM Model (Large Language Model - more capable but higher cost)
model="gemini-2.5-flash",
# SLM Model (Small Language Model - faster and more cost-effective)
# model="gemini-2.5-flash-lite",
```

### Switch to SLM (Small Language Model):

In each agent file, uncomment the SLM model and comment the LLM model:

```python
# LLM Model (Large Language Model - more capable but higher cost)
# model="gemini-2.5-flash",
# SLM Model (Small Language Model - faster and more cost-effective)
model="gemini-2.5-flash-lite",
```

## Files to Update

When switching models, update these files:
1. `ac_orchestrator/agent.py` - Root agent
2. `ac_orchestrator/agents/classifier_agent.py` - Classifier agent
3. `ac_orchestrator/agents/controller_agent.py` - Controller agent

## Model Comparison

| Feature | SLM (flash-lite) | LLM (flash) |
|---------|------------------|-------------|
| Speed | ⚡ Faster | 🐢 Slower |
| Cost | 💰 Lower | 💰💰 Higher |
| Capability | ✅ Good | ✅✅ Better |
| Best For | Simple tasks | Complex tasks |
| Recommended For | Production AC control | Development/Testing |

## Recommendation

For this AC control orchestrator:
- **Use SLM** for production deployment (current configuration)
- **Use LLM** if you need better handling of ambiguous or complex commands
