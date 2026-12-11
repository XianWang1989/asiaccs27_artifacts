import heapq
from math import sqrt

class Node:
    def __init__(self, value, pos, g=0, h=0):
        self.value = value
        self.pos = pos
        self.g = g  # Cost from start to current node
        self.h = h  # Heuristic cost to end
        self.parent = None

    def __lt__(self, other):
        return (self.g + self.h) < (other.g + other.h)

    def __eq__(self, other):
        return self.pos == other.pos

    def __hash__(self):
        return hash(self.pos)

class Pathfinder:
    def aStar(self, start, end):
        open_heap = []
        start_node = Node(None, start, g=0, h=self.manHatDist(start, end))
        heapq.heappush(open_heap, start_node)

        open_set = {start_node.pos: start_node}
        closed_set = {}

        while open_heap:
            current_node = heapq.heappop(open_heap)

            if current_node.pos == end:
                return self.getDirections(current_node)

            del open_set[current_node.pos]
            closed_set[current_node.pos] = current_node

            for neighbor in self.getAdjacentNodes(current_node.pos):
                if neighbor.pos in closed_set:
                    continue

                tentative_g = current_node.g + 1  # assuming each move has cost 1

                if (neighbor.pos not in open_set) or (tentative_g < open_set[neighbor.pos].g):
                    neighbor.g = tentative_g
                    neighbor.h = self.manHatDist(neighbor.pos, end)
                    neighbor.parent = current_node

                    heapq.heappush(open_heap, neighbor)
                    open_set[neighbor.pos] = neighbor

        return []

    def getDirections(self, endNode):
        moves = []
        while endNode.parent:
            moves.append(endNode.value)
            endNode = endNode.parent
        moves.reverse()
        return moves

    def manHatDist(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def getAdjacentNodes(self, curPos):
        directions = ['North', 'South', 'East', 'West']
        posMoves = []
        for direction in directions:
            if self.canMove(direction, curPos):
                new_pos = self.getLocIfMove(curPos, direction)
                posMoves.append(Node(direction, new_pos))
        return posMoves

    # Stub methods (to be implemented)
    def canMove(self, direction, pos):
        pass

    def getLocIfMove(self, pos, direction):
        pass
