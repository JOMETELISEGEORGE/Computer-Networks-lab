import heapq

network = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

def static_route(src, dest):
    static_table = {('A', 'D'): ['A', 'B', 'C', 'D']}
    return static_table.get((src, dest), "No static route found")

def rip_routing(graph, start):
    distance = {node: float('inf') for node in graph}
    distance[start] = 0

    updated = True
    while updated:
        updated = False
        for u in graph:
            for v in graph[u]:
                if distance[u] + graph[u][v] < distance[v]:
                    distance[v] = distance[u] + graph[u][v]
                    updated = True
    return distance

def ospf_routing(graph, start):
    pq = [(0, start)]
    distance = {node: float('inf') for node in graph}
    distance[start] = 0

    while pq:
        dist, node = heapq.heappop(pq)

        if dist > distance[node]:
            continue

        for neighbor in graph[node]:
            new_cost = dist + graph[node][neighbor]

            if new_cost < distance[neighbor]:
                distance[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor))

    return distance

print("Network Topology:", network)

print("\nStatic Routing Path A → D:")
print(static_route('A', 'D'))

print("\nRIP Routing Table from A:")
print(rip_routing(network, 'A'))

print("\nOSPF Shortest Paths from A:")
print(ospf_routing(network, 'A'))