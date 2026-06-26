from listener import listen
from command_router import process
from tts import speak

while True:

    command = listen()

    if command is None:
        continue

    response = process(command)

    speak(response)