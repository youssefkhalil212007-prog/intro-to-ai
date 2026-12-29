from collections import deque

tree = {"A": ["B", "C", "D"], "B": ["E", "F"], "C": [], "D": ["G"],
        "E": [], "F": ["H"], "G": [], "H": []}

graph = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "F"],
         "D": ["B", "G"], "E": ["B", "F"], "F": ["C", "E"], "G": ["D"]}

def bfs_tree(tree, root, goal):
    queue = deque([[root]])
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        for child in tree[node]:
            queue.append(path + [child])
    return None

def bfs_graph(graph, start, goal):
    queue = [[start]]
    visited = []
    while queue:
        path = queue.pop(0)
        node = path[-1]
        if node in visited:
            continue
        visited.append(node)
        if node == goal:
            return path
        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(path + [neighbor])
    return None

print("Tree:", bfs_tree(tree, "A", "H"))
print("Graph:", bfs_graph(graph, "A", "F"))
