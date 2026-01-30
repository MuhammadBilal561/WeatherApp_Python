"""
Loading overlay component with animation
"""
import customtkinter as ctk
from ui.styles.themes import DARK_THEME

class LoadingOverlay(ctk.CTkFrame):
    def __init__(self, parent, message="Loading...", **kwargs):
        super().__init__(parent, **kwargs)
        
        self.theme = DARK_THEME
        self.message = message
        self.animation_running = False
        self.dot_count = 0
        
        self.configure(
            fg_color=self.theme["bg_color"],
            corner_radius=0
        )
        
        # Make it cover the entire parent
        self.place(relx=0, rely=0, relwidth=1, relheight=1)
        
        self._create_widgets()
        self._start_animation()
    
    def _create_widgets(self):
        """Create loading widgets"""
        
        # Center container
        container = ctk.CTkFrame(
            self,
            fg_color=self.theme["card_bg"],
            corner_radius=20,
            border_width=2,
            border_color=self.theme["border"]
        )
        container.place(relx=0.5, rely=0.5, anchor="center")
        
        # Loading spinner (using emoji animation)
        self.spinner_label = ctk.CTkLabel(
            container,
            text="🌤️",
            font=("Helvetica", 48)
        )
        self.spinner_label.pack(pady=(30, 10), padx=60)
        
        # Loading message
        self.message_label = ctk.CTkLabel(
            container,
            text=self.message,
            font=("Helvetica", 16, "bold"),
            text_color=self.theme["text_primary"]
        )
        self.message_label.pack(pady=(0, 10))
        
        # Animated dots
        self.dots_label = ctk.CTkLabel(
            container,
            text="",
            font=("Helvetica", 14),
            text_color=self.theme["text_secondary"]
        )
        self.dots_label.pack(pady=(0, 30))
    
    def _start_animation(self):
        """Start loading animation"""
        self.animation_running = True
        self._animate()
    
    def _animate(self):
        """Animate the loading indicator"""
        if not self.animation_running:
            return
        
        # Rotate weather emojis
        emojis = ["🌤️", "⛅", "🌥️", "☁️", "🌦️", "🌧️"]
        current_emoji = emojis[self.dot_count % len(emojis)]
        self.spinner_label.configure(text=current_emoji)
        
        # Animate dots
        dots = "." * ((self.dot_count % 3) + 1)
        self.dots_label.configure(text=dots)
        
        self.dot_count += 1
        
        # Continue animation
        self.after(300, self._animate)
    
    def stop(self):
        """Stop animation and remove overlay"""
        self.animation_running = False
        self.destroy()
    
    def update_message(self, message):
        """Update loading message"""
        self.message = message
        self.message_label.configure(text=message)
