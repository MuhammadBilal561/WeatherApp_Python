"""
Forecast panel component - displays hourly and daily forecasts
"""
import customtkinter as ctk
from models.forecast import Forecast, DailyForecast, HourlyForecast
from ui.styles.themes import DARK_THEME, FONTS
from ui.components.chart_widget import ChartWidget

class ForecastPanel(ctk.CTkFrame):
    def __init__(self, parent, forecast: Forecast = None, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.forecast = forecast
        self.theme = DARK_THEME
        
        self.configure(
            fg_color=self.theme["card_bg"],
            corner_radius=15,
            border_width=2,
            border_color=self.theme["border"]
        )
        
        self._create_widgets()
        
        if forecast:
            self.update_forecast(forecast)
    
    def _create_widgets(self):
        """Create forecast panel widgets"""
        
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        title = ctk.CTkLabel(
            header,
            text="📅 Weather Forecast",
            font=FONTS["large"],
            text_color=self.theme["text_primary"]
        )
        title.pack(side="left")
        
        # Close button
        self.close_btn = ctk.CTkButton(
            header,
            text="✕",
            width=30,
            height=30,
            font=("Helvetica", 16),
            fg_color=self.theme["error"],
            hover_color="#c0392b",
            command=self.destroy
        )
        self.close_btn.pack(side="right")
        
        # Tabs for hourly and daily
        self.tabview = ctk.CTkTabview(
            self,
            fg_color=self.theme["bg_color"],
            segmented_button_fg_color=self.theme["card_hover"],
            segmented_button_selected_color=self.theme["accent"],
            segmented_button_selected_hover_color=self.theme["accent_hover"]
        )
        self.tabview.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # Create tabs
        self.tabview.add("Hourly (48h)")
        self.tabview.add("Daily (7 days)")
        self.tabview.add("Charts")
        
        # Hourly forecast container
        self.hourly_container = ctk.CTkScrollableFrame(
            self.tabview.tab("Hourly (48h)"),
            fg_color="transparent"
        )
        self.hourly_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Daily forecast container
        self.daily_container = ctk.CTkFrame(
            self.tabview.tab("Daily (7 days)"),
            fg_color="transparent"
        )
        self.daily_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Charts container
        self.charts_container = ctk.CTkScrollableFrame(
            self.tabview.tab("Charts"),
            fg_color="transparent"
        )
        self.charts_container.pack(fill="both", expand=True, padx=10, pady=10)
    
    def update_forecast(self, forecast: Forecast):
        """Update forecast data"""
        self.forecast = forecast
        
        # Clear existing widgets
        for widget in self.hourly_container.winfo_children():
            widget.destroy()
        for widget in self.daily_container.winfo_children():
            widget.destroy()
        for widget in self.charts_container.winfo_children():
            widget.destroy()
        
        # Display hourly forecast
        self._display_hourly_forecast()
        
        # Display daily forecast
        self._display_daily_forecast()
        
        # Display charts
        self._display_charts()
    
    def _display_hourly_forecast(self):
        """Display hourly forecast items"""
        
        for hour in self.forecast.hourly:
            hour_card = self._create_hourly_card(hour)
            hour_card.pack(fill="x", pady=5)
    
    def _create_hourly_card(self, hour: HourlyForecast) -> ctk.CTkFrame:
        """Create a single hourly forecast card"""
        
        card = ctk.CTkFrame(
            self.hourly_container,
            fg_color=self.theme["card_hover"],
            corner_radius=10,
            height=80
        )
        
        # Time
        time_label = ctk.CTkLabel(
            card,
            text=hour.timestamp.strftime('%H:%M\n%a'),
            font=FONTS["small"],
            text_color=self.theme["text_primary"],
            width=60
        )
        time_label.pack(side="left", padx=15)
        
        # Weather icon
        icon = self._get_weather_icon(hour.condition_main)
        icon_label = ctk.CTkLabel(
            card,
            text=icon,
            font=("Helvetica", 28),
            width=50
        )
        icon_label.pack(side="left", padx=10)
        
        # Temperature
        temp_label = ctk.CTkLabel(
            card,
            text=f"{round(hour.temperature)}°",
            font=("Helvetica", 20, "bold"),
            text_color=self.theme["accent"],
            width=60
        )
        temp_label.pack(side="left", padx=10)
        
        # Condition
        condition_label = ctk.CTkLabel(
            card,
            text=hour.condition_description.title(),
            font=FONTS["small"],
            text_color=self.theme["text_secondary"],
            width=120,
            anchor="w"
        )
        condition_label.pack(side="left", padx=10)
        
        # Precipitation
        if hour.pop > 0:
            pop_label = ctk.CTkLabel(
                card,
                text=f"💧 {hour.precipitation_percent}%",
                font=FONTS["small"],
                text_color=self.theme["info"],
                width=60
            )
            pop_label.pack(side="left", padx=10)
        
        # Wind
        wind_label = ctk.CTkLabel(
            card,
            text=f"💨 {hour.wind_speed} m/s",
            font=FONTS["tiny"],
            text_color=self.theme["text_secondary"],
            width=80
        )
        wind_label.pack(side="left", padx=10)
        
        return card
    
    def _display_daily_forecast(self):
        """Display daily forecast items in grid"""
        
        for idx, day in enumerate(self.forecast.daily):
            day_card = self._create_daily_card(day)
            row = idx // 2
            col = idx % 2
            day_card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Configure grid
        self.daily_container.grid_columnconfigure(0, weight=1)
        self.daily_container.grid_columnconfigure(1, weight=1)
    
    def _create_daily_card(self, day: DailyForecast) -> ctk.CTkFrame:
        """Create a single daily forecast card"""
        
        card = ctk.CTkFrame(
            self.daily_container,
            fg_color=self.theme["card_hover"],
            corner_radius=10
        )
        
        # Date
        date_label = ctk.CTkLabel(
            card,
            text=day.date.strftime('%A\n%b %d'),
            font=FONTS["medium"],
            text_color=self.theme["text_primary"]
        )
        date_label.pack(pady=(15, 5))
        
        # Weather icon
        icon = self._get_weather_icon(day.condition_main)
        icon_label = ctk.CTkLabel(
            card,
            text=icon,
            font=("Helvetica", 40)
        )
        icon_label.pack(pady=5)
        
        # Condition
        condition_label = ctk.CTkLabel(
            card,
            text=day.condition_description.title(),
            font=FONTS["small"],
            text_color=self.theme["text_secondary"]
        )
        condition_label.pack(pady=5)
        
        # Temperature range
        temp_frame = ctk.CTkFrame(card, fg_color="transparent")
        temp_frame.pack(pady=10)
        
        temp_max = ctk.CTkLabel(
            temp_frame,
            text=f"{round(day.temp_max)}°",
            font=("Helvetica", 24, "bold"),
            text_color=self.theme["accent"]
        )
        temp_max.pack(side="left", padx=5)
        
        temp_min = ctk.CTkLabel(
            temp_frame,
            text=f"{round(day.temp_min)}°",
            font=("Helvetica", 18),
            text_color=self.theme["text_secondary"]
        )
        temp_min.pack(side="left", padx=5)
        
        # Details
        details_frame = ctk.CTkFrame(card, fg_color="transparent")
        details_frame.pack(pady=10, padx=15)
        
        # Precipitation
        if day.pop > 0:
            pop_label = ctk.CTkLabel(
                details_frame,
                text=f"💧 Rain: {day.precipitation_percent}%",
                font=FONTS["tiny"],
                text_color=self.theme["info"]
            )
            pop_label.pack(anchor="w", pady=2)
        
        # Humidity
        humidity_label = ctk.CTkLabel(
            details_frame,
            text=f"💧 Humidity: {day.humidity}%",
            font=FONTS["tiny"],
            text_color=self.theme["text_secondary"]
        )
        humidity_label.pack(anchor="w", pady=2)
        
        # Wind
        wind_label = ctk.CTkLabel(
            details_frame,
            text=f"💨 Wind: {day.wind_speed:.1f} m/s",
            font=FONTS["tiny"],
            text_color=self.theme["text_secondary"]
        )
        wind_label.pack(anchor="w", pady=2)
        
        return card
    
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
    
    def _display_charts(self):
        """Display weather charts"""
        
        # Temperature trend chart
        temp_chart = ChartWidget(self.charts_container)
        temp_chart.create_temperature_chart(self.forecast)
        temp_chart.pack(fill="x", pady=10)
        
        # Precipitation chart
        precip_chart = ChartWidget(self.charts_container)
        precip_chart.create_precipitation_chart(self.forecast)
        precip_chart.pack(fill="x", pady=10)
        
        # Hourly temperature chart
        hourly_chart = ChartWidget(self.charts_container)
        hourly_chart.create_hourly_temperature_chart(self.forecast)
        hourly_chart.pack(fill="x", pady=10)
