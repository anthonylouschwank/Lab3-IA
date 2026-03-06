# a. Estructura de Nodo

class Node:
    """Nodo del arbol de busqueda"""
    def __init__(self, state, parent=None, action=None, path_cost=0):
        self.state     = state
        self.parent    = parent
        self.action    = action
        self.path_cost = path_cost
        self.depth     = 0 if parent is None else parent.depth + 1

    def __lt__(self, other):
        return self.path_cost < other.path_cost

    def solution(self):
        path = []
        node = self
        while node is not None:
            path.append(node.state)
            node = node.parent
        return list(reversed(path))

    def solution_cost(self):
        return self.path_cost

    def __repr__(self):
        return f"Node({self.state}, cost={self.path_cost}, depth={self.depth})"

# b. Estructuras de cola

class FIFOQueue:
    """Cola FIFO (First In, First Out) — usada en BFS"""
    def __init__(self):
        self._data = []

    def EMPTY(self):
        return len(self._data) == 0

    def TOP(self):
        return self._data[0]

    def POP(self):
        return self._data.pop(0)

    def ADD(self, element):
        self._data.append(element)
        return self._data

    def __len__(self):
        return len(self._data)


class LIFOQueue:
    """Cola LIFO (Last In, First Out) — usada en DFS"""
    def __init__(self):
        self._data = []

    def EMPTY(self):
        return len(self._data) == 0

    def TOP(self):
        return self._data[-1]

    def POP(self):
        return self._data.pop()

    def ADD(self, element):
        self._data.append(element)
        return self._data

    def __len__(self):
        return len(self._data)


class PriorityQueue:
    """Cola de PRIORIDAD — usada en UCS y A*"""
    def __init__(self):
        import heapq
        self._data = []
        self._heapq = heapq
        self._counter = 0 

    def EMPTY(self):
        return len(self._data) == 0

    def TOP(self):
        return self._data[0][2]
    def POP(self):
        _, _, element = self._heapq.heappop(self._data)
        return element

    def ADD(self, element, priority):
        self._heapq.heappush(self._data, (priority, self._counter, element))
        self._counter += 1
        return self._data

    def __len__(self):
        return len(self._data)

# Definicion del problema (grafo de gimnasio)
# Funcion de costo: aristas del grafo (de funcion_de_costo.xlsx)
EDGES = [
    ('Warm-up activities', 'Skipping Rope',      10),
    ('Warm-up activities', 'Exercise bike',       10),
    ('Warm-up activities', 'Tread Mill',          10),
    ('Warm-up activities', 'Step Mill',           10),
    ('Skipping Rope',      'Dumbbell',            15),
    ('Skipping Rope',      'Barbell',             15),
    ('Exercise bike',      'Cable-Crossover',     25),
    ('Tread Mill',         'Pulling Bars',        20),
    ('Tread Mill',         'Incline Bench',       20),
    ('Step Mill',          'Incline Bench',       16),
    ('Dumbbell',           'Leg Press Machine',   12),
    ('Barbell',            'Leg Press Machine',   10),
    ('Cable-Crossover',    'Climbing Rope',       10),
    ('Pulling Bars',       'Climbing Rope',        6),
    ('Incline Bench',      'Hammer Strength',     20),
    ('Leg Press Machine',  'Stretching',          11),
    ('Climbing Rope',      'Stretching',          10),
    ('Hammer Strength',    'Stretching',           8),
]
# Heuristica: tiempo de recuperacion tras quemar 300 cal (de heuristica.xlsx)
HEURISTIC = {
    'Warm-up activities': 5,
    'Skipping Rope':      16,
    'Exercise bike':      10,
    'Tread Mill':         12,
    'Step Mill':          14,
    'Dumbbell':           9,
    'Barbell':            10,
    'Cable-Crossover':    8,
    'Pulling Bars':       10,
    'Incline Bench':      8,
    'Leg Press Machine':  8,
    'Climbing Rope':      5,
    'Hammer Strength':    4,
    'Stretching':         0,   # objetivo
}

def build_graph(edges):
    """Construye lista de adyacencia dirigida a partir de las aristas."""
    graph = {}
    for origin, dest, cost in edges:
        if origin not in graph:
            graph[origin] = []
        graph[origin].append((dest, cost))
    return graph

GRAPH = build_graph(EDGES)
START = 'Warm-up activities'
GOAL  = 'Stretching'

def successors(state):
    """Retorna lista de (siguiente_estado, costo_accion)."""
    return GRAPH.get(state, [])

def is_goal(state):
    return state == GOAL

def h(state):
    """Funcion heuristica h(n) = tiempo de recuperacion."""
    return HEURISTIC.get(state, 0)

# c. Los 5 algoritmos de busqueda

