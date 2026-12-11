"""Story scenes as data. 3 paths, 3 endings, 5+ locations."""

from content.npcs import (guard_marcus, janitor_rosa, sector_ai,
                          scientist_chen, tech_dale)

SCENES = {
    "start": {
        "title": "Lockdown",
        "text": ("You wake in a locked research facility. Emergency lights "
                 "flash and an alarm loops. You must escape."),
        "choices": [
            {"text": "Search the offices for a keycard", "next": "offices"},
            {"text": "Head to the server room terminal", "next": "server_room"},
            {"text": "Follow a voice calling for help", "next": "lab"},
        ],
    },
    "offices": {
        "title": "Offices",
        "text": "Desks, scattered papers, and a guard slumped by the door.",
        "choices": [
            {"text": "Talk to Janitor Rosa", "action": janitor_rosa},
            {"text": "Talk to Guard Marcus", "action": guard_marcus},
            {"text": "Go to the loading bay door",
             "requires_item": "Keycard", "next": "ending_loading_bay"},
            {"text": "Go back", "next": "start"},
        ],
    },
    "server_room": {
        "title": "Server Room",
        "text": "Racks hum. One terminal glows, waiting for a login.",
        "choices": [
            {"text": "Talk to SECTOR, the facility AI", "action": sector_ai},
            {"text": "Log in to the terminal", "challenge": "terminal",
             "on_fail": "server_room", "next": "control_room"},
            {"text": "Go back", "next": "start"},
        ],
    },
    "control_room": {
        "title": "Control Room",
        "text": "The map shows one alarm zone you can disable.",
        "choices": [
            {"text": "Disable the zone and use the checkpoint",
             "set_flags": {"alarm_disabled": True},
             "next": "ending_checkpoint"},
            {"text": "Go back", "next": "server_room"},
        ],
    },
    "lab": {
        "title": "Research Lab",
        "text": "A scientist is trapped nearby. A tunnel door is to the east.",
        "choices": [
            {"text": "Talk to Dr. Chen", "action": scientist_chen},
            {"text": "Go to the maintenance area", "next": "maintenance"},
            {"text": "Go back", "next": "start"},
        ],
    },
    "maintenance": {
        "title": "Maintenance Area",
        "text": "Pipes, tools, and a dead breaker panel by a tunnel hatch.",
        "choices": [
            {"text": "Pick up a Wrench", "give_item": "Wrench"},
            {"text": "Talk to Technician Dale", "action": tech_dale},
            {"text": "Restore power at the breaker panel",
             "requires_item": "Fuse", "challenge": "power",
             "on_fail": "maintenance", "next": "ending_tunnel"},
            {"text": "Go back to the lab", "next": "lab"},
        ],
    },
    "ending_loading_bay": {
        "title": "Loading Bay",
        "text": "The keycard clicks. You slip out through the loading bay.",
        "ending": "Loading Bay Escape",
    },
    "ending_checkpoint": {
        "title": "Checkpoint",
        "text": "The checkpoint opens for you. Nobody stops you.",
        "ending": "Checkpoint Escape",
    },
    "ending_tunnel": {
        "title": "Maintenance Tunnel",
        "text": "The hatch opens. You crawl out into cold night air.",
        "ending": "Maintenance Tunnel Escape",
    },
}
