# ⛅ Weather Dashboard

A modern, professional desktop weather application built with Python and CustomTkinter. Track weather in multiple cities with beautiful visualizations, detailed forecasts, and an intuitive interface.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)

## ✨ Features

### Core Features
- 🌍 **Multi-City Tracking** - Monitor weather in unlimited cities worldwide
- 🔄 **Auto-Refresh** - Configurable automatic weather updates
- 📊 **7-Day Forecast** - Detailed daily weather predictions
- ⏰ **Hourly Forecast** - 48-hour detailed forecasts (3-hour intervals)
- 📈 **Weather Charts** - Temperature trends and precipitation graphs
- 🎨 **Dark/Light Themes** - Switch between beautiful themes instantly
- ⚙️ **Customizable Settings** - Configure units, refresh rates, and preferences
- 🔍 **City Search** - Search and add any city globally
- 💾 **Data Persistence** - Your cities and settings are saved automatically

### Weather Data
- Current temperature and "feels like" temperature
- Weather conditions with emoji icons
- Humidity, wind speed & direction
- Atmospheric pressure
- Visibility distance
- Precipitation probability
- Last update timestamp

### User Interface
- Modern, clean design
- Horizontal card layout (one city at a time)
- Arrow navigation between cities
- Keyboard shortcuts
- Menu bar with quick actions
- Loading animations
- Responsive design

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- OpenWeatherMap API key (free)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/weather-dashboard.git
cd weather-dashboard
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Get your API key**
- Sign up at [OpenWeatherMap](https://openweathermap.org/)
- Get your free API key from [API Keys page](https://home.openweathermap.org/api_keys)

4. **Configure API key**
- Rename `.env.example` to `.env`
- Add your API key:
```env
OPENWEATHER_API_KEY=your_api_key_here
```

5. **Run the application**
```bash
python main.py
```

## 📖 Usage

### Basic Operations
- **Add City**: Search in the search bar, select from results
- **Navigate Cities**: Use arrow buttons (◀ ▶) or Left/Right arrow keys
- **Remove City**: Click the ✕ button on the card
- **Refresh**: Click "🔄 Refresh" button or press `Ctrl+R`
- **View Forecast**: Click "📊 View Forecast" button on any card
- **Toggle Theme**: Click theme button (🌙/☀️) or press `Ctrl+T`
- **Settings**: Click ⚙️ button or press `Ctrl+,`

### Keyboard Shortcuts
- `Ctrl+N` - Focus search bar (add city)
- `Ctrl+R` - Refresh all cities
- `Ctrl+T` - Toggle theme
- `Ctrl+,` - Open settings
- `Ctrl+Q` - Exit application
- `Left/Right Arrow` - Navigate between cities

### Viewing Forecasts
1. Click "📊 View Forecast" on any weather card
2. Switch between tabs:
   - **Hourly (48h)** - Detailed 3-hour interval forecasts
   - **Daily (7 days)** - Week-long weather predictions
   - **Charts** - Temperature trends and precipitation graphs

## 🛠️ Technology Stack

- **Python 3.13** - Programming language
- **CustomTkinter 5.2.2** - Modern UI framework
- **OpenWeatherMap API** - Weather data provider
- **Matplotlib 3.10.8** - Data visualization
- **Requests 2.32.5** - HTTP client
- **Pillow 12.1.0** - Image handling

## 📁 Project Structure

```
weather-dashboard/
├── main.py                 # Application entry point
├── config/                 # Configuration files
│   ├── constants.py        # App constants
│   └── settings.py         # Settings manager
├── api/                    # API clients
│   ├── weather_api.py      # Weather data API
│   └── geocoding_api.py    # City search API
├── models/                 # Data models
│   ├── weather.py          # Weather data structures
│   ├── city.py             # City information
│   └── forecast.py         # Forecast data
├── ui/                     # User interface
│   ├── main_window.py      # Main application window
│   ├── components/         # UI components
│   │   ├── weather_card.py
│   │   ├── forecast_panel.py
│   │   ├── chart_widget.py
│   │   ├── search_bar.py
│   │   ├── city_dialog.py
│   │   ├── settings_panel.py
│   │   └── loading_overlay.py
│   └── styles/
│       └── themes.py       # Color themes
├── utils/                  # Utility functions
│   └── data_manager.py     # Data persistence
├── data/                   # User data (auto-created)
│   ├── cities.json
│   └── settings.json
├── requirements.txt        # Python dependencies
├── .env.example           # API key template
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## ⚙️ Configuration

### Settings
Access via ⚙️ button or `Ctrl+,`:
- **Temperature Units**: Metric (°C) or Imperial (°F)
- **Wind Speed Units**: m/s, km/h, or mph
- **Theme**: Dark or Light mode
- **Auto-Refresh**: Enable/disable automatic updates
- **Refresh Interval**: 5-60 minutes

### API Limits (Free Tier)
- 1,000 API calls per day
- 60 calls per minute
- Current weather + 5-day forecast included

## 🚢 Deployment

### Build Executable
```bash
python build.py
```

This creates a standalone executable in the `release/` folder.

For detailed deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Weather data provided by [OpenWeatherMap](https://openweathermap.org/)
- UI framework: [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)
- Charts: [Matplotlib](https://matplotlib.org/)

## 📧 Contact

For questions or support, please open an issue on GitHub.

## 🌟 Star History

If you find this project useful, please consider giving it a star ⭐

---

**Made with ❤️ using Python**
