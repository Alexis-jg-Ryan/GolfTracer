import cv2
import numpy as np
from typing import Optional, List, Tuple
from pathlib import Path


class VideoHandler:
    """Handles video loading and frame extraction using OpenCV."""
    
    def __init__(self, video_path: str):
        self.video_path = video_path
        self.cap = None
        self.frame_count = 0
        self.fps = 0
        self.frame_width = 0
        self.frame_height = 0
        self.current_frame_idx = 0
        self._load_video()
    
    def _load_video(self):
        """Load video and get metadata."""
        self.cap = cv2.VideoCapture(self.video_path)
        if not self.cap.isOpened():
            raise ValueError(f"Could not open video: {self.video_path}")
        
        self.frame_count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.frame_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.frame_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    def get_frame(self, frame_idx: int) -> Optional[np.ndarray]:
        """Get a specific frame by index."""
        if frame_idx < 0 or frame_idx >= self.frame_count:
            return None
        
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
        ret, frame = self.cap.read()
        
        if ret:
            self.current_frame_idx = frame_idx
            return frame
        return None
    
    def get_next_frame(self) -> Optional[np.ndarray]:
        """Get the next frame in sequence."""
        if self.current_frame_idx + 1 >= self.frame_count:
            return None
        return self.get_frame(self.current_frame_idx + 1)
    
    def get_previous_frame(self) -> Optional[np.ndarray]:
        """Get the previous frame in sequence."""
        if self.current_frame_idx - 1 < 0:
            return None
        return self.get_frame(self.current_frame_idx - 1)
    
    def release(self):
        """Release video capture resources."""
        if self.cap:
            self.cap.release()
    
    def __del__(self):
        self.release()
