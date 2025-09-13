# dashboard.py
import matplotlib.pyplot as plt
from nasa_api import NASASpaceExplorer
from visualizations import (create_neo_visualization, create_mars_timeline, create_solar_system,
                            create_iss_tracker, create_asteroid_analysis, create_mission_status,
                            create_mars_weather, create_galaxy_simulation)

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