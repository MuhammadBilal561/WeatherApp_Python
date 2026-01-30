"""
Main application window
"""
import customtkinter as ctk
from tkinter import messagebox, Menu
import threading
from typing import List, Dict
from api.weather_api import WeatherAPI, WeatherAPIError
from api.geocoding_api import GeocodingAPI
from ui.components.weather_card import WeatherCard
from ui.components.search_bar import SearchBar
from ui.components.city_dialog import CityDialog
from ui.components.forecast_panel import ForecastPanel
from ui.components.settings_panel import SettingsPanel
from ui.components.loading_overlay import LoadingOverlay
from ui.styles.themes import DARK_THEME, LIGHT_THEME, FONTS
from config.constants import WINDOW_WIDTH, WINDOW_HEIGHT, DEFAULT_CITY
from models.city import City
from utils.data_manager import DataManager

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.api = WeatherAPI()
        self.geo_api = GeocodingAPI()
        self.data_manager = DataManager()
        self.theme = DARK_THEME
        self.is_dark_mode = True
        
        # Store weather cards
        self.weather_cards: Dict[str, WeatherCard] = {}
        self.cities: List[City] = []
        self.forecast_windows: Dict[str, ForecastPanel] = {}  # Track open forecast windows
        self.loading_overlay = None
        
        # Window configuration
        self.title("Weather Dashboard")
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.configure(fg_color=self.theme["bg_color"])
        self.minsize(1000, 600)
        
        # Set theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self._create_menu_bar()
        self._create_widgets()
        self._load_saved_cities()
    
    def _create_menu_bar(self):
        """Create menu bar"""
        menubar = Menu(self)
        self.config(menu=menubar)
        
        # File menu
        file_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Add City", command=lambda: self.search_bar.search_entry.focus(), accelerator="Ctrl+N")
        file_menu.add_command(label="Refresh All", command=self._refresh_all_cities, accelerator="Ctrl+R")
        file_menu.add_separator()
        file_menu.add_command(label="Settings", command=self._show_settings, accelerator="Ctrl+,")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.quit, accelerator="Ctrl+Q")
        
        # View menu
        view_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Toggle Theme", command=self._toggle_theme, accelerator="Ctrl+T")
        
        # Help menu
        help_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self._show_about)
        
        # Bind keyboard shortcuts
        self.bind("<Control-n>", lambda e: self.search_bar.search_entry.focus())
        self.bind("<Control-r>", lambda e: self._refresh_all_cities())
        self.bind("<Control-comma>", lambda e: self._show_settings())
        self.bind("<Control-q>", lambda e: self.quit())
        self.bind("<Control-t>", lambda e: self._toggle_theme())
        
        # Carousel navigation
        self.bind("<Left>", lambda e: self._prev_page())
        self.bind("<Right>", lambda e: self._next_page())
        self.bind("<Control-Left>", lambda e: self._prev_page())
        self.bind("<Control-Right>", lambda e: self._next_page())
    
    def _show_about(self):
        """Show about dialog"""
        messagebox.showinfo(
            "About Weather Dashboard",
            "Weather Dashboard v1.0\n\n"
            "A modern weather tracking application\n\n"
            "Features:\n"
            "• Multi-city tracking\n"
            "• 7-day forecasts\n"
            "• Temperature charts\n"
            "• Dark/Light themes\n\n"
            "Powered by OpenWeatherMap API"
        )
    
    def _create_widgets(self):
        """Create all UI elements"""
        
        # Header
        header = ctk.CTkFrame(
            self,
            fg_color=self.theme["card_bg"],
            height=90,
            corner_radius=0
        )
        header.pack(fill="x", padx=0, pady=0)
        header.pack_propagate(False)
        
        # Title and subtitle
        title_frame = ctk.CTkFrame(header, fg_color="transparent")
        title_frame.pack(side="left", padx=30, pady=15)
        
        title_label = ctk.CTkLabel(
            title_frame,
            text="⛅ Weather Dashboard",
            font=("Helvetica", 26, "bold"),
            text_color=self.theme["text_primary"]
        )
        title_label.pack(anchor="w")
        
        subtitle_label = ctk.CTkLabel(
            title_frame,
            text="Track weather in multiple cities worldwide",
            font=("Helvetica", 12),
            text_color=self.theme["text_secondary"]
        )
        subtitle_label.pack(anchor="w", pady=(2, 0))
        
        # Button container
        button_container = ctk.CTkFrame(header, fg_color="transparent")
        button_container.pack(side="right", padx=30)
        
        # Settings button
        settings_btn = ctk.CTkButton(
            button_container,
            text="⚙️",
            command=self._show_settings,
            fg_color=self.theme["card_hover"],
            hover_color=self.theme["border"],
            width=45,
            height=45,
            corner_radius=10,
            font=("Helvetica", 20)
        )
        settings_btn.pack(side="right", padx=5)
        
        # Theme toggle button
        self.theme_btn = ctk.CTkButton(
            button_container,
            text="🌙",
            command=self._toggle_theme,
            fg_color=self.theme["card_hover"],
            hover_color=self.theme["border"],
            width=45,
            height=45,
            corner_radius=10,
            font=("Helvetica", 20)
        )
        self.theme_btn.pack(side="right", padx=5)
        
        # Refresh all button
        self.refresh_all_btn = ctk.CTkButton(
            button_container,
            text="🔄 Refresh",
            command=self._refresh_all_cities,
            fg_color=self.theme["accent"],
            hover_color=self.theme["accent_hover"],
            width=110,
            height=45,
            corner_radius=10,
            font=("Helvetica", 13, "bold")
        )
        self.refresh_all_btn.pack(side="right", padx=5)
        
        # Search bar
        search_container = ctk.CTkFrame(self, fg_color="transparent")
        search_container.pack(fill="x", padx=30, pady=20)
        
        self.search_bar = SearchBar(
            search_container,
            on_search=self._handle_search
        )
        self.search_bar.pack(fill="x")
        
        # Main content area - Horizontal carousel with scrolling
        content_wrapper = ctk.CTkFrame(self, fg_color="transparent")
        content_wrapper.pack(fill="both", expand=True, padx=30, pady=(0, 20))
        
        # Navigation and cards container
        nav_container = ctk.CTkFrame(content_wrapper, fg_color="transparent")
        nav_container.pack(fill="both", expand=True)
        
        # Left arrow button
        self.prev_btn = ctk.CTkButton(
            nav_container,
            text="◀",
            width=50,
            font=("Helvetica", 24),
            fg_color=self.theme["card_hover"],
            hover_color=self.theme["border"],
            command=self._prev_page,
            corner_radius=10
        )
        self.prev_btn.pack(side="left", padx=(0, 15), fill="y")
        
        # Cards display area - NO SCROLLING
        self.cards_display = ctk.CTkFrame(
            nav_container,
            fg_color="transparent"
        )
        self.cards_display.pack(side="left", fill="both", expand=True)
        
        # Right arrow button
        self.next_btn = ctk.CTkButton(
            nav_container,
            text="▶",
            width=50,
            font=("Helvetica", 24),
            fg_color=self.theme["card_hover"],
            hover_color=self.theme["border"],
            command=self._next_page,
            corner_radius=10
        )
        self.next_btn.pack(side="left", padx=(15, 0), fill="y")
        
        # Page indicator
        self.page_indicator = ctk.CTkLabel(
            content_wrapper,
            text="",
            font=("Helvetica", 12),
            text_color=self.theme["text_secondary"]
        )
        self.page_indicator.pack(pady=(10, 0))
        
        # Pagination state
        self.current_page = 0
        self.cards_per_page = 1  # Show ONE card at a time
        
        # Status bar
        status_frame = ctk.CTkFrame(
            self,
            fg_color=self.theme["card_bg"],
            height=45,
            corner_radius=0
        )
        status_frame.pack(fill="x", side="bottom")
        status_frame.pack_propagate(False)
        
        self.status_label = ctk.CTkLabel(
            status_frame,
            text="Ready",
            font=("Helvetica", 11),
            text_color=self.theme["text_secondary"]
        )
        self.status_label.pack(side="left", padx=30)
        
        self.city_count_label = ctk.CTkLabel(
            status_frame,
            text="Cities: 0",
            font=("Helvetica", 11, "bold"),
            text_color=self.theme["text_primary"]
        )
        self.city_count_label.pack(side="right", padx=30)
    
    def _load_saved_cities(self):
        """Load saved cities on startup"""
        # Show loading overlay
        self.loading_overlay = LoadingOverlay(self, "Loading saved cities...")
        
        # Load cities from file
        saved_cities = self.data_manager.load_cities()
        
        if not saved_cities:
            # Add default city if no saved cities
            self._add_default_city()
        else:
            self.cities = saved_cities
            self._load_weather_for_all_cities()
        
        # Remove loading overlay after a short delay
        self.after(1000, self._remove_loading)
    
    def _remove_loading(self):
        """Remove loading overlay"""
        if self.loading_overlay:
            self.loading_overlay.stop()
            self.loading_overlay = None
    
    def _add_default_city(self):
        """Add default city (London)"""
        thread = threading.Thread(target=self._fetch_and_add_city, args=(DEFAULT_CITY,))
        thread.daemon = True
        thread.start()
    
    def _handle_search(self, query: str):
        """Handle city search"""
        self._update_status(f"Searching for '{query}'...")
        
        thread = threading.Thread(target=self._search_cities, args=(query,))
        thread.daemon = True
        thread.start()
    
    def _search_cities(self, query: str):
        """Search for cities (runs in thread)"""
        cities = self.geo_api.search_cities(query, limit=10)
        self.after(0, self._show_city_selection, cities)
    
    def _show_city_selection(self, cities: List[City]):
        """Show city selection dialog"""
        if not cities:
            self._update_status("No cities found")
            messagebox.showinfo("No Results", f"No cities found for your search.")
            return
        
        # Show selection dialog
        dialog = CityDialog(self, cities)
        self.wait_window(dialog)
        
        selected_city = dialog.get_selected_city()
        if selected_city:
            self._add_city(selected_city)
        else:
            self._update_status("Search cancelled")
    
    def _add_city(self, city: City):
        """Add a city to the dashboard"""
        # Check if city already exists
        city_key = f"{city.name}_{city.country}"
        if city_key in self.weather_cards:
            self._update_status(f"{city.name} already added")
            messagebox.showinfo("Already Added", f"{city.name}, {city.country} is already in your dashboard.")
            return
        
        # Add to cities list
        self.cities.append(city)
        self.data_manager.save_cities(self.cities)
        
        # Fetch weather for this city
        self._update_status(f"Loading weather for {city.name}...")
        thread = threading.Thread(target=self._fetch_weather_for_city, args=(city,))
        thread.daemon = True
        thread.start()
        
        self.search_bar.clear()
    
    def _fetch_and_add_city(self, city_name: str):
        """Fetch city info and add it"""
        try:
            weather = self.api.get_current_weather(city_name)
            city = City(
                name=weather.city_name,
                country=weather.country,
                latitude=weather.latitude,
                longitude=weather.longitude,
                is_default=True
            )
            self.cities.append(city)
            self.data_manager.save_cities(self.cities)
            self.after(0, self._create_weather_card, weather)
        except WeatherAPIError as e:
            self.after(0, self._update_status, f"Error: {e}")
    
    def _load_weather_for_all_cities(self):
        """Load weather for all saved cities"""
        for city in self.cities:
            thread = threading.Thread(target=self._fetch_weather_for_city, args=(city,))
            thread.daemon = True
            thread.start()
    
    def _fetch_weather_for_city(self, city: City):
        """Fetch weather for a specific city"""
        try:
            weather = self.api.get_current_weather_by_coords(
                city.latitude,
                city.longitude
            )
            self.after(0, self._create_weather_card, weather)
        except WeatherAPIError as e:
            self.after(0, self._update_status, f"Error loading {city.name}: {e}")
    
    def _create_weather_card(self, weather):
        """Create and display a weather card"""
        city_key = f"{weather.city_name}_{weather.country}"
        
        # Create card (don't pack it yet, _layout_cards will handle it)
        card = WeatherCard(
            self.cards_display,
            weather=weather,
            on_remove=self._remove_city,
            on_forecast=self._show_forecast
        )
        
        # Store card reference
        self.weather_cards[city_key] = card
        
        # Layout all cards with pagination
        self._layout_cards()
        
        self._update_status(f"Loaded {weather.city_name}")
        self._update_city_count()
    
    def _layout_cards(self):
        """Layout weather cards in horizontal carousel"""
        # Clear existing display
        for widget in self.cards_display.winfo_children():
            widget.destroy()
        
        # Get all cards
        all_cards = list(self.weather_cards.items())
        total_cards = len(all_cards)
        
        if total_cards == 0:
            # Show empty state
            empty_label = ctk.CTkLabel(
                self.cards_display,
                text="No cities added yet.\nSearch for a city to get started!",
                font=("Helvetica", 18),
                text_color=self.theme["text_secondary"]
            )
            empty_label.pack(expand=True)
            self.prev_btn.configure(state="disabled")
            self.next_btn.configure(state="disabled")
            self.page_indicator.configure(text="")
            return
        
        # Calculate pagination
        total_pages = (total_cards + self.cards_per_page - 1) // self.cards_per_page
        self.current_page = min(self.current_page, total_pages - 1)
        
        # Get cards for current page
        start_idx = self.current_page * self.cards_per_page
        end_idx = min(start_idx + self.cards_per_page, total_cards)
        page_cards = all_cards[start_idx:end_idx]
        
        # Create container for current page cards
        page_container = ctk.CTkFrame(self.cards_display, fg_color="transparent")
        page_container.pack(fill="both", expand=True)
        
        # Display cards - ONE CARD, HORIZONTAL LAYOUT, NO SCROLLING
        for city_key, card in page_cards:
            if card.weather:
                display_card = WeatherCard(
                    page_container,
                    weather=card.weather,
                    on_remove=self._remove_city,
                    on_forecast=self._show_forecast
                )
                display_card.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Update navigation buttons
        self.prev_btn.configure(state="normal" if self.current_page > 0 else "disabled")
        self.next_btn.configure(state="normal" if self.current_page < total_pages - 1 else "disabled")
        
        # Update page indicator
        if total_pages > 1:
            self.page_indicator.configure(
                text=f"Page {self.current_page + 1} of {total_pages} • {total_cards} cities"
            )
        else:
            self.page_indicator.configure(text=f"{total_cards} {'city' if total_cards == 1 else 'cities'}")
    
    def _prev_page(self):
        """Go to previous page"""
        if self.current_page > 0:
            self.current_page -= 1
            self._layout_cards()
    
    def _next_page(self):
        """Go to next page"""
        all_cards = list(self.weather_cards.values())
        total_pages = (len(all_cards) + self.cards_per_page - 1) // self.cards_per_page
        if self.current_page < total_pages - 1:
            self.current_page += 1
            self._layout_cards()
    
    def _remove_city(self, city_name: str, country: str):
        """Remove a city from dashboard"""
        # Confirm removal
        result = messagebox.askyesno(
            "Remove City",
            f"Remove {city_name}, {country} from your dashboard?"
        )
        
        if not result:
            return
        
        city_key = f"{city_name}_{country}"
        
        # Remove card
        if city_key in self.weather_cards:
            self.weather_cards[city_key].destroy()
            del self.weather_cards[city_key]
        
        # Remove from cities list
        self.cities = [c for c in self.cities if not (c.name == city_name and c.country == country)]
        self.data_manager.save_cities(self.cities)
        
        # Re-layout cards
        self._layout_cards()
        self._update_city_count()
        self._update_status(f"Removed {city_name}")
    
    def _refresh_all_cities(self):
        """Refresh weather for all cities"""
        if not self.cities:
            return
        
        # Show loading overlay
        self.loading_overlay = LoadingOverlay(self, "Refreshing all cities...")
        
        self._update_status("Refreshing all cities...")
        self.refresh_all_btn.configure(state="disabled")
        
        for city in self.cities:
            thread = threading.Thread(target=self._refresh_city_weather, args=(city,))
            thread.daemon = True
            thread.start()
        
        # Remove loading after 2 seconds
        self.after(2000, self._remove_loading)
    
    def _refresh_city_weather(self, city: City):
        """Refresh weather for a specific city"""
        try:
            weather = self.api.get_current_weather_by_coords(
                city.latitude,
                city.longitude
            )
            self.after(0, self._update_weather_card, weather)
        except WeatherAPIError as e:
            self.after(0, self._update_status, f"Error refreshing {city.name}: {e}")
    
    def _update_weather_card(self, weather):
        """Update existing weather card"""
        city_key = f"{weather.city_name}_{weather.country}"
        
        if city_key in self.weather_cards:
            self.weather_cards[city_key].update_weather(weather)
        
        self._update_status(f"Refreshed {weather.city_name}")
        self.refresh_all_btn.configure(state="normal")
    
    def _update_status(self, message: str):
        """Update status bar message"""
        self.status_label.configure(text=message)
    
    def _update_city_count(self):
        """Update city count in status bar"""
        count = len(self.weather_cards)
        self.city_count_label.configure(text=f"Cities: {count}")
    
    def _show_forecast(self, city_name: str, country: str, lat: float, lon: float):
        """Show forecast window for a city"""
        city_key = f"{city_name}_{country}"
        
        # Check if forecast window already open
        if city_key in self.forecast_windows:
            # Bring existing window to front
            try:
                self.forecast_windows[city_key].lift()
                self.forecast_windows[city_key].focus()
                return
            except:
                # Window was closed, remove from dict
                del self.forecast_windows[city_key]
        
        self._update_status(f"Loading forecast for {city_name}...")
        
        # Fetch forecast in thread
        thread = threading.Thread(
            target=self._fetch_forecast,
            args=(city_name, country, lat, lon)
        )
        thread.daemon = True
        thread.start()
    
    def _fetch_forecast(self, city_name: str, country: str, lat: float, lon: float):
        """Fetch forecast data (runs in thread)"""
        try:
            forecast = self.api.get_forecast(lat, lon)
            self.after(0, self._display_forecast, city_name, country, forecast)
        except Exception as e:
            self.after(0, self._update_status, f"Error loading forecast: {e}")
            self.after(0, messagebox.showerror, "Forecast Error", 
                      f"Failed to load forecast for {city_name}:\n{str(e)}")
    
    def _display_forecast(self, city_name: str, country: str, forecast):
        """Display forecast in new window"""
        city_key = f"{city_name}_{country}"
        
        # Create forecast window
        forecast_window = ctk.CTkToplevel(self)
        forecast_window.title(f"Forecast - {city_name}, {country}")
        forecast_window.geometry("950x750")
        forecast_window.configure(fg_color=self.theme["bg_color"])
        
        # Make it modal and centered
        forecast_window.transient(self)
        forecast_window.grab_set()
        
        # Center the window
        forecast_window.update_idletasks()
        x = self.winfo_x() + (self.winfo_width() - forecast_window.winfo_width()) // 2
        y = self.winfo_y() + (self.winfo_height() - forecast_window.winfo_height()) // 2
        forecast_window.geometry(f"+{x}+{y}")
        
        # Create forecast panel
        panel = ForecastPanel(forecast_window, forecast=forecast)
        panel.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Store reference
        self.forecast_windows[city_key] = forecast_window
        
        # Remove from dict when closed
        def on_close():
            if city_key in self.forecast_windows:
                del self.forecast_windows[city_key]
            forecast_window.grab_release()
            forecast_window.destroy()
        
        forecast_window.protocol("WM_DELETE_WINDOW", on_close)
        
        self._update_status(f"Forecast loaded for {city_name}")
    
    def _toggle_theme(self):
        """Toggle between dark and light themes"""
        self.is_dark_mode = not self.is_dark_mode
        
        if self.is_dark_mode:
            self.theme = DARK_THEME
            ctk.set_appearance_mode("dark")
            self.theme_btn.configure(text="🌙")
        else:
            self.theme = LIGHT_THEME
            ctk.set_appearance_mode("light")
            self.theme_btn.configure(text="☀️")
        
        # Update main window colors
        self.configure(fg_color=self.theme["bg_color"])
        
        # Reload all weather cards with new theme
        self._reload_ui()
        
        self._update_status(f"Switched to {'Dark' if self.is_dark_mode else 'Light'} mode")
    
    def _reload_ui(self):
        """Reload UI with new theme"""
        # Store current weather data
        weather_data = {}
        for city_key, card in self.weather_cards.items():
            if card.weather:
                weather_data[city_key] = card.weather
        
        # Clear all cards
        for card in self.weather_cards.values():
            card.destroy()
        self.weather_cards.clear()
        
        # Recreate cards with new theme
        for city_key, weather in weather_data.items():
            self._create_weather_card(weather)
    
    def _show_settings(self):
        """Show settings panel"""
        settings_panel = SettingsPanel(self, on_save=self._on_settings_saved)
    
    def _on_settings_saved(self):
        """Handle settings saved"""
        self._update_status("Settings saved successfully")
        # Could reload data with new settings here
