from backend.local_ai import ask_local_ai

from backend.memory import remember, recall

from backend.command_engine import detect_command

from backend.automation import *

from backend.resume_analyzer import analyze_resume

from backend.screenshot import take_screenshot

# ==========================
# ASSISTANT ENGINE
# ==========================

class AssistantEngine:

    def __init__(self):

        pass

    # ==========================
    # PROCESS MESSAGE
    # ==========================

    def process(self, message):

        message = message.lower().strip()

        # ==========================
        # MEMORY SYSTEM
        # ==========================

        if message.startswith("remember"):

            try:

                # REMOVE "remember"
                memory_text = message.replace(
                    "remember",
                    ""
                ).strip()

                # SPLIT KEY + VALUE
                key, value = memory_text.split(
                    "is",
                    1
                )

                key = key.strip()

                value = value.strip()

                return remember(
                    key,
                    value
                )

            except:

                return (
                    "Please use format:\n"
                    "remember favorite tool is Power BI"
                )

        # ==========================
        # RECALL MEMORY
        # ==========================

        elif (
            "what is my" in message
            or "what's my" in message
        ):

            try:

                key = (
                    message
                    .replace("what is my", "")
                    .replace("what's my", "")
                    .strip()
                )

                return recall(key)

            except:

                return (
                    "I couldn't understand."
                )

        # ==========================
        # SMART COMMANDS
        # ==========================

        command = detect_command(message)

        # ==========================
        # OPEN YOUTUBE
        # ==========================

        if command == "youtube":

            return open_youtube()

        # ==========================
        # OPEN GOOGLE
        # ==========================

        elif command == "google":

            return open_google()

        # ==========================
        # OPEN GMAIL
        # ==========================

        elif command == "gmail":

            return open_gmail()

        # ==========================
        # OPEN WHATSAPP
        # ==========================

        elif command == "whatsapp":

            return open_whatsapp()

        # ==========================
        # OPEN LINKEDIN
        # ==========================

        elif command == "linkedin":

            return open_linkedin()

        # ==========================
        # OPEN CHATGPT
        # ==========================

        elif command == "chatgpt":

            return open_chatgpt()

        # ==========================
        # OPEN CALCULATOR
        # ==========================

        elif command == "calculator":

            return open_calculator()

        # ==========================
        # OPEN NOTEPAD
        # ==========================

        elif command == "notepad":

            return open_notepad()

        # ==========================
        # OPEN FILE EXPLORER
        # ==========================

        elif command == "explorer":

            return open_explorer()

        # ==========================
        # SCREENSHOT
        # ==========================

        elif "screenshot" in message:

            return take_screenshot()

        # ==========================
        # RESUME ANALYZER
        # ==========================

        elif "resume" in message:

            return analyze_resume(
                "resume.pdf"
            )

        # ==========================
        # JOB SEARCH
        # ==========================

        elif "job" in message:

            search_term = (
                message
                .replace("find", "")
                .replace("jobs", "")
                .replace("job", "")
                .strip()
            )

            return (
                f"Searching jobs for "
                f"{search_term}"
            )

        # ==========================
        # GREETINGS
        # ==========================

        elif (
            "hello" in message
            or "hi" in message
            or "hey" in message
        ):

            return (
                "Hello Vyshnavi! "
                "How can I help you today?"
            )

        # ==========================
        # EXIT
        # ==========================

        elif (
            "bye" in message
            or "exit" in message
        ):

            return "Goodbye!"

        # ==========================
        # DEFAULT AI RESPONSE
        # ==========================

        else:

            return ask_local_ai(message)