import customtkinter as ctk
import threading
import pyttsx3

# ==========================
# APP THEME
# ==========================

ctk.set_appearance_mode("dark")

ctk.set_default_color_theme("blue")

# ==========================
# VOICE ENGINE
# ==========================

engine = pyttsx3.init()

engine.setProperty('rate', 170)

# ==========================
# SPEAK FUNCTION
# ==========================

def _speak(text):

    engine.say(text)

    engine.runAndWait()

def speak(text):

    threading.Thread(
        target=_speak,
        args=(text,),
        daemon=True
    ).start()

# ==========================
# CREATE GUI
# ==========================

def create_gui(send_callback):

    root = ctk.CTk()

    root.title("Vyshnavi AI Assistant")

    root.geometry("1000x650")

    # ==========================
    # SIDEBAR
    # ==========================

    sidebar = ctk.CTkFrame(
        root,
        width=200,
        corner_radius=0
    )

    sidebar.pack(
        side="left",
        fill="y"
    )

    title_label = ctk.CTkLabel(
        sidebar,
        text="AI Assistant",
        font=("Arial", 24, "bold")
    )

    title_label.pack(
        pady=30
    )

    info_label = ctk.CTkLabel(
        sidebar,
        text=(
            "Features:\n\n"
            "• Smart Commands\n"
            "• Memory System\n"
            "• Resume Analyzer\n"
            "• Job Assistant\n"
            "• Screenshot Tool\n"
            "• Voice Assistant"
        ),
        justify="left",
        font=("Arial", 14)
    )

    info_label.pack(
        padx=20,
        pady=20
    )

    # ==========================
    # MAIN AREA
    # ==========================

    main_frame = ctk.CTkFrame(root)

    main_frame.pack(
        side="right",
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    # ==========================
    # CHAT AREA
    # ==========================

    chat_area = ctk.CTkTextbox(
        main_frame,
        font=("Consolas", 15),
        wrap="word"
    )

    chat_area.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    # ==========================
    # INPUT FRAME
    # ==========================

    input_frame = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    input_frame.pack(
        fill="x",
        padx=10,
        pady=10
    )

    # ==========================
    # ENTRY BOX
    # ==========================

    entry = ctk.CTkEntry(
        input_frame,
        height=45,
        font=("Arial", 15),
        placeholder_text="Type your command..."
    )

    entry.pack(
        side="left",
        fill="x",
        expand=True,
        padx=(0, 10)
    )

    # ==========================
    # SEND BUTTON
    # ==========================

    send_button = ctk.CTkButton(
        input_frame,
        text="Send",
        width=100,
        height=45,
        command=lambda: send_callback(
            entry,
            chat_area,
            root
        )
    )

    send_button.pack(
        side="right",
        padx=5
    )

    # ==========================
    # VOICE BUTTON
    # ==========================

    voice_button = ctk.CTkButton(
        input_frame,
        text="🎤",
        width=60,
        height=45,
        fg_color="green",
        hover_color="darkgreen",
        command=lambda: send_callback(
            entry,
            chat_area,
            root,
            voice_mode=True
        )
    )

    voice_button.pack(
        side="right",
        padx=5
    )

    # ==========================
    # ENTER KEY SUPPORT
    # ==========================

    root.bind(
        "<Return>",
        lambda event: send_callback(
            entry,
            chat_area,
            root
        )
    )

    return root, entry, chat_area