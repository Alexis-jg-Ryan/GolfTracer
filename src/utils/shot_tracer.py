import cv2
import numpy as np
from typing import List, Tuple


class ShotTracer:
    """Handles drawing and managing shot trace lines on video frames."""
    
    def __init__(self):
        self.traces: List[dict] = []  # List of traces with points and metadata
        self.current_trace: List[Tuple[int, int]] = []
        self.trace_color = (0, 255, 0)  # BGR format - Green
        self.trace_thickness = 2
        self.point_radius = 4
    
    def start_trace(self):
        """Start a new trace."""
        self.current_trace = []
    
    def add_point(self, x: int, y: int):
        """Add a point to the current trace."""
        self.current_trace.append((x, y))
    
    def finish_trace(self):
        """Complete the current trace and add it to traces list."""
        if len(self.current_trace) > 0:
            self.traces.append({
                'points': self.current_trace.copy(),
                'color': self.trace_color,
                'thickness': self.trace_thickness
            })
        self.current_trace = []
    
    def undo_last_trace(self):
        """Remove the last completed trace."""
        if self.traces:
            self.traces.pop()
    
    def clear_all_traces(self):
        """Clear all traces."""
        self.traces = []
        self.current_trace = []
    
    def draw_traces(self, frame: np.ndarray) -> np.ndarray:
        """Draw all traces and current trace on frame."""
        frame_copy = frame.copy()
        
        # Draw completed traces
        for trace in self.traces:
            points = trace['points']
            color = trace['color']
            thickness = trace['thickness']
            
            if len(points) > 1:
                points_arr = np.array(points, dtype=np.int32)
                cv2.polylines(frame_copy, [points_arr], False, color, thickness)
            
            # Draw points
            for point in points:
                cv2.circle(frame_copy, point, self.point_radius, color, -1)
        
        # Draw current trace in progress
        if len(self.current_trace) > 0:
            if len(self.current_trace) > 1:
                points_arr = np.array(self.current_trace, dtype=np.int32)
                cv2.polylines(frame_copy, [points_arr], False, self.trace_color, self.trace_thickness)
            
            # Draw points with different color to indicate in-progress
            for point in self.current_trace:
                cv2.circle(frame_copy, point, self.point_radius, (255, 165, 0), -1)  # Orange
        
        return frame_copy
    
    def set_trace_color(self, bgr_color: Tuple[int, int, int]):
        """Set the color for future traces."""
        self.trace_color = bgr_color
    
    def set_trace_thickness(self, thickness: int):
        """Set the thickness for future traces."""
        self.trace_thickness = thickness
