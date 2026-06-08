from rapidfuzz import fuzz

# ==========================
# COMMAND PATTERNS
# ==========================

COMMANDS = {

    "youtube": [
        "open youtube",
        "launch youtube",
        "start youtube",
        "youtube please",
        "go to youtube"
    ],

    "gmail": [
        "open gmail",
        "launch gmail",
        "start gmail",
        "go to gmail"
    ],

    "whatsapp": [
        "open whatsapp",
        "launch whatsapp",
        "start whatsapp",
        "open whatsapp web"
    ],

    "teams": [
        "open teams",
        "launch teams",
        "start microsoft teams"
    ],

    "calculator": [
        "open calculator",
        "start calculator",
        "launch calculator"
    ],

    "notepad": [
        "open notepad",
        "launch notepad",
        "start notepad"
    ],

    "files": [
        "open files",
        "open explorer",
        "open file explorer"
    ]
}

# ==========================
# DETECT COMMAND
# ==========================

def detect_command(user_input):

    user_input = user_input.lower()

    best_match = None

    highest_score = 0

    for command, phrases in COMMANDS.items():

        for phrase in phrases:

            score = fuzz.partial_ratio(
                user_input,
                phrase
            )

            if score > highest_score:

                highest_score = score

                best_match = command

    # THRESHOLD
    if highest_score >= 70:

        return best_match

    return None