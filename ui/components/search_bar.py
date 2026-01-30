"""
City search bar component
"""
import customtkinter as ctk
from ui.styles.themes import DARK_THEME, FONTS

class SearchBar(ctk.CTkFrame):
    def __init__(self, parent, on_search=None, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.theme = DARK_THEME
        self.on_search = on_search
        
        self.configure(
            fg_color=self.theme["card_bg"],
            corner_radius=10
        )
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create search bar widgets"""
        
        # Search icon/label
        search_icon = ctk.CTkLabel(
            self,
            text="🔍",
            font=("Helvetica", 22)
        )
        search_icon.pack(side="left", padx=(20, 10))
        
        # Search entry
        self.search_entry = ctk.CTkEntry(
            self,
            placeholder_text="Search for a city (e.g., London, New York, Tokyo)...",
            font=("Helvetica", 14),
            border_width=0,
            fg_color="transparent",
            height=45
        )
        self.search_entry.pack(side="left", fill="x", expand=True, padx=10, pady=12)
        self.search_entry.bind("<Return>", self._handle_search)
        
        # Search button
        self.search_btn = ctk.CTkButton(
            self,
            text="Search",
            command=self._handle_search,
            fg_color=self.theme["accent"],
            hover_color=self.theme["accent_hover"],
            width=100,
            height=38,
            corner_radius=10,
            font=("Helvetica", 13, "bold")
        )
        self.search_btn.pack(side="right", padx=15)
    
    def _handle_search(self, event=None):
        """Handle search button click or Enter key"""
        query = self.search_entry.get().strip()
        if query and self.on_search:
            self.on_search(query)
    
    def clear(self):
        """Clear search entry"""
        self.search_entry.delete(0, 'end')
    
    def get_query(self):
        """Get current search query"""
        return self.search_entry.get().strip()
