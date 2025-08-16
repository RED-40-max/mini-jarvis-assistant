"""
GUI module for Mini Jarvis
Main interface with animated listening indicator and site selection
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from typing import List, Tuple, Optional
from ui.theme import Theme
from core.assistant import MiniJarvis

class SiteSelectionModal:
    """Modal dialog for site selection"""
    
    def __init__(self, parent, title: str, site_options: List[Tuple[str, str]], callback):
        self.parent = parent
        self.title = title
        self.site_options = site_options
        self.callback = callback
        self.result = None
        
        # Create modal window
        self.modal = tk.Toplevel(parent)
        self.modal.title("Choose a site")
        self.modal.geometry("400x300")
        self.modal.resizable(False, False)
        self.modal.transient(parent)
        self.modal.grab_set()
        
        # Center the modal
        self.modal.geometry("+%d+%d" % (
            parent.winfo_rootx() + parent.winfo_width()//2 - 200,
            parent.winfo_rooty() + parent.winfo_height()//2 - 150
        ))
        
        self._create_widgets()
        self._center_modal()
    
    def _create_widgets(self):
        """Create modal widgets"""
        # Title
        title_label = tk.Label(
            self.modal,
            text=f"Which site for '{self.title}'?",
            font=Theme.get_font('heading'),
            **Theme.get_label_style()
        )
        title_label.pack(pady=(20, 10))
        
        # Tip
        tip_label = tk.Label(
            self.modal,
            text="You can say a site name or click a button",
            font=Theme.get_font('small'),
            fg=Theme.get_color('text_muted'),
            **Theme.get_label_style()
        )
        tip_label.pack(pady=(0, 20))
        
        # Site buttons
        button_frame = tk.Frame(self.modal, **Theme.get_frame_style())
        button_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        for i, (site, display_name) in enumerate(self.site_options):
            btn = tk.Button(
                button_frame,
                text=display_name,
                command=lambda s=site: self._select_site(s),
                **Theme.get_button_style()
            )
            btn.pack(fill='x', pady=2)
        
        # Cancel button
        cancel_btn = tk.Button(
            self.modal,
            text="Cancel",
            command=self._cancel,
            **Theme.get_button_style()
        )
        cancel_btn.pack(pady=20)
        
        # Bind escape key
        self.modal.bind('<Escape>', lambda e: self._cancel())
    
    def _center_modal(self):
        """Center the modal on screen"""
        self.modal.update_idletasks()
        x = (self.modal.winfo_screenwidth() // 2) - (self.modal.winfo_width() // 2)
        y = (self.modal.winfo_screenheight() // 2) - (self.modal.winfo_height() // 2)
        self.modal.geometry(f"+{x}+{y}")
    
    def _select_site(self, site: str):
        """Handle site selection"""
        self.result = site
        self.modal.destroy()
        if self.callback:
            self.callback(site)
    
    def _cancel(self):
        """Handle cancellation"""
        self.modal.destroy()
        if self.callback:
            self.callback(None)

class ListeningIndicator:
    """Animated listening indicator with pulsing dot"""
    
    def __init__(self, canvas: tk.Canvas):
        self.canvas = canvas
        self.is_animating = False
        self.animation_id = None
        self.pulse_radius = 0
        self.max_radius = 20
        self.pulse_speed = Theme.get_animation('listening_pulse_speed')
        
        # Create the listening dot
        self.dot_id = self.canvas.create_oval(
            50, 50, 70, 70,
            fill=Theme.get_color('accent_primary'),
            outline=Theme.get_color('accent_secondary'),
            width=2
        )
        
        # Create pulse circles
        self.pulse_ids = []
    
    def start_animation(self):
        """Start the pulsing animation"""
        if self.is_animating:
            return
        
        self.is_animating = True
        self.pulse_radius = 0
        self._animate()
    
    def stop_animation(self):
        """Stop the pulsing animation"""
        self.is_animating = False
        if self.animation_id:
            self.canvas.after_cancel(self.animation_id)
            self.animation_id = None
        
        # Clear pulse circles
        for pulse_id in self.pulse_ids:
            self.canvas.delete(pulse_id)
        self.pulse_ids.clear()
    
    def _animate(self):
        """Animate the pulsing effect"""
        if not self.is_animating:
            return
        
        # Clear old pulse circles
        for pulse_id in self.pulse_ids:
            self.canvas.delete(pulse_id)
        self.pulse_ids.clear()
        
        # Create new pulse circle
        if self.pulse_radius <= self.max_radius:
            x, y = 60, 60  # Center of the dot
            pulse_id = self.canvas.create_oval(
                x - self.pulse_radius, y - self.pulse_radius,
                x + self.pulse_radius, y + self.pulse_radius,
                outline=Theme.get_color('accent_primary'),
                width=1,
                stipple='gray50'
            )
            self.pulse_ids.append(pulse_id)
            
            self.pulse_radius += 2
        
        # Schedule next animation frame
        self.animation_id = self.canvas.after(self.pulse_speed, self._animate)

class MiniJarvisGUI:
    """Main GUI for Mini Jarvis"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Mini Jarvis - Voice Assistant")
        self.root.geometry("600x500")
        self.root.configure(bg=Theme.get_color('bg_primary'))
        
        # Initialize assistant
        self.assistant = MiniJarvis()
        self.assistant.set_callbacks(
            status_callback=self._update_status,
            response_callback=self._update_response,
            site_selection_callback=self._show_site_selection
        )
        
        # GUI state
        self.is_listening = False
        self.current_modal = None
        
        self._create_widgets()
        self._setup_bindings()
        
        # Start assistant
        self.assistant.start()
    
    def _create_widgets(self):
        """Create main GUI widgets"""
        # Main container
        main_frame = tk.Frame(self.root, **Theme.get_frame_style())
        main_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="🤖 Mini Jarvis",
            font=Theme.get_font('title'),
            fg=Theme.get_color('accent_primary'),
            **Theme.get_label_style()
        )
        title_label.pack(pady=(0, 20))
        
        # Listening indicator canvas
        self.canvas = tk.Canvas(
            main_frame,
            width=120,
            height=120,
            **Theme.get_canvas_style()
        )
        self.canvas.pack(pady=(0, 20))
        
        # Create listening indicator
        self.listening_indicator = ListeningIndicator(self.canvas)
        
        # Control buttons
        button_frame = tk.Frame(main_frame, **Theme.get_frame_style())
        button_frame.pack(pady=(0, 20))
        
        self.listen_button = tk.Button(
            button_frame,
            text="🎤 Start Listening",
            command=self._toggle_listening,
            **Theme.get_button_style()
        )
        self.listen_button.pack(side='left', padx=(0, 10))
        
        self.stop_button = tk.Button(
            button_frame,
            text="⏹️ Stop",
            command=self._stop_assistant,
            **Theme.get_button_style()
        )
        self.stop_button.pack(side='left')
        
        # Status display
        status_frame = tk.Frame(main_frame, **Theme.get_frame_style())
        status_frame.pack(fill='x', pady=(0, 20))
        
        status_label = tk.Label(
            status_frame,
            text="Status:",
            font=Theme.get_font('heading'),
            **Theme.get_label_style()
        )
        status_label.pack(anchor='w')
        
        self.status_var = tk.StringVar(value="Ready")
        self.status_display = tk.Label(
            status_frame,
            textvariable=self.status_var,
            font=Theme.get_font('body'),
            fg=Theme.get_color('text_secondary'),
            **Theme.get_label_style()
        )
        self.status_display.pack(anchor='w', pady=(5, 0))
        
        # Response display
        response_frame = tk.Frame(main_frame, **Theme.get_frame_style())
        response_frame.pack(fill='both', expand=True)
        
        response_label = tk.Label(
            response_frame,
            text="Response:",
            font=Theme.get_font('heading'),
            **Theme.get_label_style()
        )
        response_label.pack(anchor='w')
        
        # Response text with scrollbar
        response_text_frame = tk.Frame(response_frame, **Theme.get_frame_style())
        response_text_frame.pack(fill='both', expand=True, pady=(5, 0))
        
        self.response_text = tk.Text(
            response_text_frame,
            height=8,
            wrap='word',
            bg=Theme.get_color('bg_secondary'),
            fg=Theme.get_color('text_primary'),
            font=Theme.get_font('body'),
            relief='sunken',
            borderwidth=Theme.get_layout('border_width')
        )
        
        scrollbar = tk.Scrollbar(response_text_frame, orient='vertical', command=self.response_text.yview)
        self.response_text.configure(yscrollcommand=scrollbar.set)
        
        self.response_text.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Initial response
        self.response_text.insert('1.0', "Mini Jarvis is ready! Click 'Start Listening' to begin.")
    
    def _setup_bindings(self):
        """Setup keyboard and window bindings"""
        # Bind window close
        self.root.protocol("WM_DELETE_WINDOW", self._on_closing)
        
        # Bind spacebar to toggle listening
        self.root.bind('<space>', lambda e: self._toggle_listening())
        
        # Bind escape to stop listening
        self.root.bind('<Escape>', lambda e: self._stop_listening())
    
    def _toggle_listening(self):
        """Toggle listening state"""
        if self.is_listening:
            self._stop_listening()
        else:
            self._start_listening()
    
    def _start_listening(self):
        """Start listening for voice commands"""
        if self.is_listening:
            return
        
        self.is_listening = True
        self.listen_button.config(text="🎤 Stop Listening")
        
        # Start listening indicator animation
        self.listening_indicator.start_animation()
        
        # Start assistant listening
        self.assistant.start_listening()
    
    def _stop_listening(self):
        """Stop listening for voice commands"""
        if not self.is_listening:
            return
        
        self.is_listening = False
        self.listen_button.config(text="🎤 Start Listening")
        
        # Stop listening indicator animation
        self.listening_indicator.stop_animation()
        
        # Stop assistant listening
        self.assistant.stop_listening()
    
    def _stop_assistant(self):
        """Stop the entire assistant"""
        self._stop_listening()
        self.assistant.stop()
        self.status_var.set("Assistant stopped")
    
    def _update_status(self, status: str):
        """Update status display"""
        self.status_var.set(status)
    
    def _update_response(self, response: str):
        """Update response display"""
        # Clear previous response
        self.response_text.delete('1.0', tk.END)
        
        # Insert new response
        self.response_text.insert('1.0', response)
        
        # Scroll to top
        self.response_text.see('1.0')
    
    def _show_site_selection(self, title: str, site_options: List[Tuple[str, str]]):
        """Show site selection modal"""
        # Close existing modal if any
        if self.current_modal:
            self.current_modal.modal.destroy()
        
        # Create new modal
        self.current_modal = SiteSelectionModal(
            self.root,
            title,
            site_options,
            self._on_site_selected
        )
    
    def _on_site_selected(self, site: Optional[str]):
        """Handle site selection result"""
        if site:
            self.assistant.select_site(site)
        else:
            self.assistant.cancel_site_selection()
        
        self.current_modal = None
    
    def _on_closing(self):
        """Handle window closing"""
        if self.current_modal:
            self.current_modal.modal.destroy()
        
        self.assistant.stop()
        self.root.destroy()
    
    def run(self):
        """Start the GUI main loop"""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self._on_closing()

def main():
    """Main entry point for GUI"""
    try:
        app = MiniJarvisGUI()
        app.run()
    except Exception as e:
        print(f"GUI Error: {e}")
        messagebox.showerror("Error", f"Failed to start GUI: {e}")

if __name__ == "__main__":
    main()
