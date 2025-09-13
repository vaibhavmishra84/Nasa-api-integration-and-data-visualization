import requests
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Circle
import numpy as np
from datetime import datetime, timedelta
import json
from PIL import Image
from io import BytesIO
import seaborn as sns

# Set the style for beautiful plots
plt.style.use('dark_background')
sns.set_palette("viridis")

class NASASpaceExplorer:
    def __init__(self, api_key="Y6Hrx4Txd2jJHF7UpYIUmW36weT5LcW2z2ltUIk8"):
        """
        Initialize NASA Space Explorer
        Get your free API key from: https://api.nasa.gov/
        """
        self.api_key = api_key
        self.base_url = "https://api.nasa.gov"
        
    def get_mars_rover_photos(self, sol=1000, camera="FHAZ", rover="curiosity"):
        """Get Mars Rover photos"""
        url = f"{self.base_url}/mars-photos/api/v1/rovers/{rover}/photos"
        params = {
            'sol': sol,
            'camera': camera,
            'api_key': self.api_key
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            return response.json().get('photos', [])[:5]  # Limit to 5 photos
        except Exception as e:
            print(f"Error fetching Mars rover data: {e}")
            return []
    
    def get_near_earth_objects(self, days=7):
        """Get Near Earth Objects (Asteroids)"""
        start_date = datetime.now().strftime('%Y-%m-%d')
        end_date = (datetime.now() + timedelta(days=days)).strftime('%Y-%m-%d')
        
        url = f"{self.base_url}/neo/rest/v1/feed"
        params = {
            'start_date': start_date,
            'end_date': end_date,
            'api_key': self.api_key
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            return response.json().get('near_earth_objects', {})
        except Exception as e:
            print(f"Error fetching NEO data: {e}")
            return {}
    
    def get_apod(self):
        """Get Astronomy Picture of the Day"""
        url = f"{self.base_url}/planetary/apod"
        params = {'api_key': self.api_key}
        
        try:
            response = requests.get(url, params=params, timeout=10)
            return response.json()
        except Exception as e:
            print(f"Error fetching APOD: {e}")
            return {}
    
    def get_iss_location(self):
        """Get current ISS location"""
        try:
            response = requests.get("http://api.open-notify.org/iss-now.json", timeout=10)
            return response.json()
        except Exception as e:
            print(f"Error fetching ISS location: {e}")
            return {}

def create_space_dashboard():
    """Create an amazing NASA space dashboard"""
    # Initialize NASA API client
    nasa = NASASpaceExplorer()
    
    # Create the main figure with subplots
    fig = plt.figure(figsize=(20, 16))
    fig.suptitle('🚀 NASA SPACE EXPLORER DASHBOARD 🌌', 
                 fontsize=28, fontweight='bold', color='white', y=0.95)
    
    # Create a grid layout
    gs = fig.add_gridspec(4, 4, hspace=0.3, wspace=0.3)
    
    # 1. Near Earth Objects Visualization
    ax1 = fig.add_subplot(gs[0, :2])
    create_neo_visualization(ax1, nasa)
    
    # 2. Mars Rover Mission Timeline
    ax2 = fig.add_subplot(gs[0, 2:])
    create_mars_timeline(ax2, nasa)
    
    # 3. Solar System Overview
    ax3 = fig.add_subplot(gs[1, :2])
    create_solar_system(ax3)
    
    # 4. ISS Orbit Tracker
    ax4 = fig.add_subplot(gs[1, 2:])
    create_iss_tracker(ax4, nasa)
    
    # 5. Asteroid Size Distribution
    ax5 = fig.add_subplot(gs[2, :2])
    create_asteroid_analysis(ax5, nasa)
    
    # 6. Space Mission Status
    ax6 = fig.add_subplot(gs[2, 2:])
    create_mission_status(ax6)
    
    # 7. Mars Weather Simulation
    ax7 = fig.add_subplot(gs[3, :2])
    create_mars_weather(ax7)
    
    # 8. Galaxy Visualization
    ax8 = fig.add_subplot(gs[3, 2:])
    create_galaxy_simulation(ax8)
    
    plt.tight_layout()
    return fig

def create_neo_visualization(ax, nasa):
    """Visualize Near Earth Objects"""
    ax.set_title('🌍 NEAR EARTH OBJECTS - ASTEROID TRACKER', 
                fontsize=16, fontweight='bold', pad=20)
    
    neo_data = nasa.get_near_earth_objects()
    
    if neo_data:
        dates = []
        counts = []
        hazardous_counts = []
        
        for date, objects in neo_data.items():
            dates.append(date)
            counts.append(len(objects))
            hazardous_counts.append(sum(1 for obj in objects if obj.get('is_potentially_hazardous_asteroid', False)))
        
        x = np.arange(len(dates))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, counts, width, label='Total Asteroids', 
                      color='#00ff41', alpha=0.8, edgecolor='white')
        bars2 = ax.bar(x + width/2, hazardous_counts, width, label='Potentially Hazardous', 
                      color='#ff4444', alpha=0.8, edgecolor='white')
        
        ax.set_xlabel('Date', fontweight='bold')
        ax.set_ylabel('Number of Asteroids', fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels([d.split('-')[2] + '/' + d.split('-')[1] for d in dates], rotation=45)
        ax.legend(loc='upper right')
        ax.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for bar in bars1:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom', fontweight='bold')
        
        for bar in bars2:
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{int(height)}', ha='center', va='bottom', 
                       fontweight='bold', color='#ff4444')
    else:
        ax.text(0.5, 0.5, 'Unable to fetch NEO data\nCheck API connection', 
               ha='center', va='center', transform=ax.transAxes, 
               fontsize=14, color='orange')

def create_mars_timeline(ax, nasa):
    """Create Mars rover mission timeline"""
    ax.set_title('🔴 MARS ROVER EXPLORATION TIMELINE', 
                fontsize=16, fontweight='bold', pad=20)
    
    # Mars rover missions data
    rovers = {
        'Sojourner': {'start': 1997, 'end': 1997, 'color': '#ff6b6b'},
        'Spirit': {'start': 2004, 'end': 2010, 'color': '#4ecdc4'},
        'Opportunity': {'start': 2004, 'end': 2018, 'color': '#45b7d1'},
        'Curiosity': {'start': 2012, 'end': 2024, 'color': '#96ceb4'},
        'Perseverance': {'start': 2021, 'end': 2024, 'color': '#ffeaa7'}
    }
    
    y_pos = np.arange(len(rovers))
    
    for i, (rover, data) in enumerate(rovers.items()):
        start = data['start']
        end = data['end']
        duration = end - start
        
        # Create timeline bar
        ax.barh(i, duration, left=start, height=0.6, 
               color=data['color'], alpha=0.8, edgecolor='white', linewidth=2)
        
        # Add rover name
        ax.text(start - 1, i, rover, ha='right', va='center', 
               fontweight='bold', fontsize=12)
        
        # Add duration text
        ax.text(start + duration/2, i, f'{duration} years', 
               ha='center', va='center', fontweight='bold', color='black')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels([])
    ax.set_xlabel('Year', fontweight='bold')
    ax.set_xlim(1995, 2025)
    ax.grid(True, alpha=0.3, axis='x')
    
    # Add current year indicator
    current_year = datetime.now().year
    ax.axvline(x=current_year, color='yellow', linestyle='--', linewidth=3, alpha=0.8)
    ax.text(current_year, len(rovers)-0.5, f'Now ({current_year})', 
           rotation=90, ha='right', va='top', fontweight='bold', color='yellow')

def create_solar_system(ax):
    """Create a beautiful solar system visualization"""
    ax.set_title('☀️ SOLAR SYSTEM ORBITAL VIEW', 
                fontsize=16, fontweight='bold', pad=20)
    
    # Planet data: (distance_au, size, color, name)
    planets = [
        (0.39, 0.05, '#8c7853', 'Mercury'),
        (0.72, 0.08, '#ffc649', 'Venus'),
        (1.0, 0.09, '#6b93d6', 'Earth'),
        (1.52, 0.07, '#c1440e', 'Mars'),
        (5.20, 0.3, '#d8ca9d', 'Jupiter'),
        (9.58, 0.25, '#fad5a5', 'Saturn'),
        (19.20, 0.15, '#4fd0e7', 'Uranus'),
        (30.05, 0.14, '#4b70dd', 'Neptune')
    ]
    
    # Draw Sun
    sun = Circle((0, 0), 0.1, color='#ffff00', ec='orange', linewidth=3)
    ax.add_patch(sun)
    ax.text(0, -0.15, 'SUN', ha='center', va='top', fontweight='bold', color='yellow')
    
    # Draw planets and orbits
    for distance, size, color, name in planets:
        # Draw orbit
        orbit = Circle((0, 0), distance, fill=False, color='white', alpha=0.3, linestyle='--')
        ax.add_patch(orbit)
        
        # Calculate planet position (random angle for visualization)
        angle = np.random.uniform(0, 2*np.pi)
        x = distance * np.cos(angle)
        y = distance * np.sin(angle)
        
        # Draw planet
        planet = Circle((x, y), size, color=color, ec='white', linewidth=1)
        ax.add_patch(planet)
        
        # Add planet label
        ax.text(x, y + size + 0.1, name, ha='center', va='bottom', 
               fontsize=8, fontweight='bold')
    
    ax.set_xlim(-32, 32)
    ax.set_ylim(-32, 32)
    ax.set_aspect('equal')
    ax.axis('off')

def create_iss_tracker(ax, nasa):
    """Track International Space Station"""
    ax.set_title('🛰️ ISS REAL-TIME LOCATION TRACKER', 
                fontsize=16, fontweight='bold', pad=20)
    
    iss_data = nasa.get_iss_location()
    
    if iss_data and 'iss_position' in iss_data:
        lat = float(iss_data['iss_position']['latitude'])
        lon = float(iss_data['iss_position']['longitude'])
        
        # Create world map representation
        world_img = np.random.rand(180, 360, 3) * 0.3  # Dark background
        world_img[60:120, :] *= 0.5  # Darker equatorial region
        
        ax.imshow(world_img, extent=[-180, 180, -90, 90], aspect='auto')
        
        # Plot ISS position
        ax.plot(lon, lat, 'ro', markersize=15, label='ISS Current Position')
        ax.plot(lon, lat, 'yo', markersize=8)
        
        # Add ISS trail (simulated)
        trail_lons = [lon + i*2 for i in range(-10, 0)]
        trail_lats = [lat + np.sin(i*0.5)*5 for i in range(-10, 0)]
        ax.plot(trail_lons, trail_lats, 'r--', alpha=0.6, linewidth=2, label='ISS Trail')
        
        # Add location info
        timestamp = datetime.fromtimestamp(iss_data['timestamp']).strftime('%H:%M:%S UTC')
        ax.text(0.02, 0.98, f'ISS Location:\nLat: {lat:.2f}°\nLon: {lon:.2f}°\nTime: {timestamp}', 
               transform=ax.transAxes, va='top', ha='left', 
               bbox=dict(boxstyle="round,pad=0.3", facecolor='black', alpha=0.8),
               fontsize=10, fontweight='bold')
        
        ax.set_xlabel('Longitude', fontweight='bold')
        ax.set_ylabel('Latitude', fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right')
        
    else:
        ax.text(0.5, 0.5, 'Unable to fetch ISS location\nCheck internet connection', 
               ha='center', va='center', transform=ax.transAxes, 
               fontsize=14, color='orange')

def create_asteroid_analysis(ax, nasa):
    """Analyze asteroid size distribution"""
    ax.set_title('🌌 ASTEROID SIZE DISTRIBUTION ANALYSIS', 
                fontsize=16, fontweight='bold', pad=20)
    
    neo_data = nasa.get_near_earth_objects()
    
    if neo_data:
        diameters = []
        hazardous_status = []
        
        for date, objects in neo_data.items():
            for obj in objects:
                diameter_data = obj.get('estimated_diameter', {}).get('kilometers', {})
                if diameter_data:
                    avg_diameter = (diameter_data.get('estimated_diameter_min', 0) + 
                                  diameter_data.get('estimated_diameter_max', 0)) / 2
                    diameters.append(avg_diameter)
                    hazardous_status.append(obj.get('is_potentially_hazardous_asteroid', False))
        
        if diameters:
            # Create scatter plot
            colors = ['#ff4444' if h else '#44ff44' for h in hazardous_status]
            scatter = ax.scatter(range(len(diameters)), diameters, 
                               c=colors, s=100, alpha=0.7, edgecolors='white')
            
            # Add trend line
            z = np.polyfit(range(len(diameters)), diameters, 1)
            p = np.poly1d(z)
            ax.plot(range(len(diameters)), p(range(len(diameters))), 
                   "r--", alpha=0.8, linewidth=2, label='Trend Line')
            
            ax.set_xlabel('Asteroid Index', fontweight='bold')
            ax.set_ylabel('Estimated Diameter (km)', fontweight='bold')
            ax.grid(True, alpha=0.3)
            
            # Add legend
            ax.scatter([], [], c='#ff4444', s=100, label='Potentially Hazardous')
            ax.scatter([], [], c='#44ff44', s=100, label='Non-Hazardous')
            ax.legend(loc='upper right')
            
            # Add statistics
            avg_diameter = np.mean(diameters)
            max_diameter = np.max(diameters)
            hazardous_count = sum(hazardous_status)
            
            stats_text = f'Total: {len(diameters)}\nAvg Diameter: {avg_diameter:.3f} km\nMax Diameter: {max_diameter:.3f} km\nHazardous: {hazardous_count}'
            ax.text(0.02, 0.98, stats_text, transform=ax.transAxes, 
                   va='top', ha='left', fontsize=10, fontweight='bold',
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='black', alpha=0.8))
        else:
            ax.text(0.5, 0.5, 'No asteroid data available', 
                   ha='center', va='center', transform=ax.transAxes, 
                   fontsize=14, color='orange')
    else:
        ax.text(0.5, 0.5, 'Unable to fetch asteroid data', 
               ha='center', va='center', transform=ax.transAxes, 
               fontsize=14, color='orange')

def create_mission_status(ax):
    """Show current space mission status"""
    ax.set_title('🚀 ACTIVE SPACE MISSIONS STATUS', 
                fontsize=16, fontweight='bold', pad=20)
    
    missions = [
        ('ISS', 'Operational', '#00ff41', 98),
        ('Perseverance', 'Active', '#4ecdc4', 92),
        ('Curiosity', 'Active', '#45b7d1', 88),
        ('Parker Solar Probe', 'Cruising', '#ffeaa7', 95),
        ('Voyager 1', 'Interstellar', '#ff6b6b', 45),
        ('Voyager 2', 'Interstellar', '#ff6b6b', 42),
        ('New Horizons', 'Extended Mission', '#96ceb4', 78),
        ('JWST', 'Operational', '#00ff41', 99)
    ]
    
    y_positions = np.arange(len(missions))
    
    for i, (mission, status, color, health) in enumerate(missions):
        # Mission status bar
        ax.barh(i, health, color=color, alpha=0.7, height=0.6, edgecolor='white')
        
        # Mission name and status
        ax.text(-2, i, f'{mission}', ha='right', va='center', fontweight='bold')
        ax.text(health + 1, i, f'{status} ({health}%)', ha='left', va='center', fontsize=10)
    
    ax.set_xlim(-25, 110)
    ax.set_ylim(-0.5, len(missions) - 0.5)
    ax.set_xlabel('Mission Health (%)', fontweight='bold')
    ax.set_yticks([])
    ax.grid(True, alpha=0.3, axis='x')
    ax.set_title('Mission Health Status', loc='center')

def create_mars_weather(ax):
    """Simulate Mars weather data"""
    ax.set_title('🌡️ MARS WEATHER SIMULATION', 
                fontsize=16, fontweight='bold', pad=20)
    
    # Generate simulated Mars weather data
    days = np.arange(1, 31)
    temp_high = -20 + 15 * np.sin(days * 0.2) + np.random.normal(0, 5, len(days))
    temp_low = temp_high - 30 - np.random.normal(10, 3, len(days))
    pressure = 600 + 50 * np.sin(days * 0.15) + np.random.normal(0, 20, len(days))
    
    # Create dual y-axis plot
    ax2 = ax.twinx()
    
    # Temperature plot
    ax.fill_between(days, temp_low, temp_high, alpha=0.3, color='red', label='Temperature Range')
    ax.plot(days, temp_high, 'r-', linewidth=2, marker='o', label='High Temp (°C)')
    ax.plot(days, temp_low, 'b-', linewidth=2, marker='s', label='Low Temp (°C)')
    
    # Pressure plot
    ax2.plot(days, pressure, 'g-', linewidth=2, alpha=0.7, label='Pressure (Pa)', marker='^')
    
    ax.set_xlabel('Sol (Mars Day)', fontweight='bold')
    ax.set_ylabel('Temperature (°C)', fontweight='bold', color='red')
    ax2.set_ylabel('Pressure (Pa)', fontweight='bold', color='green')
    
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper left')
    ax2.legend(loc='upper right')
    
    # Add current conditions box
    current_high = temp_high[-1]
    current_low = temp_low[-1]
    current_pressure = pressure[-1]
    
    conditions_text = f'Current Mars Conditions:\nHigh: {current_high:.1f}°C\nLow: {current_low:.1f}°C\nPressure: {current_pressure:.0f} Pa'
    ax.text(0.02, 0.02, conditions_text, transform=ax.transAxes, 
           va='bottom', ha='left', fontsize=10, fontweight='bold',
           bbox=dict(boxstyle="round,pad=0.3", facecolor='maroon', alpha=0.8))

def create_galaxy_simulation(ax):
    """Create a beautiful galaxy spiral visualization"""
    ax.set_title('🌌 MILKY WAY GALAXY SIMULATION', 
                fontsize=16, fontweight='bold', pad=20)
    
    # Generate spiral galaxy
    t = np.linspace(0, 6*np.pi, 1000)
    r = t
    
    # Main spiral arms
    x1 = r * np.cos(t) + np.random.normal(0, 0.1, len(t))
    y1 = r * np.sin(t) + np.random.normal(0, 0.1, len(t))
    
    x2 = r * np.cos(t + np.pi) + np.random.normal(0, 0.1, len(t))
    y2 = r * np.sin(t + np.pi) + np.random.normal(0, 0.1, len(t))
    
    # Plot spiral arms with varying colors
    colors1 = plt.cm.plasma(np.linspace(0, 1, len(t)))
    colors2 = plt.cm.viridis(np.linspace(0, 1, len(t)))
    
    ax.scatter(x1, y1, c=colors1, s=1, alpha=0.8)
    ax.scatter(x2, y2, c=colors2, s=1, alpha=0.8)
    
    # Add central bulge
    central_stars = 500
    central_r = np.random.exponential(2, central_stars)
    central_theta = np.random.uniform(0, 2*np.pi, central_stars)
    central_x = central_r * np.cos(central_theta)
    central_y = central_r * np.sin(central_theta)
    
    ax.scatter(central_x, central_y, c='yellow', s=np.random.uniform(1, 5, central_stars), 
              alpha=0.9, marker='*')
    
    # Add our solar system
    ax.plot(8, 0, 'ro', markersize=10, label='Solar System Location')
    ax.annotate('Our Solar System', xy=(8, 0), xytext=(12, 5),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=12, fontweight='bold', color='red')
    
    ax.set_xlim(-20, 20)
    ax.set_ylim(-20, 20)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Add galaxy stats
    stats_text = 'Milky Way Stats:\n• ~100 billion stars\n• Diameter: ~100,000 ly\n• Age: ~13.6 billion years'
    ax.text(0.02, 0.98, stats_text, transform=ax.transAxes, 
           va='top', ha='left', fontsize=10, fontweight='bold',
           bbox=dict(boxstyle="round,pad=0.3", facecolor='black', alpha=0.8))

if __name__ == "__main__":
    print("🚀 Initializing NASA Space Explorer Dashboard...")
    print("📡 Fetching data from NASA APIs...")
    
    # Create and display the dashboard
    fig = create_space_dashboard()
    
    # Save the dashboard
    plt.savefig('nasa_space_dashboard.png', dpi=300, bbox_inches='tight', 
                facecolor='black', edgecolor='none')
    
    print("✨ Dashboard created successfully!")
    print("💾 Saved as 'nasa_space_dashboard.png'")
    
    # Show the dashboard
    # plt.show()