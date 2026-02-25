import time

# Mock AC state
AC_STATE = {
    "power": "OFF",
    "temperature": 24
}

def control_ac(action: str, value: int = None) -> dict:
    """
    Controls AC device (mock implementation).
    """
    start_time = time.time()

    if action == "TURN_ON":
        AC_STATE["power"] = "ON"

    elif action == "TURN_OFF":
        AC_STATE["power"] = "OFF"

    elif action == "SET_TEMP":
        AC_STATE["temperature"] = value

    elif action == "INCREASE_TEMP":
        AC_STATE["temperature"] += value

    elif action == "DECREASE_TEMP":
        AC_STATE["temperature"] -= value

    else:
        return {"status": "error", "message": "Invalid action"}

    end_time = time.time()

    return {
        "status": "success",
        "ac_state": AC_STATE,
        "execution_time": round(end_time - start_time, 4)
    }