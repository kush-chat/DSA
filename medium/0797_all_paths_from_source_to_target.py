"""797. All Paths From Source to Target — Medium.
https://leetcode.com/problems/all-paths-from-source-to-target/
Constraints: 2..15 vertices; directed acyclic graph; no self/parallel edges.
Labels need not be in topological order. Both methods preserve the graph.
"""
from collections import deque
from itertools import combinations


def straightforward(graph):
    """Queue copied partial paths: O(n*2**n) worst-case time/space."""
    target = len(graph) - 1
    queue = deque([[0]])
    result = []
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == target:
            result.append(path)
            continue
        for neighbor in graph[node]:
            extended = path[:]
            extended.append(neighbor)
            queue.append(extended)
    return result


class Solution:
    def allPathsSourceTarget(self, graph):
        """Pruned backtracking: O(V+E+L) time, O(V+E) extra space.

        L is total returned path length (worst case O(n*2**n)). Output
        storage is O(L). Reachability pruning avoids exponential dead ends.
        """
        target = len(graph) - 1
        reverse = [[] for _ in graph]
        for node, neighbors in enumerate(graph):
            for neighbor in neighbors:
                reverse[neighbor].append(node)
        useful = {target}
        pending = [target]
        while pending:
            for parent in reverse[pending.pop()]:
                if parent not in useful:
                    useful.add(parent)
                    pending.append(parent)
        live = [[v for v in row if v in useful] for row in graph]
        result, path = [], [0]

        def visit(node):
            if node == target:
                result.append(path[:])
                return
            for neighbor in live[node]:
                path.append(neighbor)
                visit(neighbor)
                path.pop()  # Restore the shared path for the next branch.

        if 0 in useful:
            visit(0)
        return result


def main():
    def check(graph, expected):
        before = [row[:] for row in graph]
        for result in (straightforward(graph), Solution().allPathsSourceTarget(graph)):
            assert sorted(result) == sorted(expected)
        assert graph == before

    check([[1,2],[3],[3],[]], [[0,1,3],[0,2,3]])
    check([[4,3,1],[3,2,4],[3],[4],[]],
          [[0,4],[0,3,4],[0,1,3,4],[0,1,2,3,4],[0,1,4]])
    check([[],[]], [])
    check([[2],[3],[1],[]], [[0,2,1,3]])
    for n in range(2, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            graph = [[] for _ in range(n)]
            for i,(u,v) in enumerate(edges):
                if mask >> i & 1:
                    graph[u].append(v)
            # Each subset of intermediate vertices defines one possible path
            # in these increasing-label DAGs; verify every required edge.
            expected = []
            for subset in range(1 << (n-2)):
                path = [0] + [v for v in range(1,n-1) if subset >> (v-1) & 1] + [n-1]
                if all(v in graph[u] for u,v in zip(path,path[1:])):
                    expected.append(path)
            check(graph, expected)
    graph = [list(range(u+1,15)) for u in range(15)]
    expected = [[0] + [v for v in range(1,14) if mask >> (v-1) & 1] + [14]
                for mask in range(1 << 13)]
    check(graph, expected)
    print('797: examples, exhaustive DAGs through five vertices, and 8192-path boundary passed')


if __name__ == '__main__':
    main()
