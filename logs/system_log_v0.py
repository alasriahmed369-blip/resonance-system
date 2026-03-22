import datetime

LOG_FILE = "system_log.txt"

def log_event(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} | {message}\n"

    print(f"System Log: {message}")

    with open(LOG_FILE, "a") as file:
        file.write(log_entry)
