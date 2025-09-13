# NASA Space Explorer Dashboard

## Overview

This project is a Python-based dashboard that visualizes various NASA space data, including near-Earth objects, Mars rover timelines, solar system views, ISS tracking, asteroid analysis, mission status, Mars weather simulation, and a Milky Way galaxy simulation. It fetches real-time data from NASA APIs and presents it in an interactive matplotlib-based dashboard.

The dashboard is built using Python and leverages libraries like Matplotlib, NumPy, Requests, and Seaborn for data visualization and API interactions.

## Features

- **Near Earth Objects Tracker**: Bar chart showing total and hazardous asteroids over the next 7 days.
- **Mars Rover Timeline**: Horizontal bar chart of Mars rover mission durations.
- **Solar System Orbital View**: Stylized representation of planets orbiting the Sun.
- **ISS Real-Time Location**: Map-like plot of the International Space Station's current position.
- **Asteroid Size Distribution**: Scatter plot analyzing asteroid diameters and hazard levels.
- **Active Space Missions Status**: Bar chart displaying mission health and status.
- **Mars Weather Simulation**: Line chart simulating Martian temperature and pressure.
- **Milky Way Galaxy Simulation**: Scatter plot simulating spiral arms and central bulge.

## Requirements

- Python 3.8 or higher
- Dependencies (listed in `requirements.txt`):
  - matplotlib
  - numpy
  - requests
  - seaborn
  - pillow

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/nasa-space-explorer.git
   cd nasa-space-explorer
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Obtain a NASA API key from [https://api.nasa.gov/](https://api.nasa.gov/) and replace the default key in `nasa_api.py` if needed.

## Usage

Run the main script to generate and save the dashboard:

```
python main.py
```

- This will fetch data from NASA APIs, create the visualizations, and save the output as `nasa_space_dashboard.png`.
- Uncomment `plt.show()` in `main.py` to display the dashboard interactively.

### Customization

- Modify API parameters in `nasa_api.py` (e.g., rover sol, camera).
- Adjust visualization styles in `visualizations.py`.
- Change the grid layout or add new subplots in `dashboard.py`.

## Project Structure

```
nasa-space-explorer/
├── nasa_api.py          # NASA API client and data fetching methods
├── visualizations.py    # Individual visualization functions
├── dashboard.py         # Dashboard assembly and subplot creation
├── main.py              # Entry point to run the application
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## API Key

The code uses a default NASA API key, but for production or heavy usage, register your own key at [https://api.nasa.gov/](https://api.nasa.gov/).

## Limitations

- Some visualizations use simulated data (e.g., Mars weather, galaxy).
- Requires internet access for API calls.
- The ISS location uses an external API (open-notify.org).

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for improvements.

## License

This project is licensed under the MIT License.