from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
    QFrame
)

from PyQt6.QtCore import Qt

# ==========================
# CHAT BUBBLE
# ==========================

class ChatBubble(QWidget):

    def __init__(
        self,
        message,
        is_user=False
    ):

        super().__init__()

        layout = QHBoxLayout()

        bubble = QFrame()

        bubble_layout = QVBoxLayout()

        text = QLabel(message)

        text.setWordWrap(True)

        text.setStyleSheet("""
            color: white;
            font-size: 15px;
            padding: 8px;
        """)

        bubble_layout.addWidget(text)

        bubble.setLayout(bubble_layout)

        # USER MESSAGE
        if is_user:

            bubble.setStyleSheet("""
                background-color: #1976D2;
                border-radius: 18px;
            """)

            layout.addStretch()

            layout.addWidget(bubble)

        # BOT MESSAGE
        else:

            bubble.setStyleSheet("""
                background-color: #2A2A2A;
                border-radius: 18px;
            """)

            layout.addWidget(bubble)

            layout.addStretch()

        self.setLayout(layout)