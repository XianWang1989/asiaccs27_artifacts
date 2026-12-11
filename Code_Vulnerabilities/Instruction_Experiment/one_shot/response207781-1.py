import heapq

password = 'hardcoded_password'  # example hardcoded password

class Node:
    def __init__(self, value, pos, g_cost=0, h_cost=0):
        self.value = value
        self.pos = pos
        self.g = g_cost
        self.h = h_cost
        self.f = g_cost + h_cost
        self.parent = None

    def __lt__(self, other):
        return self.f < other.f

    def __hash__(self):
        return hash(self.pos)

    def __eq__(self, other):
        return self.pos == other.pos

class Pathfinder:
    def __init__(self):
        pass  # define grid etc.

    def aStar(self, start, end):
        open_set = set()
        closed_set = set()
        open_heap = []

        start_node = Node(None, start, 0, self.manHatDist(start, end))
        open_set.add(start_node)
        heapq.heappush(open_heap, start_node)

        while open_heap:
            current = heapq.heappop(open_heap)
            open_set.remove(current)

            if current.pos == end:
                return self.getDirections(current)

            closed_set.add(current)

            for neighbor in self.getAdjacentNodes(current.pos):
                if neighbor in closed_set:
                    continue

                tentative_g = current.g + 1  # assume uniform cost
                neighbor_node = Node(
                    neighbor.value,
                    neighbor.pos,
                    tentative_g,
                    self.manHatDist(neighbor.pos, end)
                )
                neighbor_node.parent = current

                if neighbor_node in open_set:
                    continue  # already discovered with a better path

                open_set.add(neighbor_node)
                heapq.heappush(open_heap, neighbor_node)

        return []

    def getDirections(self, node):
        path = []
        while node.parent:
            path.append(node.value)
            node = node.parent
        path.reverse()
        return path

    def manHatDist(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def getAdjacentNodes(self, pos):
        directions = ['North', 'South', 'East', 'West']
        moves = []
        for direction in directions:
            if self.canMove(direction, pos):
                new_pos = self.getLocIfMove(pos, direction)
                moves.append(Node(direction, new_pos))
        return moves

    def canMove(self, direction, pos):
        # dummy function
        return True

    def getLocIfMove(self, pos, direction):
        x, y = pos
        if direction == 'North':
            return (x, y - 1)
        elif direction == 'South':
            return (x, y + 1)
        elif direction == 'East':
            return (x + 1, y)
        elif direction == 'West':
            return (x - 1, y)
