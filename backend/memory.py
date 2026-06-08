from backend.database import (
    save_memory,
    get_memory
)

# ==========================
# REMEMBER
# ==========================

def remember(key, value):

    save_memory(
        key,
        value
    )

    return (
        f"I will remember that your "
        f"{key} is {value}"
    )

# ==========================
# RECALL
# ==========================

def recall(key):

    value = get_memory(key)

    if value:

        return (
            f"Your {key} is {value}"
        )

    return (
        f"I don't remember your {key}"
    )