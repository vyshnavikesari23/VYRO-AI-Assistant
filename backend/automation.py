import os
import webbrowser

def open_youtube():

    webbrowser.open("https://youtube.com")

    return "Opening YouTube"

def open_google():

    webbrowser.open("https://google.com")

    return "Opening Google"

def open_gmail():

    webbrowser.open("https://mail.google.com")

    return "Opening Gmail"

def open_whatsapp():

    webbrowser.open("https://web.whatsapp.com")

    return "Opening WhatsApp"

def open_linkedin():

    webbrowser.open("https://linkedin.com")

    return "Opening LinkedIn"

def open_chatgpt():

    webbrowser.open("https://chat.openai.com")

    return "Opening ChatGPT"

def open_calculator():

    os.system("calc")

    return "Opening Calculator"

def open_notepad():

    os.system("notepad")

    return "Opening Notepad"

def open_explorer():

    os.system("explorer")

    return "Opening File Explorer"

def search_google(query):

    webbrowser.open(
        f"https://www.google.com/search?q={query}"
    )

    return f"Searching for {query}"