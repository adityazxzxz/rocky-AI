history = []


def add(role, text):

    history.append(
        {
            "role": role,
            "text": text,
        }
    )


def get():

    return history


def clear():

    history.clear()