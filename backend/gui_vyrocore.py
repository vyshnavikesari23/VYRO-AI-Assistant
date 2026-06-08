import customtkinter as ctk
import threading
import pyttsx3

# ==========================
# THEME SETTINGS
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
# CHAT BUBBLE FUNCTIONS
# ==========================

def add_user_message(chat_area, message):

    chat_area.configure(state="normal")

    chat_area.insert(
        "end",
        f"\n\n👤 YOU\n{message}\n"
    )

    chat_area.configure(state="disabled")

    chat_area.see("end")

def add_bot_message(chat_area, message):

    chat_area.configure(state="normal")

    chat_area.insert(
        "end",
        f"\n\n🤖 VYRO\n{message}\n"
    )

    chat_area.configure(state="disabled")

    chat_area.see("end")

# ==========================
# CREATE GUI
# ==========================

def create_gui(send_callback):

    root = ctk.CTk()

    root.title("VYRO AI Assistant")

    root.geometry("1250x750")

    # ==========================
    # SIDEBAR
    # ==========================

    sidebar = ctk.CTkFrame(
        root,
        width=260,
        corner_radius=0,
        fg_color="#121212"
    )

    sidebar.pack(
        side="left",
        fill="y"
    )

    # ==========================
    # APP TITLE
    # ==========================

    logo = ctk.CTkLabel(
        sidebar,
        text="VYRO",
        font=("Arial", 38, "bold"),
        text_color="#4DA6FF"
    )

    logo.pack(
        pady=(40, 5)
    )

    subtitle = ctk.CTkLabel(
        sidebar,
        text="Personal AI Assistant",
        font=("Arial", 16),
        text_color="gray"
    )

    subtitle.pack(
        pady=(0, 30)
    )

    # ==========================
    # FEATURES TITLE
    # ==========================

    features_title = ctk.CTkLabel(
        sidebar,
        text="FEATURES",
        font=("Arial", 18, "bold"),
        text_color="white"
    )

    features_title.pack(
        anchor="w",
        padx=25,
        pady=(10, 15)
    )

    # ==========================
    # FEATURE CARDS
    # ==========================

    features = [
        "Smart Commands",
        "Memory System",
        "Voice Assistant",
        "Resume Analyzer",
        "Job Assistant",
        "Screenshot Tool",
        "Automation"
    ]

    for feature in features:

        card = ctk.CTkFrame(
            sidebar,
            fg_color="#1E1E1E",
            corner_radius=12,
            height=45
        )

        card.pack(
            fill="x",
            padx=18,
            pady=7
        )

        label = ctk.CTkLabel(
            card,
            text=f"• {feature}",
            font=("Arial", 14)
        )

        label.pack(
            anchor="w",
            padx=15,
            pady=10
        )

    # ==========================
    # MAIN AREA
    # ==========================

    main_frame = ctk.CTkFrame(
        root,
        fg_color="#181818"
    )

    main_frame.pack(
        side="right",
        fill="both",
        expand=True
    )

    # ==========================
    # TOP HEADER
    # ==========================

    header = ctk.CTkFrame(
        main_frame,
        height=70,
        fg_color="#202020"
    )

    header.pack(
        fill="x",
        padx=15,
        pady=15
    )

    header_label = ctk.CTkLabel(
        header,
        text="VYRO • AI Productivity Assistant",
        font=("Arial", 22, "bold"),
        text_color="white"
    )

    header_label.pack(
        side="left",
        padx=25,
        pady=18
    )

    status_label = ctk.CTkLabel(
        header,
        text="● Online",
        font=("Arial", 14),
        text_color="#00C853"
    )

    status_label.pack(
        side="right",
        padx=25
    )

    # ==========================
    # CHAT AREA
    # ==========================

    chat_area = ctk.CTkTextbox(
        main_frame,
        font=("Consolas", 16),
        fg_color="#101010",
        text_color="white",
        corner_radius=15,
        wrap="word"
    )

    chat_area.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=(0, 15)
    )


    # ==========================
    # INPUT SECTION
    # ==========================

    input_frame = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    input_frame.pack(
        fill="x",
        padx=15,
        pady=(0, 15)
    )

    # ==========================
    # ENTRY BOX
    # ==========================

    entry = ctk.CTkEntry(
        input_frame,
        height=55,
        font=("Arial", 16),
        corner_radius=15,
        placeholder_text="Type your command..."
    )

    entry.pack(
        side="left",
        fill="x",
        expand=True,
        padx=(0, 12)
    )

    # ==========================
    # MIC BUTTON
    # ==========================

    voice_button = ctk.CTkButton(
        input_frame,
        text="🎤",
        width=65,
        height=55,
        corner_radius=15,
        fg_color="#00C853",
        hover_color="#009624",
        font=("Arial", 20),
        command=lambda: send_callback(
            entry,
            chat_area,
            root,
            voice_mode=True
        )
    )

    voice_button.pack(
        side="right",
        padx=6
    )

    # ==========================
    # SEND BUTTON
    # ==========================

    send_button = ctk.CTkButton(
        input_frame,
        text="Send",
        width=120,
        height=55,
        corner_radius=15,
        fg_color="#1976D2",
        hover_color="#125EA7",
        font=("Arial", 16, "bold"),
        command=lambda: send_callback(
            entry,
            chat_area,
            root
        )
    )

    send_button.pack(
        side="right",
        padx=6
    )

    # ==========================
    # ENTER KEY
    # ==========================

    root.bind(
        "<Return>",
        lambda event: send_callback(
            entry,
            chat_area,
            root
        )
    )

    return (
        root,
        entry,
        chat_area,
        add_user_message,
        add_bot_message
    )