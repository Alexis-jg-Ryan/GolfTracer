from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QFileDialog
from PySide6.QtCore import Qt
from src.components.video_player import VideoPlayerWidget


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Golf Swing Shot Tracer")
        self.setGeometry(100, 100, 1200, 900)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        # File menu layout
        file_layout = QHBoxLayout()
        
        open_button = QPushButton("Open Video")
        open_button.clicked.connect(self.open_video)
        file_layout.addWidget(open_button)
        
        export_button = QPushButton("Export Analysis (Coming Soon)")
        export_button.setEnabled(False)
        file_layout.addWidget(export_button)
        
        file_layout.addStretch()
        
        main_layout.addLayout(file_layout)
        
        # Video player widget
        self.video_player = VideoPlayerWidget()
        main_layout.addWidget(self.video_player)
        
        central_widget.setLayout(main_layout)
        
        self.show()
    
    def open_video(self):
        """Open a video file dialog."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Golf Swing Video",
            "",
            "Video Files (*.mp4 *.avi *.mov *.mkv);;All Files (*)"
        )
        
        if file_path:
            self.video_player.load_video(file_path)
