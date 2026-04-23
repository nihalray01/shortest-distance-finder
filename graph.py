import osmnx as ox
import networkx as nx
import os
import pickle

class MapGraph:
    def __init__(self, place, cache_file="map.graph"):
        self.cache_file = cache_file

        if os.path.exists(cache_file):
            print("Loading map from cache... 🗂️")
            with open(cache_file, 'rb') as f:
                self.G = pickle.load(f)
        else:
            print("Downloading map data... ⏳")
            self.G = ox.graph_from_place(place, network_type='drive')
            with open(cache_file, 'wb') as f:
                pickle.dump(self.G, f)
            print("Map saved for future use ✅")

    def get_route(self, start_place, end_place):
        try:
            start_coords = ox.geocode(start_place + ", Uttarakhand, India")
            end_coords = ox.geocode(end_place + ", Uttarakhand, India")
        except Exception as e:
            print(f"❌ Could not find location: {e}")
            print("💡 Try entering a more specific place name.")
            return None, None

        start_node = ox.distance.nearest_nodes(self.G, start_coords[1], start_coords[0])
        end_node = ox.distance.nearest_nodes(self.G, end_coords[1], end_coords[0])
        route = nx.shortest_path(self.G, start_node, end_node, weight='length')
        distance = nx.shortest_path_length(self.G, start_node, end_node, weight='length')
        return route, distance