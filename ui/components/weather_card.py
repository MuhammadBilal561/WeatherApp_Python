"""
Weather card component - displays current weather
"""
import customtkinter as ctk
from models.weather import CurrentWeather
from ui.styles.themes import DARK_THEME, FONTS

class WeatherCard(ctk.CTkFrame):
    def __init__(self, parent, weather: CurrentWeather = None, on_remove=None, on_forecast=None, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.weather = weather
        self.theme = DARK_THEME
        self.on_remove = on_remove
        self.on_forecast = on_forecast
        
        self.configure(
            fg_color=self.theme["card_bg"],
            corner_radius=20,
            border_width=2,
            border_color=self.theme["border"]
        )
        # Don't set fixed width/height - let it be responsive
        
        self._create_widgets()
        
        if weather:
            self.update_weather(weather)
    
    def _create_widgets(self):
        """Create all UI elements - HORIZONTAL LAYOUT"""
        
        # Header with city name and remove button
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=30, pady=(20, 10))
        
        # City name
        self.city_label = ctk.CTkLabel(
            header_frame,
            text="--",
            font=("Helvetica", 22, "bold"),
            text_color=self.theme["text_primary"]
        )
        self.city_label.pack(side="left")
        
        # Remove button
        if self.on_remove:
            self.remove_btn = ctk.CTkButton(
                header_frame,
                text="✕",
                width=35,
                height=35,
                font=("Helvetica", 16, "bold"),
                fg_color=self.theme["error"],
                hover_color="#dc2626",
                corner_radius=8,
                command=self._handle_remove
            )
            self.remove_btn.pack(side="right")
        
        # MAIN HORIZONTAL LAYOUT - Everything in one row
        main_row = ctk.CTkFrame(self, fg_color="transparent")
        main_row.pack(fill="both", expand=True, padx=30, pady=10)
        
        # LEFT: Icon and condition
        left_section = ctk.CTkFrame(main_row, fg_color="transparent")
        left_section.pack(side="left", padx=20)
        
        self.condition_icon = ctk.CTkLabel(
            left_section,
            text="☁️",
            font=("Helvetica", 70)
        )
        self.condition_icon.pack()
        
        self.condition_label = ctk.CTkLabel(
            left_section,
            text="--",
            font=("Helvetica", 14),
            text_color=self.theme["text_secondary"]
        )
        self.condition_label.pack(pady=(5, 0))
        
        # CENTER: Temperature
        center_section = ctk.CTkFrame(main_row, fg_color="transparent")
        center_section.pack(side="left", padx=30)
        
        self.temp_label = ctk.CTkLabel(
            center_section,
            text="--°",
            font=("Helvetica", 65, "bold"),
            text_color=self.theme["accent"]
        )
        self.temp_label.pack()
        
        self.feels_like_label = ctk.CTkLabel(
            center_section,
            text="Feels like --°",
            font=("Helvetica", 13),
            text_color=self.theme["text_secondary"]
        )
        self.feels_like_label.pack()
        
        # RIGHT: Details in 2x2 grid
        right_section = ctk.CTkFrame(main_row, fg_color="transparent")
        right_section.pack(side="left", padx=20, fill="both", expand=True)
        
        # Configure grid
        right_section.grid_columnconfigure(0, weight=1)
        right_section.grid_columnconfigure(1, weight=1)
        
        # Details
        self.humidity_label = self._create_compact_detail(right_section, "💧", "Humidity", 0, 0)
        self.wind_label = self._create_compact_detail(right_section, "💨", "Wind", 0, 1)
        self.pressure_label = self._create_compact_detail(right_section, "🌡️", "Pressure", 1, 0)
        self.visibility_label = self._create_compact_detail(right_section, "👁️", "Visibility", 1, 1)
        
        # Bottom row: Updated time and forecast button
        bottom_row = ctk.CTkFrame(self, fg_color="transparent")
        bottom_row.pack(fill="x", padx=30, pady=(10, 20))
        
        self.updated_label = ctk.CTkLabel(
            bottom_row,
            text="Updated: --",
            font=("Helvetica", 10),
            text_color=self.theme["text_secondary"]
        )
        self.updated_label.pack(side="left")
        
        # View Forecast button
        if self.on_forecast:
            self.forecast_btn = ctk.CTkButton(
                bottom_row,
                text="📊 View Forecast",
                command=self._handle_forecast,
                fg_color=self.theme["info"],
                hover_color="#0891b2",
                height=35,
                corner_radius=10,
                font=("Helvetica", 12, "bold")
            )
            self.forecast_btn.pack(side="right")
    
    def _create_compact_detail(self, parent, icon, label, row, col):
        """Create a compact detail item"""
        frame = ctk.CTkFrame(parent, fg_color=self.theme["card_hover"], corner_radius=8)
        frame.grid(row=row, column=col, sticky="ew", pady=5, padx=5)
        
        inner = ctk.CTkFrame(frame, fg_color="transparent")
        inner.pack(fill="both", padx=10, pady=8)
        
        icon_label = ctk.CTkLabel(inner, text=icon, font=("Helvetica", 20))
        icon_label.pack(side="left", padx=(0, 8))
        
        text_frame = ctk.CTkFrame(inner, fg_color="transparent")
        text_frame.pack(side="left")
        
        title_label = ctk.CTkLabel(
            text_frame,
            text=label,
            font=("Helvetica", 9),
            text_color=self.theme["text_secondary"],
            anchor="w"
        )
        title_label.pack(anchor="w")
        
        value_label = ctk.CTkLabel(
            text_frame,
            text="--",
            font=("Helvetica", 13, "bold"),
            text_color=self.theme["text_primary"],
            anchor="w"
        )
        value_label.pack(anchor="w")
        
        return value_label
    
    def _handle_remove(self):
        """Handle remove button click"""
        if self.on_remove and self.weather:
            self.on_remove(self.weather.city_name, self.weather.country)
    
    def _handle_forecast(self):
        """Handle forecast button click"""
        if self.on_forecast and self.weather:
            self.on_forecast(self.weather.city_name, self.weather.country, 
                           self.weather.latitude, self.weather.longitude)
    
    def update_weather(self, weather: CurrentWeather):
        """Update card with new weather data"""
        self.weather = weather
        
        # Update labels
        self.city_label.configure(
            text=f"{weather.city_name}, {weather.country}"
        )
        
        self.temp_label.configure(
            text=f"{round(weather.temperature.current)}°"
        )
        
        # Weather condition icon
        icon = self._get_weather_icon(weather.condition.main)
        self.condition_icon.configure(text=icon)
        
        self.condition_label.configure(
            text=weather.condition.description.title()
        )
        
        self.feels_like_label.configure(
            text=f"Feels like {round(weather.temperature.feels_like)}°"
        )
        
        self.humidity_label.configure(
            text=f"{weather.humidity}%"
        )
        
        self.wind_label.configure(
            text=f"{weather.wind.speed} m/s {weather.wind.direction}"
        )
        
        self.pressure_label.configure(
            text=f"{weather.pressure} hPa"
        )
        
        # Visibility in km
        visibility_km = weather.visibility / 1000
        self.visibility_label.configure(
            text=f"{visibility_km:.1f} km"
        )
        
        self.updated_label.configure(
            text=f"Updated: {weather.timestamp.strftime('%H:%M')}"
        )
    
    def _get_weather_icon(self, condition: str) -> str:
        """Get emoji icon for weather condition"""
        icons = {
            "Clear": "☀️",
            "Clouds": "☁️",
            "Rain": "🌧️",
            "Drizzle": "🌦️",
            "Thunderstorm": "⛈️",
            "Snow": "❄️",
            "Mist": "🌫️",
            "Fog": "🌫️",
            "Haze": "🌫️",
            "Smoke": "🌫️",
            "Dust": "🌫️",
            "Sand": "🌫️",
            "Ash": "🌫️",
            "Squall": "💨",
            "Tornado": "🌪️"
        }
        return icons.get(condition, "🌤️")
