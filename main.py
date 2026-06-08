import sys

from PyQt6.QtWidgets import QApplication

from ui.main_window import MainWindow

# ==========================
# START APPLICATION
# ==========================

def main():

    app = QApplication(sys.argv)

    # ==========================
    # CREATE WINDOW
    # ==========================

    window = MainWindow()

    # ==========================
    # SHOW WINDOW
    # ==========================

    window.show()

    # ==========================
    # RUN APPLICATION
    # ==========================

    sys.exit(app.exec())

# ==========================
# ENTRY POINT
# ==========================

if __name__ == "__main__":

    main()