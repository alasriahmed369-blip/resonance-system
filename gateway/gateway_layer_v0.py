from decision.decision_logic_v0 import decide_state

def enter_gateway(signal):
    print(f"Gateway received signal: {signal}")

    state = decide_state(signal)

    if state == "A":
        route = "Earth A"
        print("Routing to ID A → Earth A")
    else:
        route = "Earth B"
        print("Routing to ID B → Earth B")

    log_line = f"signal: {signal} -> {route}\n"

    with open("resonance_system/logs/system_log.txt", "a") as log:
        log.write(log_line)

    return route
