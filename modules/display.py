from modules.state import State


def show(state):

    print("\033c", end="")

    print("=" * 60)

    print("ROCKY AI ASSISTANT")

    print("=" * 60)

    print()

    print(f"Status : {state.value}")

    print()