"""
Golf Swing Shot Tracer - Main Application Entry Point

Stack:
- Python: Core language
- PySide6: GUI framework
- OpenCV: Video processing and drawing
- FFmpeg: Video codec support (via OpenCV)
"""

import sys
from PySide6.QtWidgets import QApplication
from src.ui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
