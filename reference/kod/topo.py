import heapq
def topo_sort(n, edges):
    adj = [[] for _ in range(n)]; deg = [0] * n
    for a, b in edges:
        adj[a].append(b); deg[b] += 1
    h = [v for v in range(n) if deg[v] == 0]; heapq.heapify(h); out = []
    while h:
        v = heapq.heappop(h); out.append(v)
        for w in adj[v]:
            deg[w] -= 1
            if deg[w] == 0:
                heapq.heappush(h, w)
    if len(out) != n:
        raise ValueError('döngü')
    return out
