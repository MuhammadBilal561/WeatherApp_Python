"""
Settings panel component
"""
import customtkinter as ctk
from ui.styles.themes import DARK_THEME, FONTS
from config.settings import Settings

class SettingsPanel(ctk.CTkToplevel):
    def __init__(self, parent, on_save=None, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.theme = DARK_THEME
        self.on_save = on_save
        self.settings = Settings()
        
        # Window configuration
        self.title("Settings")
        self.geometry("500x600")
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
        """Create settings widgets"""
        
        # Header
        header = ctk.CTkFrame(self, fg_color=self.theme["card_bg"])
        header.pack(fill="x", padx=20, pady=20)
        
        title = ctk.CTkLabel(
            header,
            text="⚙️ Settings",
            font=FONTS["large"],
            text_color=self.theme["text_primary"]
        )
        title.pack(pady=15)
        
        # Scrollable content
        content = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )
        content.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Units Section
        units_frame = self._create_section(content, "Units")
        
        # Temperature unit
        temp_label = ctk.CTkLabel(
            units_frame,
            text="Temperature:",
            font=FONTS["medium"],
            text_color=self.theme["text_primary"]
        )
        temp_label.pack(anchor="w", pady=(10, 5))
        
        self.temp_var = ctk.StringVar(value=self.settings.get("units", "metric"))
        temp_options = ctk.CTkSegmentedButton(
            units_frame,
            values=["metric", "imperial"],
            variable=self.temp_var,
            fg_color=self.theme["card_bg"],
            selected_color=self.theme["accent"],
            selected_hover_color=self.theme["accent_hover"]
        )
        temp_options.pack(fill="x", pady=5)
        
        # Wind speed unit
        wind_label = ctk.CTkLabel(
            units_frame,
            text="Wind Speed:",
            font=FONTS["medium"],
            text_color=self.theme["text_primary"]
        )
        wind_label.pack(anchor="w", pady=(15, 5))
        
        self.wind_var = ctk.StringVar(value=self.settings.get("wind_speed_unit", "m/s"))
        wind_options = ctk.CTkSegmentedButton(
            units_frame,
            values=["m/s", "km/h", "mph"],
            variable=self.wind_var,
            fg_color=self.theme["card_bg"],
            selected_color=self.theme["accent"],
            selected_hover_color=self.theme["accent_hover"]
        )
        wind_options.pack(fill="x", pady=5)
        
        # Appearance Section
        appearance_frame = self._create_section(content, "Appearance")
        
        # Theme
        theme_label = ctk.CTkLabel(
            appearance_frame,
            text="Theme:",
            font=FONTS["medium"],
            text_color=self.theme["text_primary"]
        )
        theme_label.pack(anchor="w", pady=(10, 5))
        
        self.theme_var = ctk.StringVar(value=self.settings.get("theme", "dark"))
        theme_options = ctk.CTkSegmentedButton(
            appearance_frame,
            values=["dark", "light"],
            variable=self.theme_var,
            fg_color=self.theme["card_bg"],
            selected_color=self.theme["accent"],
            selected_hover_color=self.theme["accent_hover"]
        )
        theme_options.pack(fill="x", pady=5)
        
        # Auto-refresh Section
        refresh_frame = self._create_section(content, "Auto-Refresh")
        
        self.auto_refresh_var = ctk.BooleanVar(
            value=self.settings.get("auto_refresh", True)
        )
        auto_refresh_switch = ctk.CTkSwitch(
            refresh_frame,
            text="Enable auto-refresh",
            variable=self.auto_refresh_var,
            font=FONTS["medium"],
            fg_color=self.theme["border"],
            progress_color=self.theme["accent"]
        )
        auto_refresh_switch.pack(anchor="w", pady=10)
        
        # Refresh interval
        interval_label = ctk.CTkLabel(
            refresh_frame,
            text="Refresh interval (minutes):",
            font=FONTS["small"],
            text_color=self.theme["text_secondary"]
        )
        interval_label.pack(anchor="w", pady=(10, 5))
        
        self.interval_var = ctk.IntVar(
            value=self.settings.get("refresh_interval", 600) // 60
        )
        interval_slider = ctk.CTkSlider(
            refresh_frame,
            from_=5,
            to=60,
            number_of_steps=11,
            variable=self.interval_var,
            fg_color=self.theme["border"],
            progress_color=self.theme["accent"],
            button_color=self.theme["accent"],
            button_hover_color=self.theme["accent_hover"]
        )
        interval_slider.pack(fill="x", pady=5)
        
        self.interval_value_label = ctk.CTkLabel(
            refresh_frame,
            text=f"{self.interval_var.get()} minutes",
            font=FONTS["small"],
            text_color=self.theme["text_secondary"]
        )
        self.interval_value_label.pack(anchor="w", pady=5)
        
        # Update label when slider changes
        def update_interval_label(*args):
            self.interval_value_label.configure(text=f"{self.interval_var.get()} minutes")
        self.interval_var.trace_add("write", update_interval_label)
        
        # Buttons
        button_frame = ctk.CTkFrame(self, fg_color="transparent")
        button_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        # Save button
        save_btn = ctk.CTkButton(
            button_frame,
            text="Save Settings",
            command=self._save_settings,
            fg_color=self.theme["accent"],
            hover_color=self.theme["accent_hover"],
            height=40
        )
        save_btn.pack(side="left", expand=True, fill="x", padx=(0, 10))
        
        # Cancel button
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="Cancel",
            command=self.destroy,
            fg_color=self.theme["border"],
            hover_color=self.theme["card_hover"],
            height=40
        )
        cancel_btn.pack(side="right", expand=True, fill="x", padx=(10, 0))
    
    def _create_section(self, parent, title: str) -> ctk.CTkFrame:
        """Create a settings section"""
        frame = ctk.CTkFrame(
            parent,
            fg_color=self.theme["card_bg"],
            corner_radius=10,
            border_width=2,
            border_color=self.theme["border"]
        )
        frame.pack(fill="x", pady=10)
        
        section_title = ctk.CTkLabel(
            frame,
            text=title,
            font=FONTS["medium"],
            text_color=self.theme["text_primary"]
        )
        section_title.pack(anchor="w", padx=15, pady=(15, 5))
        
        return frame
    
    def _save_settings(self):
        """Save settings and close"""
        # Update settings
        self.settings.set("units", self.temp_var.get())
        self.settings.set("wind_speed_unit", self.wind_var.get())
        self.settings.set("theme", self.theme_var.get())
        self.settings.set("auto_refresh", self.auto_refresh_var.get())
        self.settings.set("refresh_interval", self.interval_var.get() * 60)
        
        # Call callback
        if self.on_save:
            self.on_save()
        
        self.destroy()
