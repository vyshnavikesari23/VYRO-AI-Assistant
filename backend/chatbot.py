import random
import datetime

def ask_ai(question):

    question = question.lower()

    # Greetings
    if any(word in question for word in ["hi", "hello", "hey"]):

        return random.choice([
            "Hello Vyshnavi!",
            "Hi! How can I help you?",
            "Hey there!"
        ])

    # Time
    elif "time" in question:

        current_time = datetime.datetime.now().strftime("%I:%M %p")

        return f"The current time is {current_time}"

    # Date
    elif "date" in question:

        today = datetime.datetime.now().strftime("%d %B %Y")

        return f"Today's date is {today}"

    # Python
    elif "python" in question:

        return (
            "Python is a high-level programming language "
            "used for AI, automation, web development, "
            "data science, and many other applications."
        )

    # SQL
    elif "sql" in question:

        return (
            "SQL is used to manage and query relational databases."
        )

    # Jobs
    elif "remote jobs" in question:

        return (
            "You can search remote jobs on LinkedIn, Wellfound, "
            "RemoteOK, and Indeed."
        )

    # Motivation
    elif "motivate me" in question:

        return random.choice([
            "Keep going. Your consistency will create opportunities.",
            "You are improving every day.",
            "Focus on progress, not perfection."
        ])

    # Resume
    elif "resume" in question:

        return (
            "Your resume should focus on impact, dashboards, "
            "SQL, Power BI, and business value."
        )

    # Default intelligent response
    else:

        return (
            "I understand your question, but my advanced online AI "
            "mode is currently disabled. "
            "However, I can still help with automation, "
            "opening apps, searches, resume analysis, and system tasks."
        )