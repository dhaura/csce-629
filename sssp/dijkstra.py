import heapq

class Node:
    def __init__(self, id):
        self.id = id
        self.neighbours = {}

    def add_neighbour(self, node, weight):
        self.neighbours[node] = weight

class MinPriorityQueue:
    def __init__(self):
        self.queue = []

    def insert(self, key, priority):
        heapq.heappush(self.queue, (priority, key))

    def pop(self):
        priority, key = heapq.heappop(self.queue)
        return key, priority

    def update(self, key, priority):
        for i in range(len(self.queue)):
            if self.queue[i][1] == key:
                self.queue[i] = (priority, key)
                heapq.heapify(self.queue)
                return

    def is_empty(self):
        return len(self.queue) == 0
        
def verify_undirected_graph(nodes):
    mismatches = []
    for node_id, node in nodes.items():
        for neighbour_id, weight in node.neighbours.items():
            if neighbour_id not in nodes:
                mismatches.append((node_id, neighbour_id, weight, 'Missing neighbour node'))
                continue
            neighbour_node = nodes[neighbour_id]
            reverse_weight = neighbour_node.neighbours.get(node_id)
            if reverse_weight != weight:
                mismatches.append((node_id, neighbour_id, weight, reverse_weight))
    return mismatches

nodes = {}

with open('./input/distance.csv', 'r') as file:
    for line in file:
        source_id, dest_id, weight = map(int, line.strip().split(','))

        if source_id not in nodes:
            nodes[source_id] = Node(source_id)
        if dest_id not in nodes:
            nodes[dest_id] = Node(dest_id)

        nodes[source_id].add_neighbour(dest_id, weight)

print('Number of mismatches: ', len(verify_undirected_graph(nodes)))
print('Number of nodes: ', len(nodes))

distances = {}
parents = {}
queue = MinPriorityQueue()

for node_id, node in nodes.items():
    distances[node_id] = float('inf')
    parents[node_id] = None
    queue.insert(node_id, float('inf'))

parents[1] = None
distances[1] = 0
queue.update(1, 0)

while not queue.is_empty():
    u, distance_u = queue.pop()
    for v, weight in nodes.get(u).neighbours.items():
        distance_uv = distances[u] + weight
        if distance_uv < distances[v]:
            distances[v] = distance_uv
            parents[v] = u
            queue.update(v, distance_uv)

shortest_path_destination = None
shortest_path_length = float('inf')

for destination in [6, 8, 9, 15, 16, 22]:
    if distances[destination] < shortest_path_length:
        shortest_path_destination = destination
        shortest_path_length = distances[destination]

    shortest_path = []
    current_node = destination
    while current_node is not None:
        shortest_path.append(current_node)
        current_node = parents[current_node]
    shortest_path.reverse()
    print('Shortest path to desitnation: ', destination, ' path: ', shortest_path, ' distance: ', distances[destination])

print('\nThe final most likely destination: ', shortest_path_destination, ' distance: ', shortest_path_length)
