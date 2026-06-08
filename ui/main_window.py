from ui.worker import AIWorker

from backend.assistant_engine import AssistantEngine

from ui.sidebar import Sidebar

from ui.styles import *

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTextEdit,
    QLabel,
    QScrollArea,
    QFrame
)

from PyQt6.QtCore import (
    Qt,
    QTimer,
    QEvent
)

from PyQt6.QtGui import QFont

from ui.chat_bubble import ChatBubble

# ==========================
# MAIN WINDOW
# ==========================

class MainWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.engine = AssistantEngine()

        self.setWindowTitle(
            "VYRO AI Assistant"
        )

        self.resize(1400, 850)

        self.setStyleSheet(f"""
            background-color: {BACKGROUND_COLOR};
        """)

        # ==========================
        # MAIN LAYOUT
        # ==========================

        main_layout = QHBoxLayout()

        self.setLayout(main_layout)

        # ==========================
        # SIDEBAR
        # ==========================

        sidebar = Sidebar()

        # ==========================
        # RIGHT SIDE
        # ==========================

        right_side = QVBoxLayout()

        # ==========================
        # HEADER
        # ==========================

        header = QFrame()

        header.setFixedHeight(80)

        header.setStyleSheet("""
            background-color: #181818;
            border-radius: 18px;
        """)

        header_layout = QHBoxLayout()

        header.setLayout(header_layout)

        title = QLabel(
            "VYRO • AI Productivity Assistant"
        )

        title.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
            padding-left: 10px;
        """)

        header_layout.addWidget(title)

        header_layout.addStretch()

        status = QLabel("● Online")

        status.setStyleSheet("""
            color: #00E676;
            font-size: 16px;
            padding-right: 15px;
        """)

        header_layout.addWidget(status)

        right_side.addWidget(header)

        # ==========================
        # CHAT AREA
        # ==========================

        self.scroll = QScrollArea()

        self.scroll.setWidgetResizable(True)

        self.scroll.setStyleSheet("""
            border: none;
        """)

        self.chat_container = QWidget()

        self.chat_layout = QVBoxLayout()

        self.chat_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.chat_container.setLayout(
            self.chat_layout
        )

        self.scroll.setWidget(
            self.chat_container
        )

        right_side.addWidget(self.scroll)

        # ==========================
        # INPUT AREA
        # ==========================

        input_frame = QFrame()

        input_frame.setFixedHeight(90)

        input_frame.setStyleSheet("""
            background-color: #181818;
            border-radius: 20px;
        """)

        input_layout = QHBoxLayout()

        input_frame.setLayout(input_layout)

        # ==========================
        # INPUT BOX
        # ==========================

        self.input_box = QTextEdit()

        self.input_box.installEventFilter(
            self
        )

        self.input_box.setFixedHeight(60)

        self.input_box.setPlaceholderText(
            "Type your message..."
        )

        self.input_box.setStyleSheet(
            INPUT_BOX_STYLE
        )

        input_layout.addWidget(
            self.input_box
        )

        # ==========================
        # MIC BUTTON
        # ==========================

        mic_button = QPushButton("🎤")

        mic_button.setFixedSize(65, 60)

        mic_button.setStyleSheet(
            MIC_BUTTON_STYLE
        )

        input_layout.addWidget(
            mic_button
        )

        # ==========================
        # SEND BUTTON
        # ==========================

        send_button = QPushButton("Send")

        send_button.setFixedSize(130, 60)

        send_button.setStyleSheet(
            SEND_BUTTON_STYLE
        )

        input_layout.addWidget(
            send_button
        )

        right_side.addWidget(input_frame)

        # ==========================
        # ADD LAYOUTS
        # ==========================

        main_layout.addWidget(sidebar)

        main_layout.addLayout(right_side)

        # ==========================
        # BUTTON ACTIONS
        # ==========================

        send_button.clicked.connect(
            self.send_message
        )

        # ==========================
        # WELCOME MESSAGE
        # ==========================

        self.add_bot_message(
            "Hello Vyshnavi! I am VYRO."
        )

    # ==========================
    # ENTER KEY SEND
    # ==========================

    def eventFilter(self, source, event):

        if source == self.input_box:

            if event.type() == QEvent.Type.KeyPress:

                # ENTER KEY
                if event.key() == Qt.Key.Key_Return:

                    # SHIFT + ENTER
                    if (
                        event.modifiers()
                        ==
                        Qt.KeyboardModifier.ShiftModifier
                    ):

                        return False

                    # NORMAL ENTER
                    else:

                        self.send_message()

                        return True

        return super().eventFilter(
            source,
            event
        )

    # ==========================
    # USER MESSAGE
    # ==========================

    def add_user_message(self, text):

        bubble = ChatBubble(
            text,
            is_user=True
        )

        self.chat_layout.addWidget(
            bubble
        )

    # ==========================
    # BOT MESSAGE
    # ==========================

    def add_bot_message(self, text):

        bubble = ChatBubble(
            text,
            is_user=False
        )

        self.chat_layout.addWidget(
            bubble
        )

    # ==========================
    # SHOW TYPING INDICATOR
    # ==========================

    def show_typing_indicator(self):

        self.typing_bubble = ChatBubble(
            "VYRO is typing...",
            is_user=False
        )

        self.chat_layout.addWidget(
            self.typing_bubble
        )

    # ==========================
    # REMOVE TYPING INDICATOR
    # ==========================

    def remove_typing_indicator(self):

        if hasattr(self, "typing_bubble"):

            self.chat_layout.removeWidget(
                self.typing_bubble
            )

            self.typing_bubble.deleteLater()

    # ==========================
    # SEND MESSAGE
    # ==========================

    def send_message(self):

        message = self.input_box.toPlainText()

        if message.strip() == "":

            return

        # USER MESSAGE
        self.add_user_message(message)

        # CLEAR INPUT
        self.input_box.clear()

        # SHOW TYPING
        self.show_typing_indicator()

        # DELAY RESPONSE
        QTimer.singleShot(
            1200,
            lambda: self.generate_response(message)
        )

    # ==========================
    # GENERATE RESPONSE
    # ==========================

    def generate_response(self, message):

        # CREATE THREAD
        self.worker = AIWorker(
            self.engine,
            message
        )

        # WHEN FINISHED
        self.worker.finished.connect(
            self.handle_ai_response
        )

        # START THREAD
        self.worker.start()

    # ==========================
    # HANDLE AI RESPONSE
    # ==========================

    def handle_ai_response(self, response):

        # REMOVE TYPING
        self.remove_typing_indicator()

        # SHOW BOT RESPONSE
        self.add_bot_message(response)