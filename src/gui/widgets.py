"""Custom GUI widgets for VoiceOS.

Includes:
- StatusIndicator: Color-coded status display (HCI: Feedback)
- WaveformBar: Shows audio levels during recording (HCI: Visibility)
"""

import customtkinter as ctk
import math


class StatusIndicator(ctk.CTkFrame):
    """A color-coded status bar showing the current system state."""

    STATUS_CONFIGS = {
        "ready": ("Ready — Tap the button or speak", "#4CAF50"),
        "listening": ("Listening...", "#FF9800"),
        "processing": ("Processing your command...", "#2196F3"),
        "executing": ("Executing action...", "#9C27B0"),
        "success": ("Done!", "#4CAF50"),
        "error": ("Something went wrong", "#F44336"),
    }

    def __init__(self, master, **kwargs):
        super().__init__(master, corner_radius=10, **kwargs)
        
        self.dot = ctk.CTkLabel(self, text="●", font=("Arial", 22), text_color="#4CAF50")
        self.dot.pack(side="left", padx=(15, 8), pady=12)
        
        self.label = ctk.CTkLabel(
            self, text="Ready — Tap the button or speak",
            font=("Segoe UI", 14), anchor="w"
        )
        self.label.pack(side="left", fill="x", expand=True, pady=12)

    def set_status(self, status: str, custom_text: str = None):
        config = self.STATUS_CONFIGS.get(status, self.STATUS_CONFIGS["ready"])
        text = custom_text if custom_text else config[0]
        color = config[1]
        self.dot.configure(text_color=color)
        self.label.configure(text=text.lstrip("● "))


class WaveformBar(ctk.CTkFrame):
    """A simple bar-based waveform visualizer."""

    def __init__(self, master, num_bars: int = 20, **kwargs):
        super().__init__(master, corner_radius=8, **kwargs)
        
        self.bars = []
        self.num_bars = num_bars
        self._animation_step = 0
        
        for i in range(num_bars):
            bar = ctk.CTkFrame(self, width=8, height=4, corner_radius=4, fg_color="#1E88E5")
            bar.pack(side="left", padx=2, pady=10)
            self.bars.append(bar)
    
    def update_levels(self, level: float = 0.0, animate: bool = False):
        self._animation_step += 1
        for i, bar in enumerate(self.bars):
            if animate:
                height = int(5 + 25 * abs(math.sin((self._animation_step * 0.15) + (i * 0.4))))
                color = "#FF9800"
            elif level > 0.01:
                center = self.num_bars / 2
                dist = abs(i - center) / center
                height = int(5 + (45 * level * (1 - dist * 0.6)))
                color = "#4CAF50"
            else:
                height = 4
                color = "#2A2A3E"
            bar.configure(height=max(4, height), fg_color=color)

    def reset(self):
        for bar in self.bars:
            bar.configure(height=4, fg_color="#2A2A3E")
