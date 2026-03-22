from gateway.gateway_layer_v0 import enter_gateway
from response.response_engine_v0 import respond
from imagination.imagination_engine_v0 import imagine
from wisdom.wisdom_engine_v0 import generate_insight
from logs.system_log_v0 import log_event
from decision.decision_engine_v0 import classify_signal

def main():
    print("Resonance System: entry gate is alive.")
    print("Type a signal. Type 'exit' to stop.\n")

    while True:
        user_signal = input("Enter signal for system: ")

        if user_signal.lower() == "exit":
            print("Closing Resonance System.")
            break

        print(f"Signal received: {user_signal}")
        log_event(f"Signal received: {user_signal}")

        meaning = classify_signal(user_signal)
        print(f"[pulse] classified as: {meaning}")
       
        if meaning == "greeting":
            print("[pulse] type: safe / known")

        elif meaning == "unclear":
            print("[pulse] type: unclear / requires attention")
            print("[boundary] unclear signal — holding before deeper processing")
            continue

        enter_gateway(user_signal)
        imagine(user_signal)
        generate_insight(user_signal)
        respond(user_signal)
        print("\n--- pulse complete ---\n")

        print()


if __name__ == "__main__":
    main()
