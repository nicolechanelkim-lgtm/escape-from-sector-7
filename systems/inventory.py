"""Items and their purposes (Story + Gameplay Systems)."""

from engine import state as st

ITEMS = {
    "Keycard": "Unlocks the loading bay exit door.",
    "Medkit": "Heals an injured person. Useful as a trade.",
    "Wrench": "Frees trapped people and stuck panels.",
    "Fuse": "Needed to restore power at the breaker panel.",
    "Code Note": "Holds the terminal password.",
}


def use_item(state, item):
    """Consume a one-use item. Returns True if the player had it."""
    return st.remove_item(state, item)


def describe(item):
    return ITEMS.get(item, "Unknown item.")
