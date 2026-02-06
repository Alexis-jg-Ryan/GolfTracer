# Golf Swing Shot Tracer

A minimal desktop application for analyzing golf swings with shot trace visualization, built with Python, PySide6, and OpenCV.

## Features

- **Video Upload & Playback**: Load golf swing videos (MP4, AVI, MOV, MKV)
- **Frame Navigation**: Play, pause, and step through frames one-by-one
- **Shot Tracing**: Draw traces on video frames to visualize ball trajectory
- **Multi-color Support**: Choose different colors for different traces
- **Edit Controls**: Undo, clear, and finish traces
- **Frame Information**: Real-time display of frame number, time, resolution, and FPS

## Tech Stack

- **Python 3.11+**: Core language
- **PySide6**: Professional GUI framework
- **OpenCV**: Video processing and frame manipulation
- **FFmpeg**: Video codec support (integrated with OpenCV)

## Installation

### Prerequisites

- Python 3.11 or higher
- FFmpeg (optional, but recommended for better codec support)

### Setup

1. Clone or download this project
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

## Usage

1. **Open Video**: Click "Open Video" button and select a golf swing video file
2. **Navigate**: Use Play, Previous Frame, and Next Frame buttons, or use the slider
3. **Draw Traces**:
   - Enable "Enable Trace Drawing" button
   - Click on the video to add points to the current trace
   - Select different colors from the dropdown
   - Click "Finish Trace" to complete the current trace
4. **Manage Traces**:
   - **Undo**: Remove the last completed trace
   - **Clear All**: Remove all traces

## Project Structure

```
GolfTracer/
├── src/
│   ├── components/
│   │   └── video_player.py       # Video player widget with drawing
│   ├── ui/
│   │   └── main_window.py        # Main application window
│   └── utils/
│       ├── video_handler.py      # Video loading and frame extraction
│       └── shot_tracer.py        # Trace drawing and management
├── main.py                       # Application entry point
└── requirements.txt              # Python dependencies
```

## Roadmap

- [ ] Export analysis to video file with traces overlaid
- [ ] Import/export trace data (JSON format)
- [ ] Trajectory analysis and measurements
- [ ] Custom drawing tools (lines, circles, text)
- [ ] Multiple trace layers
- [ ] Video editing (crop, trim)
- [ ] Frame-by-frame zooming
- [ ] Dark/Light theme support

## License

MIT License - Feel free to modify and distribute

## Support

For issues or feature requests, please create an issue in the project repository.