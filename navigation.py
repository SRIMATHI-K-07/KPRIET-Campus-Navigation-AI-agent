from collections import deque

graph = {
    "main_gate": ["s_h_block", "library", "admin_block"],

    "admin_block": ["main_gate", "rk", "oat", "s_h_block"],

    "s_h_block": ["main_gate", "library", "rk", "admin_block"],

    "library": ["main_gate", "s_h_block", "hostel"],

    "hostel": ["library"],

    "rk": ["admin_block", "s_h_block", "oat", "cse_block", "eee_block"],

    "oat": ["admin_block", "rk", "cse_block", "eee_block"],

    "cse_block": ["rk", "oat", "eee_block"],

    "eee_block": ["cse_block", "rk", "oat"]
}


def find_path(start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbour in graph[node]:
                new_path = list(path)
                new_path.append(neighbour)
                queue.append(new_path)

    return None