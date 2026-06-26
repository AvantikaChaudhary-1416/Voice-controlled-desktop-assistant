from skills import greetings
from skills import time_skill
from skills import apps
from skills import systems

skills = [
    greetings,
    time_skill,
    apps,
    systems
]

def process(command):

    for skill in skills:

        response = skill.execute(command)

        if response is not None:
            return response

    return "Sorry, I don't know how to do that."