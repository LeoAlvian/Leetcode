"""
323. Number of Connected Components In An Undirected Graph - Explanation
Problem Link

Description
You have an undirected graph of n nodes labeled from 0 to n - 1. You are given an integer n and an array edges where edges[i] = [aᵢ, bᵢ] indicates that there is an edge between aᵢ and bᵢ in the graph.

Return the number of connected components in the graph.


Example 1:

    [0]----[1]    [3]
            |      |
            |      |
           [2]    [4]

Input:
n = 5, edges = [[0,1],[1,2],[3,4]]

Output: 2

Example 2:

    [0]----[1]    [3]
            |    / |
            |  /   |
           [2]    [4]

Input:
n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]

Output: 1

Constraints:

1 <= n <= 2000
1 <= edges.length <= 5000
edges[i].length == 2
0 <= aᵢ < n
0 <= bᵢ < n
aᵢ != bᵢ
There are no repeated edges.
"""


# Using Disjoint Set Union with Rank and path compression to optimize the algorithm

def countComponents(n, edges):
    par = [i for i in range(n)]
    rank = [1] * n

    def find(n1):
        res = n1

        while res != par[res]:
            par[res] = par[par[res]] # Path Compression
            res = par[res]

        return res

    def union(n1, n2):
        p1, p2 = find(n1), find(n2)
        if p1 == p2:
            return 0

        if rank[p2] > rank[p1]:
            p1, p2 = p2, p1
        par[p2] = p1
        rank[p1] += rank[p2]
        return 1

    res = n
    for n1, n2 in edges:
        res -= union(n1, n2)

    return res





    # [0]----[1]    [3]
    #         |      |
    #         |      |
    #        [2]    [4]


n = 5
edges = [[0,1],[1,2],[3,4]]
output = 2

res = countComponents(n, edges)

print(res)
print(output)