import subprocess
import psutil

def execute(command):

    if "shutdown" in command:
        subprocess.run(["shutdown", "/s", "/t", "0"])
        return "Shutting down the system."
    
    elif "restart" in command:
        subprocess.run(["shutdown", "/r", "/t", "0"])
        return "Restarting the system."
    
    elif "battery" in command:
        battery = psutil.sensors_battery()
        if battery is not None:
            print(battery)
            return f"The battery is {battery.percent}%"
        
        else:
            return "Battery information is not available."
        
    return None