"""
City selection dialog
"""
import customtkinter as ctk
from typing import List, Optional
from models.city import City
from ui.styles.themes import DARK_THEME, FONTS

class CityDialog(ctk.CTkToplevel):
    def __init__(self, parent, cities: List[City], **kwargs):
        super().__init__(parent, **kwargs)
        
        self.theme = DARK_THEME
        self.cities = cities
        self.selected_city: Optional[City] = None
        
        # Window configuration
        self.title("Select City")
        self.geometry("500x400")
        self.configure(fg_color=self.theme["bg_color"])
        
        # Make modal
        self.transient(parent)
        self.grab_set()
        
        self._create_widgets()
        
        # Center window
        self.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() - self.winfo_width()) // 2
        y = parent.winfo_y() + (parent.winfo_height() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")
    
    def _create_widgets(self):
        """Create dialog widgets"""
        
        # Title
        title = ctk.CTkLabel(
            self,
            text="Select a City",
            font=("Helvetica", 22, "bold"),
            text_color=self.theme["text_primary"]
        )
        title.pack(pady=25)
        
        if not self.cities:
            # No results message
            no_results = ctk.CTkLabel(
                self,
                text="No cities found.\nTry a different search term.",
                font=("Helvetica", 14),
                text_color=self.theme["text_secondary"]
            )
            no_results.pack(pady=60)
            
            # Close button
            close_btn = ctk.CTkButton(
                self,
                text="Close",
                command=self.destroy,
                fg_color=self.theme["accent"],
                hover_color=self.theme["accent_hover"],
                height=40,
                corner_radius=10,
                font=("Helvetica", 13, "bold")
            )
            close_btn.pack(pady=20)
            return
        
        # Scrollable frame for cities
        scroll_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=self.theme["bg_color"],
            corner_radius=10
        )
        scroll_frame.pack(fill="both", expand=True, padx=25, pady=(0, 20))
        
        # City buttons
        for city in self.cities:
            city_btn = ctk.CTkButton(
                scroll_frame,
                text=f"{city.name}, {city.country}\n📍 {city.latitude:.2f}, {city.longitude:.2f}",
                command=lambda c=city: self._select_city(c),
                fg_color=self.theme["card_bg"],
                hover_color=self.theme["card_hover"],
                border_width=2,
                border_color=self.theme["border"],
                height=70,
                corner_radius=10,
                anchor="w",
                font=("Helvetica", 13)
            )
            city_btn.pack(fill="x", pady=6, padx=10)
        
        # Cancel button
        cancel_btn = ctk.CTkButton(
            self,
            text="Cancel",
            command=self.destroy,
            fg_color=self.theme["card_hover"],
            hover_color=self.theme["border"],
            height=40,
            corner_radius=10,
            font=("Helvetica", 13)
        )
        cancel_btn.pack(pady=(0, 25), padx=25, fill="x")
    
    def _select_city(self, city: City):
        """Handle city selection"""
        self.selected_city = city
        self.destroy()
    
    def get_selected_city(self) -> Optional[City]:
        """Get the selected city"""
        return self.selected_city
