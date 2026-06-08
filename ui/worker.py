from PyQt6.QtCore import (
    QThread,
    pyqtSignal
)

# ==========================
# AI WORKER THREAD
# ==========================

class AIWorker(QThread):

    finished = pyqtSignal(str)

    def __init__(self, engine, message):

        super().__init__()

        self.engine = engine

        self.message = message

    # ==========================
    # RUN THREAD
    # ==========================

    def run(self):

        response = self.engine.process(
            self.message
        )

        self.finished.emit(response)