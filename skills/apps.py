import subprocess

from data.app_loader import Apps

def execute(command):

    if "open" in command:
        app = command.split("open ")[1].strip()

        if app in Apps:
            subprocess.Popen(Apps[app])
            return f"Opening {app}"

    