import cv2
import numpy as np
from PySide6.QtCore import Qt, QTimer, QSize, Signal
from PySide6.QtGui import QImage, QPixmap, QKeySequence
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSlider, QSpinBox, QComboBox
from PySide6.QtCore import Qt as QtCore
from src.utils.video_handler import VideoHandler
from src.utils.shot_tracer import ShotTracer


class ClickableLabel(QLabel):
    """Custom QLabel that emits signals on mouse clicks."""
    clicked = Signal(int, int)  # Emits (x, y) coordinates
    
    def mousePressEvent(self, event):
        """Emit clicked signal when mouse is pressed."""
        self.clicked.emit(event.pos().x(), event.pos().y())
        super().mousePressEvent(event)


class VideoPlayerWidget(QWidget):
    """Main video player and editor widget."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.video_handler = None
        self.shot_tracer = ShotTracer()
        self.is_playing = False
        self.drawing_mode = False
        self.timer = QTimer()
        self.timer.timeout.connect(self.play_next_frame)
        
        self.init_ui()
    
    def init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout()
        
        # Video display
        self.video_label = ClickableLabel()
        self.video_label.setMinimumSize(800, 600)
        self.video_label.setStyleSheet("border: 1px solid #ccc; background-color: #000;")
        self.video_label.clicked.connect(self.on_video_click)
        layout.addWidget(self.video_label)
        
        # Frame information
        info_layout = QHBoxLayout()
        self.frame_info_label = QLabel("No video loaded")
        info_layout.addWidget(self.frame_info_label)
        layout.addLayout(info_layout)
        
        # Playback controls
        controls_layout = QHBoxLayout()
        
        self.play_button = QPushButton("Play")
        self.play_button.clicked.connect(self.toggle_play)
        controls_layout.addWidget(self.play_button)
        
        self.prev_button = QPushButton("Previous Frame")
        self.prev_button.clicked.connect(self.show_previous_frame)
        controls_layout.addWidget(self.prev_button)
        
        self.next_button = QPushButton("Next Frame")
        self.next_button.clicked.connect(self.show_next_frame)
        controls_layout.addWidget(self.next_button)
        
        layout.addLayout(controls_layout)
        
        # Frame slider
        slider_layout = QHBoxLayout()
        self.frame_slider = QSlider(Qt.Orientation.Horizontal)
        self.frame_slider.setMinimum(0)
        self.frame_slider.sliderMoved.connect(self.on_slider_moved)
        slider_layout.addWidget(self.frame_slider)
        
        self.frame_spinbox = QSpinBox()
        self.frame_spinbox.setMinimum(0)
        self.frame_spinbox.valueChanged.connect(self.on_spinbox_changed)
        slider_layout.addWidget(self.frame_spinbox)
        
        layout.addLayout(slider_layout)
        
        # Drawing controls
        drawing_layout = QHBoxLayout()
        
        self.trace_button = QPushButton("Enable Trace Drawing")
        self.trace_button.setCheckable(True)
        self.trace_button.clicked.connect(self.toggle_drawing_mode)
        drawing_layout.addWidget(self.trace_button)
        
        self.finish_trace_button = QPushButton("Finish Trace")
        self.finish_trace_button.clicked.connect(self.finish_current_trace)
        drawing_layout.addWidget(self.finish_trace_button)
        
        self.undo_button = QPushButton("Undo")
        self.undo_button.clicked.connect(self.undo_trace)
        drawing_layout.addWidget(self.undo_button)
        
        self.clear_button = QPushButton("Clear All")
        self.clear_button.clicked.connect(self.clear_traces)
        drawing_layout.addWidget(self.clear_button)
        
        self.color_combo = QComboBox()
        self.color_combo.addItem("Green", (0, 255, 0))
        self.color_combo.addItem("Red", (0, 0, 255))
        self.color_combo.addItem("Blue", (255, 0, 0))
        self.color_combo.addItem("Yellow", (0, 255, 255))
        self.color_combo.addItem("White", (255, 255, 255))
        self.color_combo.currentIndexChanged.connect(self.on_color_changed)
        drawing_layout.addWidget(self.color_combo)
        
        layout.addLayout(drawing_layout)
        
        self.setLayout(layout)
    
    def load_video(self, video_path: str):
        """Load a video file."""
        try:
            self.video_handler = VideoHandler(video_path)
            self.frame_slider.setMaximum(self.video_handler.frame_count - 1)
            self.frame_spinbox.setMaximum(self.video_handler.frame_count - 1)
            self.show_frame(0)
            self.update_info()
        except Exception as e:
            self.frame_info_label.setText(f"Error loading video: {e}")
    
    def show_frame(self, frame_idx: int):
        """Display a specific frame."""
        if not self.video_handler:
            return
        
        frame = self.video_handler.get_frame(frame_idx)
        if frame is None:
            return
        
        # Draw traces on the frame
        frame_with_traces = self.shot_tracer.draw_traces(frame)
        
        # Convert OpenCV BGR to RGB for display
        rgb_frame = cv2.cvtColor(frame_with_traces, cv2.COLOR_BGR2RGB)
        
        # Convert to QImage
        h, w, ch = rgb_frame.shape
        bytes_per_line = 3 * w
        q_frame = QImage(rgb_frame.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        
        # Resize to fit label while maintaining aspect ratio
        pixmap = QPixmap.fromImage(q_frame)
        scaled_pixmap = pixmap.scaledToWidth(self.video_label.width(), Qt.TransformationMode.SmoothTransformation)
        self.video_label.setPixmap(scaled_pixmap)
        
        # Update slider and spinbox without triggering events
        self.frame_slider.blockSignals(True)
        self.frame_spinbox.blockSignals(True)
        self.frame_slider.setValue(frame_idx)
        self.frame_spinbox.setValue(frame_idx)
        self.frame_slider.blockSignals(False)
        self.frame_spinbox.blockSignals(False)
        
        self.update_info()
    
    def show_next_frame(self):
        """Show the next frame."""
        if not self.video_handler:
            return
        next_idx = self.video_handler.current_frame_idx + 1
        if next_idx < self.video_handler.frame_count:
            self.show_frame(next_idx)
    
    def show_previous_frame(self):
        """Show the previous frame."""
        if not self.video_handler:
            return
        prev_idx = self.video_handler.current_frame_idx - 1
        if prev_idx >= 0:
            self.show_frame(prev_idx)
    
    def toggle_play(self):
        """Toggle video playback."""
        if not self.video_handler:
            return
        
        self.is_playing = not self.is_playing
        self.play_button.setText("Pause" if self.is_playing else "Play")
        
        if self.is_playing:
            self.timer.start(int(1000 / self.video_handler.fps))
        else:
            self.timer.stop()
    
    def play_next_frame(self):
        """Play the next frame during playback."""
        if self.video_handler.current_frame_idx + 1 >= self.video_handler.frame_count:
            self.is_playing = False
            self.play_button.setText("Play")
            self.timer.stop()
            return
        
        self.show_next_frame()
    
    def on_slider_moved(self, value):
        """Handle slider movement."""
        self.show_frame(value)
    
    def on_spinbox_changed(self, value):
        """Handle spinbox change."""
        self.show_frame(value)
    
    def on_video_click(self, click_x: int, click_y: int):
        """Handle click on video for drawing."""
        if not self.drawing_mode or not self.video_handler:
            return
        
        # Get the pixmap currently displayed
        pixmap = self.video_label.pixmap()
        if not pixmap or pixmap.isNull():
            return
        
        # Get label and pixmap dimensions
        label = self.video_label
        label_size = label.size()
        pixmap_size = pixmap.size()
        
        # Calculate where the pixmap is positioned in the label (centered by default)
        x_offset = (label_size.width() - pixmap_size.width()) // 2
        y_offset = (label_size.height() - pixmap_size.height()) // 2
        
        # Map click position to pixmap coordinates
        pixmap_x = click_x - x_offset
        pixmap_y = click_y - y_offset
        
        # Check if click is within pixmap bounds
        if not (0 <= pixmap_x < pixmap_size.width() and 0 <= pixmap_y < pixmap_size.height()):
            return
        
        # Map pixmap coordinates to video frame coordinates
        scale_x = self.video_handler.frame_width / pixmap_size.width()
        scale_y = self.video_handler.frame_height / pixmap_size.height()
        
        frame_x = int(pixmap_x * scale_x)
        frame_y = int(pixmap_y * scale_y)
        
        # Add the point to the tracer
        self.shot_tracer.add_point(frame_x, frame_y)
        
        # Refresh the display
        self.show_frame(self.video_handler.current_frame_idx)
    
    def toggle_drawing_mode(self):
        """Toggle drawing mode."""
        self.drawing_mode = self.trace_button.isChecked()
        self.shot_tracer.start_trace()
    
    def finish_current_trace(self):
        """Finish the current trace."""
        self.shot_tracer.finish_trace()
        self.shot_tracer.start_trace()
        self.show_frame(self.video_handler.current_frame_idx)
    
    def undo_trace(self):
        """Undo the last trace."""
        self.shot_tracer.undo_last_trace()
        self.show_frame(self.video_handler.current_frame_idx)
    
    def clear_traces(self):
        """Clear all traces."""
        self.shot_tracer.clear_all_traces()
        self.show_frame(self.video_handler.current_frame_idx)
    
    def on_color_changed(self):
        """Handle color change."""
        color = self.color_combo.currentData()
        self.shot_tracer.set_trace_color(color)
    
    def update_info(self):
        """Update frame information display."""
        if self.video_handler:
            current = self.video_handler.current_frame_idx + 1
            total = self.video_handler.frame_count
            time_sec = current / self.video_handler.fps
            self.frame_info_label.setText(
                f"Frame: {current}/{total} | Time: {time_sec:.2f}s | "
                f"Resolution: {self.video_handler.frame_width}x{self.video_handler.frame_height} | "
                f"FPS: {self.video_handler.fps:.2f}"
            )
