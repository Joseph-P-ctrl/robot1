import sys

from PyQt6.QtWidgets import QApplication

from desktop_ui.widgets.main_window import AssistantWindow


def run() -> None:
    app = QApplication(sys.argv)
    window = AssistantWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    run()
