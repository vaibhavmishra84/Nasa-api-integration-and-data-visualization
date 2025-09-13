# main.py
import matplotlib.pyplot as plt
from dashboard import create_space_dashboard

def main():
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
    
if __name__ == "__main__":
    main()