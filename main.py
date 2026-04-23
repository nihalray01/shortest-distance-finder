import osmnx as ox
import matplotlib.pyplot as plt
from graph import MapGraph

# Load the city map (will download first time, then use cache)
g = MapGraph("Dehradun, Uttarakhand, India")

# Ask user for start and destination
start = input("Enter starting location: ")
end = input("Enter destination: ")

# Compute shortest route
route, distance = g.get_route(start, end)

if route is None:
    print("Please try again with a different location name.")
else:
    print(f"\n🚗 Shortest Distance: {distance/1000:.2f} km")
    fig, ax = ox.plot_graph_route(g.G, route, show=False, close=False)
    plt.show()