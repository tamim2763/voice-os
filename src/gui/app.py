"""Main VoiceOS Application Window.

HCI Principles implemented:
- Visibility: Status indicator + waveform visualizer + step-by-step progress
- Feedback: Voice + visual confirmation of every action
- Flexibility: Both voice and text input supported
- Error Recovery: Graceful error messages + retry option
- Minimalist Design: Clean dark UI, only essential elements
- User Control: Cancel button, text input fallback
- Context Awareness: Conversation memory for follow-up commands
"""

import customtkinter as ctk
import threading
from gui.widgets import StatusIndicator, WaveformBar
from gui.themes import COLORS, FONTS, SIZES
from utils.logger import get_logger

logger = get_logger(__name__)


class VoiceOSApp(ctk.CTk):
    """Main application window for VoiceOS."""

    def __init__(self, voice_listener=None, intent_parser=None,
                 action_executor=None, speaker=None):
        super().__init__()
        
        self.listener = voice_listener
        self.parser = intent_parser
        self.executor = action_executor
        self.speaker = speaker
        
        self.title("VoiceOS — AI Desktop Agent")
        self.geometry(f"{SIZES['window_width']}x{SIZES['window_height']}")
        self.minsize(700, 500)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self._is_listening = False
        self._build_ui()
        logger.info("GUI initialized")

    def _build_ui(self):
        # Title
        self.title_label = ctk.CTkLabel(self, text="🎙️ VoiceOS", font=FONTS["title"])
        self.title_label.pack(pady=(20, 5))
        
        subtitle = ctk.CTkLabel(
            self, text="Your AI-Powered Desktop Assistant",
            font=FONTS["small"], text_color=COLORS["text_secondary"]
        )
        subtitle.pack(pady=(0, 15))
        
        # Status Indicator
        self.status = StatusIndicator(self)
        self.status.pack(pady=(0, 10), padx=40, fill="x")
        
        # Waveform Visualizer
        self.waveform = WaveformBar(self, num_bars=30)
        self.waveform.pack(pady=(0, 10), padx=40, fill="x")
        
        # Listen Button
        self.listen_btn = ctk.CTkButton(
            self, text="🎤  Start Listening",
            font=FONTS["button_large"],
            width=260, height=SIZES["button_height"],
            corner_radius=32,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            command=self.on_listen
        )
        self.listen_btn.pack(pady=15)
        
        # Last Command Display
        cmd_frame = ctk.CTkFrame(self, corner_radius=SIZES["corner_radius"])
        cmd_frame.pack(pady=(5, 5), padx=40, fill="x")
        
        ctk.CTkLabel(
            cmd_frame, text="Last Command:",
            font=FONTS["body_bold"], anchor="w"
        ).pack(padx=15, pady=(10, 0), anchor="w")
        
        self.last_cmd = ctk.CTkLabel(
            cmd_frame, text="— No commands yet —",
            font=FONTS["body"], anchor="w",
            text_color=COLORS["text_secondary"], wraplength=750
        )
        self.last_cmd.pack(padx=15, pady=(2, 10), anchor="w")
        
        # Command History
        ctk.CTkLabel(
            self, text="Command History",
            font=FONTS["body_bold"], anchor="w"
        ).pack(padx=45, pady=(10, 2), anchor="w")
        
        self.history = ctk.CTkTextbox(
            self, height=180, font=FONTS["mono"],
            corner_radius=SIZES["corner_radius"]
        )
        self.history.pack(pady=(0, 10), padx=40, fill="both", expand=True)
        
        # Text Input Fallback
        input_frame = ctk.CTkFrame(self, corner_radius=SIZES["corner_radius"])
        input_frame.pack(pady=(0, 20), padx=40, fill="x")
        
        self.text_input = ctk.CTkEntry(
            input_frame, placeholder_text="Or type a command here...",
            font=FONTS["body"], height=42
        )
        self.text_input.pack(side="left", padx=(12, 8), pady=10, fill="x", expand=True)
        self.text_input.bind("<Return>", self.on_text_submit)
        
        self.send_btn = ctk.CTkButton(
            input_frame, text="Send", font=FONTS["button"],
            width=80, height=42, command=self.on_text_submit
        )
        self.send_btn.pack(side="right", padx=(0, 12), pady=10)

    def on_listen(self):
        if self._is_listening:
            return
        self._is_listening = True
        self.status.set_status("listening")
        self.listen_btn.configure(state="disabled", text="🎤  Listening...")
        self._start_waveform_animation()
        threading.Thread(target=self._voice_pipeline, daemon=True).start()

    def _voice_pipeline(self):
        try:
            text = ""
            if self.listener:
                text = self.listener.listen()
            
            self._stop_waveform_animation()
            
            if not text:
                self.after(0, lambda: self.status.set_status("error", "Didn't catch that — try again"))
                if self.speaker:
                    self.speaker.say_async("I didn't understand that. Could you repeat?")
                return
            
            self._update_last_command(text)
            self._execute_actions(text)
                
        except Exception as e:
            logger.error(f"Pipeline error: {e}")
            self.after(0, lambda: self.status.set_status("error", f"Error: {str(e)}"))
            if self.speaker:
                self.speaker.say_async("Sorry, something went wrong.")
        finally:
            self._is_listening = False
            self.after(0, lambda: self.listen_btn.configure(state="normal", text="🎤  Start Listening"))

    def on_text_submit(self, event=None):
        text = self.text_input.get().strip()
        if not text:
            return
        self.text_input.delete(0, "end")
        self._update_last_command(text)
        threading.Thread(target=self._execute_actions, args=(text,), daemon=True).start()

    def _execute_actions(self, text: str):
        """Core execution pipeline — handles multi-step actions and memory.
        
        This replaces the old single-action _process_command() method.
        """
        self.after(0, lambda: self.status.set_status("processing"))
        
        try:
            # Parse: returns a LIST of action dicts (supports multi-step)
            actions = []
            if self.parser:
                actions = self.parser.parse(text)
            else:
                actions = [{"action": "unknown"}]
            
            # Execute: run all actions sequentially with progress updates
            results = []
            if self.executor:
                def progress_callback(step, total, action_name):
                    if total > 1:
                        msg = f"Step {step}/{total}: {action_name}..."
                    else:
                        msg = f"Executing: {action_name}..."
                    self.after(0, lambda m=msg: self.status.set_status("executing", m))
                
                results = self.executor.execute_pipeline(
                    actions, progress_callback=progress_callback
                )
            else:
                results = ["No action executor configured."]
            
            # Record results into conversation memory
            if self.parser:
                self.parser.record_results(actions, results)
            
            # Display the final result
            if results:
                final_result = results[-1]
                combined = " → ".join(results) if len(results) > 1 else results[0]
                self.after(0, lambda: self.status.set_status("success", final_result))
                self._add_to_history(text, combined)
                if self.speaker:
                    self.speaker.say_async(final_result)
            
        except Exception as e:
            logger.error(f"Execution error: {e}")
            self.after(0, lambda: self.status.set_status("error", f"Error: {str(e)}"))
            if self.speaker:
                self.speaker.say_async("Sorry, something went wrong.")

    def _update_last_command(self, text: str):
        self.after(0, lambda: self.last_cmd.configure(text=text, text_color=COLORS["text_primary"]))

    def _add_to_history(self, command: str, result: str):
        def update_textbox():
            self.history.insert("end", f"🗣️ {command}\n   ➡️ {result}\n\n")
            self.history.see("end")
        self.after(0, update_textbox)

    def _start_waveform_animation(self):
        def animate():
            if self._is_listening:
                level = 0.0
                if self.listener:
                    try:
                        level = self.listener.get_audio_level()
                    except Exception:
                        pass
                self.waveform.update_levels(level=level, animate=(level < 0.01))
                self.after(80, animate)
        animate()

    def _stop_waveform_animation(self):
        self.after(0, self.waveform.reset)
