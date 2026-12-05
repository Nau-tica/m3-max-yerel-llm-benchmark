import heapq
def shortest_path(graph, start, goal):
    dist = {start: 0}; prev = {}; h = [(0, start)]
    while h:
        d, v = heapq.heappop(h)
        if d > dist.get(v, float('inf')):
            continue
        if v == goal:
            path = [v]
            while path[-1] != start:
                path.append(prev[path[-1]])
            return d, path[::-1]
        for w, c in graph.get(v, []):
            if d + c < dist.get(w, float('inf')):
                dist[w] = d + c; prev[w] = v; heapq.heappush(h, (d + c, w))
    return -1, []