def breadth_first_search(start, goal_test, successors_fn):
    """BFS — Breadth First Search"""
    frontier = FIFOQueue()
    frontier.ADD(Node(start))
    explored = set()

    while not frontier.EMPTY():
        node = frontier.POP()

        if goal_test(node.state):
            return node

        explored.add(node.state)

        for next_state, cost in successors_fn(node.state):
            if next_state not in explored:
                child = Node(next_state, parent=node, action=next_state,
                             path_cost=node.path_cost + cost)
                frontier.ADD(child)

    return None  # failure


def uniform_cost_search(start, goal_test, successors_fn):
    """UCS — Uniform Cost Search"""
    frontier = PriorityQueue()
    frontier.ADD(Node(start), priority=0)
    explored = set()

    while not frontier.EMPTY():
        node = frontier.POP()

        if goal_test(node.state):
            return node

        explored.add(node.state)

        for next_state, cost in successors_fn(node.state):
            if next_state not in explored:
                child = Node(next_state, parent=node, action=next_state,
                             path_cost=node.path_cost + cost)
                frontier.ADD(child, priority=child.path_cost)

    return None


def depth_first_search(start, goal_test, successors_fn):
    """DFS — Depth First Search"""
    frontier = LIFOQueue()
    frontier.ADD(Node(start))
    explored = set()

    while not frontier.EMPTY():
        node = frontier.POP()

        if goal_test(node.state):
            return node

        if node.state in explored:
            continue
        explored.add(node.state)

        for next_state, cost in successors_fn(node.state):
            if next_state not in explored:
                child = Node(next_state, parent=node, action=next_state,
                             path_cost=node.path_cost + cost)
                frontier.ADD(child)

    return None


def depth_limited_search(start, goal_test, successors_fn, limit):
    """DLS — Depth-Limited Search"""
    frontier = LIFOQueue()
    frontier.ADD(Node(start))

    while not frontier.EMPTY():
        node = frontier.POP()

        if goal_test(node.state):
            return node

        if node.depth < limit:
            for next_state, cost in successors_fn(node.state):
                child = Node(next_state, parent=node, action=next_state,
                             path_cost=node.path_cost + cost)
                frontier.ADD(child)

    return None


def iterative_deepening_search(start, goal_test, successors_fn, max_depth=50):
    """IDS — Iterative Deepening Search"""
    for depth in range(max_depth + 1):
        result = depth_limited_search(start, goal_test, successors_fn, limit=depth)
        if result is not None:
            return result
    return None


def a_star_search(start, goal_test, successors_fn, heuristic):
    """A* Search (busqueda informada, bonus)"""
    frontier = PriorityQueue()
    start_node = Node(start)
    frontier.ADD(start_node, priority=heuristic(start))
    explored = set()

    while not frontier.EMPTY():
        node = frontier.POP()

        if goal_test(node.state):
            return node

        explored.add(node.state)

        for next_state, cost in successors_fn(node.state):
            if next_state not in explored:
                child = Node(next_state, parent=node, action=next_state,
                             path_cost=node.path_cost + cost)
                f = child.path_cost + heuristic(next_state)
                frontier.ADD(child, priority=f)

    return None

# Ejecucion y resultados

def print_result(name, node):
    if node is None:
        print(f"[{name}] No se encontro solucion.")
    else:
        path = node.solution()
        print(f"\n{'='*60}")
        print(f"  Algoritmo : {name}")
        print(f"  Costo total: {node.solution_cost()}")
        print(f"  Profundidad: {node.depth}")
        print(f"  Camino ({len(path)} pasos):")
        for i, state in enumerate(path):
            arrow = "  → " if i > 0 else "  ★ "
            print(f"    {arrow}{state}")
        print(f"{'='*60}")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("  CC3085 — Busqueda en grafos: Rutina de Gimnasio")
    print(f"  Inicio: {START}  →  Objetivo: {GOAL}")
    print("="*60)

    bfs_result  = breadth_first_search(START, is_goal, successors)
    ucs_result  = uniform_cost_search(START, is_goal, successors)
    dfs_result  = depth_first_search(START, is_goal, successors)
    ids_result  = iterative_deepening_search(START, is_goal, successors)
    astar_result = a_star_search(START, is_goal, successors, h)

    print_result("BFS  — Breadth First Search",      bfs_result)
    print_result("UCS  — Uniform Cost Search",        ucs_result)
    print_result("DFS  — Depth First Search",         dfs_result)
    print_result("IDS  — Iterative Deepening Search", ids_result)
    print_result("A*   — A* Search (informada)",      astar_result)

    print("\n" + "="*60)
    print("  Comparativa de costos:")
    print("="*60)
    for name, node in [("BFS", bfs_result), ("UCS", ucs_result),
                       ("DFS", dfs_result), ("IDS", ids_result),
                       ("A* ", astar_result)]:
        cost = node.solution_cost() if node else "N/A"
        path = " → ".join(node.solution()) if node else "N/A"
        print(f"  {name}: costo={cost:>4}  |  {path}")
    print("="*60)