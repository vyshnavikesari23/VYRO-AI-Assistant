from PyQt6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel
)

from PyQt6.QtGui import QFont

# ==========================
# SIDEBAR COMPONENT
# ==========================

class Sidebar(QFrame):

    def __init__(self):

        super().__init__()

        self.setFixedWidth(260)

        self.setStyleSheet("""
            background-color: #121212;
            border-right: 1px solid #1E1E1E;
        """)

        layout = QVBoxLayout()

        self.setLayout(layout)

        # ==========================
        # LOGO
        # ==========================

        logo = QLabel("VYRO")

        logo.setFont(
            QFont(
                "Arial",
                34,
                QFont.Weight.Bold
            )
        )

        logo.setStyleSheet("""
            color: #4DA6FF;
            padding-top: 30px;
            padding-left: 20px;
        """)

        layout.addWidget(logo)

        subtitle = QLabel(
            "Personal AI Assistant"
        )

        subtitle.setStyleSheet("""
            color: gray;
            font-size: 16px;
            padding-left: 22px;
            padding-bottom: 20px;
        """)

        layout.addWidget(subtitle)

        # ==========================
        # FEATURES TITLE
        # ==========================

        features_title = QLabel(
            "FEATURES"
        )

        features_title.setStyleSheet("""
            color: white;
            font-size: 20px;
            font-weight: bold;
            padding-left: 20px;
            padding-top: 10px;
            padding-bottom: 10px;
        """)

        layout.addWidget(
            features_title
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

            card = QLabel(
                f"• {feature}"
            )

            card.setStyleSheet("""
                background-color: #1E1E1E;
                color: white;
                border-radius: 14px;
                padding: 16px;
                margin-left: 15px;
                margin-right: 15px;
                margin-top: 8px;
                font-size: 15px;
            """)

            layout.addWidget(card)

        layout.addStretch()