"""Two challenges: terminal login (puzzle) and breaker panel (obstacle)."""

from engine import state as st
from security.security import audit, get_choice

PASSWORD = "ORCHID"
MAX_TRIES = 3


def terminal_challenge(state):
    """Guess the password in 3 tries. Hint: SECTOR or Dr. Chen's note."""
    print("\nThe terminal asks for a password (5-6 letters).")
    for attempt in range(1, MAX_TRIES + 1):
        guess = input("Password: ").strip().upper()
        if guess == PASSWORD:
            state["terminal_unlocked"] = True
            print("ACCESS GRANTED.")
            audit("CHALLENGE_ATTEMPT",
                  "Puzzle=TerminalLogin - SUCCESS - Attempts=" + str(attempt))
            return True
        print("ACCESS DENIED.")
        audit("CHALLENGE_ATTEMPT",
              "Puzzle=TerminalLogin - FAIL - Attempts=" + str(attempt))
    print("The terminal locks you out.")
    return False


def power_challenge(state):
    """Finish the sequence 2, 4, 8, 16, ? to set the breakers (3 tries)."""
    if not st.remove_item(state, "Fuse"):
        print("You need a fuse.")
        audit("CHALLENGE_ATTEMPT", "Puzzle=BreakerPanel - FAIL - Reason=NO_FUSE")
        return False
    print("\nThe panel shows a sequence: 2, 4, 8, 16, ?")
    for attempt in range(1, MAX_TRIES + 1):
        guess = get_choice(1, 999, "Next number: ")
        if guess == 32:
            state["power_restored"] = True
            print("The lights hum back on. A hatch opens.")
            audit("CHALLENGE_ATTEMPT",
                  "Puzzle=BreakerPanel - SUCCESS - Attempts=" + str(attempt))
            return True
        print("The panel buzzes.")
        audit("CHALLENGE_ATTEMPT",
              "Puzzle=BreakerPanel - FAIL - Attempts=" + str(attempt))
    st.add_item(state, "Fuse")  # give the fuse back so the player can retry
    print("The panel resets. You get your fuse back.")
    return False
