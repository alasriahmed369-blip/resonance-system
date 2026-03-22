def analyze(signal):
    signal = signal.lower()

    if "lost" in signal or "confused" in signal:
        return "Signal shows uncertainty."
    elif "alignment" in signal or "peace" in signal:
        return "Signal shows alignment."
    else:
        return "Signal detected but meaning unclear."


def reflect(analysis):
    return f"Reflection: {analysis}"


def ask(signal):
    signal = signal.lower()

    if "lost" in signal or "confused" in signal:
        return "Question: What part feels most unclear right now?"
    elif "alignment" in signal or "peace" in signal:
        return "Question: What is helping you stay aligned?"
    else:
        return "Question: What do you want this signal to become?"


def guide(signal):
    signal = signal.lower()

    if "lost" in signal or "confused" in signal:
        return "Guidance: Start with one honest next step."
    elif "alignment" in signal or "peace" in signal:
        return "Guidance: Protect the state you are in."
    else:
        return "Guidance: Observe the signal before acting."


def respond(signal):

    analysis = analyze(signal)
    reflection = reflect(analysis)
    question = ask(signal)
    guidance = guide(signal)

    print("Analysis:", analysis)
    print(reflection)
    print(question)
    print(guidance)
