from pulse.pulse_engine_v0 import pulse_check


def decide_state(signal):
    print(f"Decision Engine received signal: {signal}")
   
    pulse = pulse_check(signal)

    if pulse == "stable":
        return "A"
    else:
        return "B"
