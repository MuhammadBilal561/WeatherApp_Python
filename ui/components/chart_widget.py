"""
Chart widget for displaying weather data visualizations
"""
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from typing import List
from models.forecast import Forecast
from ui.styles.themes import DARK_THEME

class ChartWidget(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.theme = DARK_THEME
        self.configure(
            fg_color=self.theme["card_bg"],
            corner_radius=15,
            border_width=2,
            border_color=self.theme["border"]
        )
        
        self.figure = None
        self.canvas = None
    
    def create_temperature_chart(self, forecast: Forecast):
        """Create temperature trend chart"""
        
        # Clear existing chart
        if self.canvas:
            self.canvas.get_tk_widget().destroy()
        
        # Create figure with dark theme
        self.figure = Figure(figsize=(8, 3.5), dpi=100, facecolor=self.theme["card_bg"])
        ax = self.figure.add_subplot(111)
        
        # Set dark theme for plot
        ax.set_facecolor(self.theme["bg_color"])
        for spine in ax.spines.values():
            spine.set_color(self.theme["border"])
        ax.tick_params(colors=self.theme["text_secondary"], labelsize=9)
        
        # Extract data
        days = [day.day_name for day in forecast.daily]
        temp_max = [day.temp_max for day in forecast.daily]
        temp_min = [day.temp_min for day in forecast.daily]
        
        # Plot lines with better styling
        ax.plot(days, temp_max, marker='o', linewidth=2.5, 
                color=self.theme["accent"], label='High', markersize=7,
                markerfacecolor=self.theme["accent"], markeredgewidth=0)
        ax.plot(days, temp_min, marker='o', linewidth=2.5, 
                color=self.theme["info"], label='Low', markersize=7,
                markerfacecolor=self.theme["info"], markeredgewidth=0)
        
        # Fill area between lines
        ax.fill_between(range(len(days)), temp_min, temp_max, 
                        alpha=0.15, color=self.theme["accent"])
        
        # Labels and title
        ax.set_xlabel('Day', color=self.theme["text_primary"], fontsize=10, fontweight='bold')
        ax.set_ylabel('Temperature (°C)', color=self.theme["text_primary"], fontsize=10, fontweight='bold')
        ax.set_title('7-Day Temperature Trend', 
                    color=self.theme["text_primary"], fontsize=13, fontweight='bold', pad=15)
        
        legend = ax.legend(facecolor=self.theme["card_bg"], 
                          edgecolor=self.theme["border"],
                          labelcolor=self.theme["text_primary"],
                          fontsize=9, framealpha=0.9)
        
        ax.grid(True, alpha=0.15, color=self.theme["border"], linestyle='--', linewidth=0.5)
        
        # Tight layout
        self.figure.tight_layout(pad=1.5)
        
        # Create canvas
        self.canvas = FigureCanvasTkAgg(self.figure, self)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=15, pady=15)
    
    def create_precipitation_chart(self, forecast: Forecast):
        """Create precipitation probability chart"""
        
        # Clear existing chart
        if self.canvas:
            self.canvas.get_tk_widget().destroy()
        
        # Create figure
        self.figure = Figure(figsize=(8, 4), facecolor=self.theme["card_bg"])
        ax = self.figure.add_subplot(111)
        
        # Set dark theme
        ax.set_facecolor(self.theme["bg_color"])
        ax.spines['bottom'].set_color(self.theme["border"])
        ax.spines['top'].set_color(self.theme["border"])
        ax.spines['left'].set_color(self.theme["border"])
        ax.spines['right'].set_color(self.theme["border"])
        ax.tick_params(colors=self.theme["text_secondary"])
        
        # Extract data
        days = [day.day_name for day in forecast.daily]
        precipitation = [day.precipitation_percent for day in forecast.daily]
        
        # Create bar chart
        bars = ax.bar(days, precipitation, color=self.theme["info"], alpha=0.7)
        
        # Color bars based on precipitation level
        for i, bar in enumerate(bars):
            if precipitation[i] > 70:
                bar.set_color(self.theme["error"])
            elif precipitation[i] > 40:
                bar.set_color(self.theme["warning"])
            else:
                bar.set_color(self.theme["info"])
        
        # Labels and title
        ax.set_xlabel('Day', color=self.theme["text_primary"], fontsize=10)
        ax.set_ylabel('Precipitation (%)', color=self.theme["text_primary"], fontsize=10)
        ax.set_title('7-Day Precipitation Probability', 
                    color=self.theme["text_primary"], fontsize=12, fontweight='bold')
        ax.set_ylim(0, 100)
        ax.grid(True, alpha=0.2, color=self.theme["border"], axis='y')
        
        # Add percentage labels on bars
        for i, (bar, pct) in enumerate(zip(bars, precipitation)):
            if pct > 0:
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
                       f'{pct}%', ha='center', va='bottom',
                       color=self.theme["text_primary"], fontsize=9)
        
        # Tight layout
        self.figure.tight_layout()
        
        # Create canvas
        self.canvas = FigureCanvasTkAgg(self.figure, self)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
    
    def create_hourly_temperature_chart(self, forecast: Forecast):
        """Create hourly temperature chart"""
        
        # Clear existing chart
        if self.canvas:
            self.canvas.get_tk_widget().destroy()
        
        # Create figure
        self.figure = Figure(figsize=(10, 4), facecolor=self.theme["card_bg"])
        ax = self.figure.add_subplot(111)
        
        # Set dark theme
        ax.set_facecolor(self.theme["bg_color"])
        ax.spines['bottom'].set_color(self.theme["border"])
        ax.spines['top'].set_color(self.theme["border"])
        ax.spines['left'].set_color(self.theme["border"])
        ax.spines['right'].set_color(self.theme["border"])
        ax.tick_params(colors=self.theme["text_secondary"])
        
        # Extract data (first 24 hours)
        hours = [h.timestamp.strftime('%H:%M') for h in forecast.hourly[:8]]
        temps = [h.temperature for h in forecast.hourly[:8]]
        
        # Plot line
        ax.plot(hours, temps, marker='o', linewidth=2.5, 
                color=self.theme["accent"], markersize=8)
        
        # Fill area under curve
        ax.fill_between(range(len(hours)), temps, alpha=0.3, color=self.theme["accent"])
        
        # Labels and title
        ax.set_xlabel('Time', color=self.theme["text_primary"], fontsize=10)
        ax.set_ylabel('Temperature (°C)', color=self.theme["text_primary"], fontsize=10)
        ax.set_title('24-Hour Temperature Trend', 
                    color=self.theme["text_primary"], fontsize=12, fontweight='bold')
        ax.grid(True, alpha=0.2, color=self.theme["border"])
        
        # Rotate x labels
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Tight layout
        self.figure.tight_layout()
        
        # Create canvas
        self.canvas = FigureCanvasTkAgg(self.figure, self)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
