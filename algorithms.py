import heapq
from collections import deque


class PathfindingAlgorithms:

    @staticmethod
    def heuristic(a, b):
        """Manhattan Distance"""
        return abs(a[0] - b[0]) + abs(a[1] - b[1])


    @staticmethod
    def get_neighbors(position, maze):

        rows = len(maze)
        cols = len(maze[0])

        x, y = position

        neighbors = []

        directions = [
            (0, 1),
            (1, 0),
            (0, -1),
            (-1, 0)
        ]

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if (
                0 <= nx < rows
                and 0 <= ny < cols
                and maze[nx][ny] != 1
            ):
                neighbors.append((nx, ny))

        return neighbors


    # ================= A* Algorithm =================

    @staticmethod
    def astar(maze, start, goal):

        open_list = []

        heapq.heappush(
            open_list,
            (0, start)
        )

        came_from = {}
        g_score = {start: 0}

        visited = []

        while open_list:

            current = heapq.heappop(open_list)[1]

            if current not in visited:
                visited.append(current)


            if current == goal:

                path = []

                while current in came_from:
                    path.append(current)
                    current = came_from[current]

                path.append(start)
                path.reverse()

                return path, visited


            for neighbor in PathfindingAlgorithms.get_neighbors(
                current,
                maze
            ):

                tentative_g = g_score[current] + 1


                if (
                    neighbor not in g_score
                    or tentative_g < g_score[neighbor]
                ):

                    came_from[neighbor] = current

                    g_score[neighbor] = tentative_g


                    priority = (
                        tentative_g
                        + PathfindingAlgorithms.heuristic(
                            neighbor,
                            goal
                        )
                    )


                    heapq.heappush(
                        open_list,
                        (priority, neighbor)
                    )


        return [], visited



    # ================= BFS Algorithm =================

    @staticmethod
    def bfs(maze, start, goal):

        queue = deque([start])

        came_from = {
            start: None
        }

        visited = []


        while queue:

            current = queue.popleft()

            visited.append(current)


            if current == goal:

                path = []

                while current:

                    path.append(current)

                    current = came_from[current]


                path.reverse()

                return path, visited



            for neighbor in PathfindingAlgorithms.get_neighbors(
                current,
                maze
            ):

                if neighbor not in came_from:

                    came_from[neighbor] = current

                    queue.append(neighbor)



        return [], visited



    # ================= DFS Algorithm =================

    @staticmethod
    def dfs(maze, start, goal):

        stack = [start]

        came_from = {
            start: None
        }

        visited = []


        while stack:

            current = stack.pop()

            visited.append(current)


            if current == goal:

                path = []

                while current:

                    path.append(current)

                    current = came_from[current]


                path.reverse()

                return path, visited



            for neighbor in PathfindingAlgorithms.get_neighbors(
                current,
                maze
            ):

                if neighbor not in came_from:

                    came_from[neighbor] = current

                    stack.append(neighbor)



        return [], visited
    
        # ================= Dijkstra Algorithm =================

    @staticmethod
    def dijkstra(maze, start, goal):

        priority_queue = []

        heapq.heappush(
            priority_queue,
            (0, start)
        )

        came_from = {
            start: None
        }

        distance = {
            start: 0
        }

        visited = []


        while priority_queue:

            current_distance, current = heapq.heappop(priority_queue)

            if current in visited:
                continue

            visited.append(current)


            if current == goal:

                path = []

                while current:

                    path.append(current)

                    current = came_from[current]


                path.reverse()

                return path, visited



            for neighbor in PathfindingAlgorithms.get_neighbors(
                current,
                maze
            ):

                new_distance = current_distance + 1


                if (
                    neighbor not in distance
                    or new_distance < distance[neighbor]
                ):

                    distance[neighbor] = new_distance

                    came_from[neighbor] = current


                    heapq.heappush(
                        priority_queue,
                        (
                            new_distance,
                            neighbor
                        )
                    )


        return [], visited