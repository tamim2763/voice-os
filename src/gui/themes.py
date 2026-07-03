"""Theme configuration for the VoiceOS GUI.

Design follows HCI principles:
- High contrast for readability
- Consistent color language (green=ready, orange=listening, blue=processing, red=error)
- Dark mode by default (reduces eye strain)
"""

COLORS = {
    "ready": "#4CAF50",
    "listening": "#FF9800",
    "processing": "#2196F3",
    "executing": "#9C27B0",
    "success": "#4CAF50",
    "error": "#F44336",
    "primary": "#1E88E5",
    "primary_hover": "#1565C0",
    "surface": "#1E1E2E",
    "background": "#0F0F1A",
    "text_primary": "#FFFFFF",
    "text_secondary": "#B0B0C0",
    "border": "#2A2A3E",
}

FONTS = {
    "title": ("Segoe UI", 28, "bold"),
    "heading": ("Segoe UI", 18, "bold"),
    "body": ("Segoe UI", 14),
    "body_bold": ("Segoe UI", 14, "bold"),
    "small": ("Segoe UI", 12),
    "mono": ("Consolas", 12),
    "button_large": ("Segoe UI", 18, "bold"),
    "button": ("Segoe UI", 14),
}

SIZES = {
    "window_width": 900,
    "window_height": 680,
    "corner_radius": 12,
    "button_height": 60,
    "padding": 20,
}
