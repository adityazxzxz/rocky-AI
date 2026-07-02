from enum import Enum


class State(Enum):

    IDLE = "Idle"

    LISTENING = "Listening"

    THINKING = "Thinking"

    SPEAKING = "Speaking"

    ERROR = "Error"