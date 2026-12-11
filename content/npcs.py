"""Five NPCs. Each is f(state) -> None (the choice's "next" then applies)."""

from engine import state as st
from security.security import audit, get_choice


def _talk(name):
    audit("NPC_TALK", "NPC=" + name)


def guard_marcus(state):
    """Guard Marcus is hurt. Trade a Medkit for the Keycard."""
    _talk("Marcus")
    if st.has_item(state, "Keycard"):
        print('Marcus: "Go on, get out of here."')
        return None
    print('Marcus clutches his arm. "Keycard? Not for free."')
    print("1. Ask for the keycard\n2. Offer him a Medkit\n3. Walk away")
    pick = get_choice(1, 3)
    if pick == 1:
        print('Marcus: "Not a chance."')
    elif pick == 2:
        if st.remove_item(state, "Medkit"):
            st.add_item(state, "Keycard")
            print('Marcus: "Thank you. Take this."  (You got the Keycard)')
            audit("ITEM_USED", "Item=Medkit - Result=KeycardTrade")
        else:
            print("You have no Medkit.")
    return None


def janitor_rosa(state):
    """Janitor Rosa hands over a Medkit."""
    _talk("Rosa")
    if st.has_flag(state, "rosa_helped"):
        print('Rosa: "I already gave you mine."')
        return None
    print('Rosa: "You look lost."')
    print("1. Ask for help\n2. Leave")
    if get_choice(1, 2) == 1:
        st.add_item(state, "Medkit")
        st.set_flag(state, "rosa_helped")
        print("Rosa gives you a Medkit.")
    return None


def sector_ai(state):
    """SECTOR, the facility AI, gives a clue about the password."""
    _talk("SECTOR")
    print('SECTOR: "Staff use the flower on the lobby sign as a password."')
    print('SECTOR: "It is an ORCHID... I did not say that."')
    st.set_flag(state, "heard_hint")
    return None


def scientist_chen(state):
    """Dr. Chen is trapped. Free her with a Wrench to get the Code Note."""
    _talk("Chen")
    if st.has_flag(state, "chen_saved"):
        print('Chen: "Hurry, the tunnel is that way."')
        return None
    print("Dr. Chen is pinned under a fallen shelf.")
    print("1. Free her with the Wrench\n2. Leave")
    if get_choice(1, 2) == 1:
        if st.remove_item(state, "Wrench"):
            st.set_flag(state, "chen_saved")
            st.add_item(state, "Code Note")
            print('Chen: "Thank you! Take my note, it has the login."')
            audit("ITEM_USED", "Item=Wrench - Result=ChenFreed")
        else:
            print("You need a tool to lift the shelf.")
    return None


def tech_dale(state):
    """Technician Dale gives a Fuse for the breaker panel."""
    _talk("Dale")
    if st.has_flag(state, "dale_helped"):
        print('Dale: "Good luck with that panel."')
        return None
    print('Dale: "The panel needs a fuse. I have a spare."')
    print("1. Ask for the fuse\n2. Leave")
    if get_choice(1, 2) == 1:
        st.add_item(state, "Fuse")
        st.set_flag(state, "dale_helped")
        print("Dale hands you a Fuse.")
    return None
