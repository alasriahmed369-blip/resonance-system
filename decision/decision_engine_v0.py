def classify_signal(signal):
    signal = signal.lower()

    if signal == "pulse":
        meaning = "alignment"

    elif signal == "drift":
        meaning = "imbalance"

    elif signal in ["hello", "hi", "hey"]:
        meaning = "greeting"

    elif "?" in signal:
        meaning = "question"

    elif len(signal.split()) > 5:
        meaning = "idea"

    else:
        meaning = "unclear"

    print(f"Decision Engine received signal: {signal}")
    print(f"Meaning classified as: {meaning}")

    return meaning
