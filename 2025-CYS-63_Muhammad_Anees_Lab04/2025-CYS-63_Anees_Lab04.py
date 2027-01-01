# CYS-241L Lab 04 - BFS and DFS Search Algorithms
# Student: Anees | Roll No: 2025-CYS-63
# Complete solution for In-Lab Tasks and both Home Tasks.

from collections import deque, defaultdict

# -------------------- IN-LAB TASK 2 --------------------
graph2 = {
    "1": ["2", "3", "4"],
    "2": ["5", "6"],
    "3": ["7"],
    "4": ["8", "9"],
    "5": [], "6": [], "7": [], "8": [], "9": []
}

def simple_bfs(graph, start):
    queue = [start]
    order = []
    while queue:
        node = queue.pop(0)
        order.append(node)
        queue = queue + graph[node]
    return order

def simple_dfs_last_child_first(graph, start):
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        order.append(node)
        stack = stack + graph[node]
    return order

def simple_dfs_left_to_right(graph, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for child in reversed(graph[node]):
            if child not in visited:
                stack.append(child)
    return order

print("IN-LAB TASK 2")
print("BFS:", simple_bfs(graph2, "1"))
print("DFS exactly like manual code (last child first):",
      simple_dfs_last_child_first(graph2, "1"))
print("DFS left to right:", simple_dfs_left_to_right(graph2, "1"))

# -------------------- HOME TASK 1: NETWORK BFS --------------------
network = {
    "N01": ["N02"],
    "N02": ["N01", "N03", "N04", "N30"],
    "N03": ["N02", "N04", "N05", "N06", "N07", "N12", "N13"],
    "N04": ["N02", "N03", "N08", "N09", "N10", "N11", "N14", "N15"],
    "N05": ["N03"], "N06": ["N03"], "N07": ["N03"],
    "N08": ["N04", "N09", "N18", "N23"],
    "N09": ["N04", "N08"],
    "N10": ["N04", "N11", "N17"],
    "N11": ["N04", "N10"],
    "N12": ["N03", "N16", "N17"],
    "N13": ["N03", "N18", "N19", "N20"],
    "N14": ["N04", "N21", "N22", "N23"],
    "N15": ["N04", "N24", "N25", "N26", "N27"],
    "N16": ["N12"], "N17": ["N10", "N12"],
    "N18": ["N08", "N13"], "N19": ["N13"], "N20": ["N13"],
    "N21": ["N14"], "N22": ["N14"], "N23": ["N08", "N14"],
    "N24": ["N15"], "N25": ["N15"], "N26": ["N15"],
    "N27": ["N15", "N28", "N29"],
    "N28": ["N27"], "N29": ["N27"], "N30": ["N02"]
}

device_names = {
    "N01": "Internet-Gateway", "N02": "Firewall-Main",
    "N03": "Core-Switch-1", "N04": "Core-Switch-2",
    "N05": "Web-Server", "N06": "Mail-Server", "N07": "DNS-Server",
    "N08": "Database-Server", "N09": "Auth-Server",
    "N10": "File-Server", "N11": "Backup-Server",
    "N12": "Switch-HR", "N13": "Switch-Finance",
    "N14": "Switch-Dev", "N15": "Switch-Lab",
    "N16": "HR-PC-1", "N17": "HR-PC-2",
    "N18": "Finance-PC-1", "N19": "Finance-PC-2",
    "N20": "Finance-Printer", "N21": "Dev-PC-1",
    "N22": "Dev-PC-2", "N23": "Build-Server",
    "N24": "Lab-PC-1", "N25": "Lab-PC-2", "N26": "Lab-PC-3",
    "N27": "WiFi-AP", "N28": "Guest-Laptop-1",
    "N29": "Guest-Laptop-2", "N30": "IDS-Sensor"
}

def bfs(graph, start, goal=None):
    visited = {start}
    queue = deque([start])
    parent = {start: None}
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        if node == goal:
            break
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                parent[neighbour] = node
                queue.append(neighbour)
    return order, parent

def dfs(graph, start, goal=None):
    visited = set()
    stack = [(start, None)]
    parent = {}
    order = []
    while stack:
        node, par = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        parent[node] = par
        order.append(node)
        if node == goal:
            break
        for neighbour in reversed(graph[node]):
            if neighbour not in visited:
                stack.append((neighbour, node))
    return order, parent

def build_path(parent, goal):
    if goal not in parent:
        return None
    result = []
    while goal is not None:
        result.append(goal)
        goal = parent[goal]
    return result[::-1]

def show_devices(ids):
    return " -> ".join(f"{x} ({device_names[x]})" for x in ids)

print("\nHOME TASK 1 - PART A")
infection_order, infection_parent = bfs(network, "N28")
print("Full BFS order:", infection_order)
infection_levels = defaultdict(list)
for device in infection_order:
    distance = 0
    current = device
    while infection_parent[current] is not None:
        distance += 1
        current = infection_parent[current]
    infection_levels[distance].append(device)
for hop in sorted(infection_levels):
    print(f"Hop {hop}: {infection_levels[hop]} | Count={len(infection_levels[hop])}")
for hours in (2, 3, 4):
    infected = [n for h in sorted(infection_levels) if h <= hours
                for n in infection_levels[h]]
    print(f"Infected within {hours} hours ({len(infected)}):", infected)

print("\nHOME TASK 1 - PART B")
bfs_order, bfs_parent = bfs(network, "N28")
bfs_n08 = build_path(bfs_parent, "N08")
bfs_n16 = build_path(bfs_parent, "N16")
dfs_order, dfs_parent = dfs(network, "N28", "N08")
dfs_n08 = build_path(dfs_parent, "N08")
print("BFS shortest path to N08:", show_devices(bfs_n08),
      "| Hops:", len(bfs_n08)-1)
print("BFS shortest path to N16:", show_devices(bfs_n16),
      "| Hops:", len(bfs_n16)-1)
print("DFS path to N08:", show_devices(dfs_n08),
      "| Hops:", len(dfs_n08)-1)

print("\nHOME TASK 1 - PART C")
gateway_order, gateway_parent = bfs(network, "N01")
gateway_dist = {}
for device in gateway_order:
    p = build_path(gateway_parent, device)
    gateway_dist[device] = len(p)-1
max_hops = max(gateway_dist.values())
print("Gateway BFS order:", gateway_order)
print("Farthest devices:", [n for n, d in gateway_dist.items() if d == max_hops],
      "| Hops:", max_hops)

def reachable_ignoring(graph, start, ignored):
    if start == ignored:
        return set()
    reduced = {n: [x for x in children if x != ignored]
               for n, children in graph.items() if n != ignored}
    order, _ = bfs(reduced, start)
    return set(order)

for ignored in ("N04", "N03", "N02"):
    reachable = reachable_ignoring(network, "N01", ignored)
    unreachable = sorted(set(network) - reachable - {ignored})
    print(f"Ignoring {ignored} ({device_names[ignored]}): unreachable =",
          [(n, device_names[n]) for n in unreachable])

print("Recommended isolation: N27 (WiFi-AP), because it is the only connection",
      "from infected N28 into the company network.")

# -------------------- HOME TASK 2: FILE SYSTEM DFS --------------------
file_system = {
    "/": ["home", "var", "etc", "tmp", "opt"],
    "home": ["alice", "bob", "sara", "shared"],
    "alice": ["resume.pdf", "notes.txt", "projects"],
    "projects": ["ai_lab4.py", "bfs_dfs.ipynb", "data"],
    "data": ["network.csv", "passwords_backup.txt", "scan_results.json"],
    "bob": ["report.docx", "downloads"],
    "downloads": ["setup.exe", "lecture_video.mp4", "invoice.pdf"],
    "sara": ["thesis_draft.docx", "keylogger_test.py"],
    "shared": ["timetable.xlsx", "policy.pdf", "lab_files"],
    "lab_files": ["lab01.py", "lab02.py", "lab03.py"],
    "var": ["www", "log"],
    "www": ["html", "uploads", "logs"],
    "html": ["index.html", "login.php", "style.css"],
    "uploads": ["photo1.jpg", "shell.php", "brochure.pdf"],
    "logs": ["access.log", "error.log"],
    "log": ["syslog", "auth.log"],
    "etc": ["passwd", "shadow", "hosts", "ssh", "cron.d"],
    "ssh": ["sshd_config", "authorized_keys"],
    "cron.d": ["backup_job", "cleanup_job"],
    "tmp": ["session_a1.tmp", ".hidden_miner"],
    "opt": ["tools"],
    "tools": ["scan.sh", "monitor.py"]
}

file_sizes = {
    "resume.pdf": 220, "notes.txt": 4, "ai_lab4.py": 6,
    "bfs_dfs.ipynb": 85, "network.csv": 340,
    "passwords_backup.txt": 12, "scan_results.json": 96,
    "report.docx": 150, "setup.exe": 5200,
    "lecture_video.mp4": 48000, "invoice.pdf": 90,
    "thesis_draft.docx": 1200, "keylogger_test.py": 14,
    "timetable.xlsx": 58, "policy.pdf": 310, "lab01.py": 3,
    "lab02.py": 4, "lab03.py": 5, "index.html": 12,
    "login.php": 8, "style.css": 15, "photo1.jpg": 820,
    "shell.php": 7, "brochure.pdf": 450, "access.log": 15000,
    "error.log": 800, "syslog": 2200, "auth.log": 640,
    "passwd": 3, "shadow": 2, "hosts": 1, "sshd_config": 4,
    "authorized_keys": 2, "backup_job": 1, "cleanup_job": 1,
    "session_a1.tmp": 1, ".hidden_miner": 3400,
    "scan.sh": 2, "monitor.py": 9
}

# Add each file as a leaf node.
file_graph = {name: list(children) for name, children in file_system.items()}
for children in file_system.values():
    for child in children:
        file_graph.setdefault(child, [])

def dfs_all(graph, start="/"):
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for child in reversed(graph[node]):
            if child not in visited:
                stack.append(child)
    return order

def bfs_all(graph, start="/"):
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        queue.extend(graph[node])
    return order

# Parent map lets us build absolute paths for files and folders.
parent_of = {}
for folder, children in file_system.items():
    for child in children:
        parent_of[child] = folder

def full_path(node):
    if node == "/":
        return "/"
    parts = []
    while node != "/":
        parts.append(node)
        node = parent_of[node]
    return "/" + "/".join(reversed(parts))

def suspicious_file(filename, parent_folder):
    return (
        filename.endswith(".exe")
        or (filename.endswith(".php") and parent_folder == "uploads")
        or ("password" in filename.lower())
        or ("keylogger" in filename.lower())
        or (filename.startswith(".") and file_sizes.get(filename, 0) > 1000)
    )

def find_suspicious_dfs(graph):
    found = []
    for node in dfs_all(graph):
        if node in file_sizes and suspicious_file(node, parent_of[node]):
            found.append((full_path(node), file_sizes[node]))
    return found

def folder_total_size(node):
    if node in file_sizes:
        return file_sizes[node]
    return sum(folder_total_size(child) for child in file_system[node])

print("\nHOME TASK 2 - PART A")
dfs_order = dfs_all(file_graph)
print("DFS visits", len(dfs_order), "items:")
print(dfs_order)

def print_tree(node="/", depth=0):
    print("    " * depth + ("/" if node == "/" else node))
    for child in file_graph[node]:
        print_tree(child, depth + 1)

print("Indented tree:")
print_tree("/")

print("\nHOME TASK 2 - PART B")
suspicious_dfs = find_suspicious_dfs(file_graph)
print("Suspicious files in DFS order:")
for path_name, size in suspicious_dfs:
    print(path_name, "-", size, "KB")
largest_file = max(file_sizes, key=file_sizes.get)
print("Largest file:", full_path(largest_file), "-", file_sizes[largest_file], "KB")
for folder in ("/", "home", "alice", "var", "www", "etc", "tmp", "opt"):
    print("Folder total:", full_path(folder), folder_total_size(folder), "KB")

# Identify folders that contain suspicious files anywhere below them.
folders_with_suspicious = set()
for suspicious_path, _ in suspicious_dfs:
    node = suspicious_path.strip("/").split("/")[-1]
    parent = parent_of[node]
    while parent:
        folders_with_suspicious.add(parent)
        parent = parent_of.get(parent)

all_folders = list(file_system)
print("Folders containing suspicious files:",
      [full_path(x) for x in all_folders if x in folders_with_suspicious])
print("Folders with no suspicious files:",
      [full_path(x) for x in all_folders if x not in folders_with_suspicious])

print("\nHOME TASK 2 - PART C")
bfs_order = bfs_all(file_graph)
suspicious_bfs = [
    (full_path(node), file_sizes[node])
    for node in bfs_order
    if node in file_sizes and suspicious_file(node, parent_of[node])
]
print("BFS suspicious-file order:")
for item in suspicious_bfs:
    print(item)
depth_count = defaultdict(int)
queue = deque([("/", 0)])
while queue:
    node, depth = queue.popleft()
    depth_count[depth] += 1
    for child in file_graph[node]:
        queue.append((child, depth + 1))
print("Items at each depth:", dict(sorted(depth_count.items())))

print("\nHOME TASK 2 - PART D")
# Symbolic links are directed extra edges, added after the real children.
linked_graph = {name: list(children) for name, children in file_graph.items()}
linked_graph["alice"].append("shared")  # /home/alice -> /home/shared
linked_graph["shared"].append("www")    # /home/shared -> /var/www
linked_graph["tmp"].append("home")      # /tmp -> /home

def dfs_without_visited(graph, start="/"):
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        order.append(node)
        for child in reversed(graph[node]):
            stack.append(child)
    return order

no_visited_order = dfs_without_visited(linked_graph)
print("DFS without visited set:", len(no_visited_order),
      "visits (repeated subtrees are scanned again).")
linked_order = dfs_all(linked_graph)
print("DFS with visited set:", len(linked_order), "unique items.")
linked_dfs_order, linked_dfs_parent = dfs(linked_graph, "/")
linked_bfs_order, linked_bfs_parent = bfs(linked_graph, "/")
print("DFS path to shell.php:", " -> ".join(build_path(linked_dfs_parent, "shell.php")))
print("BFS path to shell.php:", " -> ".join(build_path(linked_bfs_parent, "shell.php")))
print("Note: With the link directions exactly as listed in the manual, the graph has",
      "repeated routes but no directed cycle. Thus DFS without visited terminates here,",
      "but revisits many items. A visited set prevents duplicate processing.")
