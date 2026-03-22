def generate_insight(signal, history_path="resonance_system/logs/system_log.txt"):
    signal_lower = signal.lower()

    try:
        with open(history_path, "r") as log_file:
            history = log_file.readlines()
    except FileNotFoundError:
        history = []

    matched_before = False
    alignment_count = 0
    uncertainty_count = 0

    for line in history:
        line_lower = line.lower()

        if signal_lower in line_lower:
            matched_before = True

        if "alignment" in line_lower or "earth a" in line_lower:
            alignment_count += 1

        if "lost" in line_lower or "confused" in line_lower or "uncertainty" in line_lower:
            uncertainty_count += 1

    if matched_before:
        insight = "Wisdom: This signal has appeared before. Notice the pattern, not just the moment."
    elif "alignment" in signal_lower:
        insight = "Wisdom: Alignment is not random. Something in your way of moving is supporting it."
    elif "lost" in signal_lower or "confused" in signal_lower:
        insight = "Wisdom: Uncertainty can be a transition state, not a final state."
    elif alignment_count > uncertainty_count:
        insight = "Wisdom: Recent signals suggest movement toward alignment."
    else:
        insight = "Wisdom: Stay with the signal long enough to understand its direction."

    print(insight)
