from datetime import datetime

def execute(command):

    if "time" in command:
        return f"The time is {datetime.now().strftime('%I:%M %p')}"

    return None