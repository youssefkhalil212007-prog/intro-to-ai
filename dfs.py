from queue import LifoQueue

tree = {"A": ["B", "C", "D"], "B": ["E", "F"], "C": [], "D": ["G"],
        "E": [], "F": ["H"], "G": [], "H": []}

graph = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "F"],
         "D": ["B", "G"], "E": ["B", "F"], "F": ["C", "E"], "G": ["D"]}

def dfs_tree(tree, root, goal):
    stack = LifoQueue()
    stack.put([root])
    while not stack.empty():
        path = stack.get()
        node = path[-1]
        if node == goal:
            return path
        for child in reversed(tree[node]):
            stack.put(path + [child])
    return None

def dfs_graph(graph, start, goal):
    stack = [[start]]
    visited = []
    while stack:
        path = stack.pop()
        node = path[-1]
        if node in visited:
            continue
        visited.append(node)
        if node == goal:
            return path
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                stack.append(path + [neighbor])
    return None

print("Tree:", dfs_tree(tree, "A", "G"))
print("Graph:", dfs_graph(graph, "A", "C"))
