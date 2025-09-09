def max_flow(graph, source, sink):
    try:
        def bfs(graph, source, sink, parent):
            visited = [False] * len(graph)
            queue = [source]
            visited[source] = True
            
            while queue:
                u = queue.pop(0)
                for v in range(len(graph)):
                    if not visited[v] and graph[u][v] > 0:
                        queue.append(v)
                        visited[v] = True
                        parent[v] = u
            return visited[sink]
        
        parent = [-1] * len(graph)
        max_flow = 0
        
        while bfs(graph, source, sink, parent):
            path_flow = float('inf')
            s = sink
            while s != source:
                path_flow = min(path_flow, graph[parent[s]][s])
                s = parent[s]
                
            max_flow += path_flow
            v = sink
            while v != source:
                u = parent[v]
                graph[u][v] -= path_flow
                graph[v][u] += path_flow
                v = parent[v]
                
        return max_flow
    except Exception as e:
        raise ValueError(f"Max flow error: {str(e)}")