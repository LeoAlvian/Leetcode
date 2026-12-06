"""
2492. Minimum Score of a Path Between Two Cities

Solved
Medium
Topics
premium lock icon
Companies
Hint

You are given a positive integer n representing n cities numbered from 1 to n. You are also given a 2D array roads where roads[i] = [ai, bi, distancei] indicates that there is a bidirectional road between cities ai and bi with a distance equal to distancei. The cities graph is not necessarily connected.

The score of a path between two cities is defined as the minimum distance of a road in this path.

Return the minimum possible score of a path between cities 1 and n.

Note:

A path is a sequence of roads between two cities.
It is allowed for a path to contain the same road multiple times, and you can visit cities 1 and n multiple times along the path.
The test cases are generated such that there is at least one path between 1 and n.
 

Example 1:

            [1]
        7/       \9
      [4] ---5--- [2]
                /6
            [3]
                
Input: n = 4, roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]
Output: 5
Explanation: The path from city 1 to 4 with the minimum score is: 1 -> 2 -> 4. The score of this path is min(9,5) = 5.
It can be shown that no other path has less score.



Example 2:

            [1]
        4/       \2
      [3]         [2]
         7\
            [4]

Input: n = 4, roads = [[1,2,2],[1,3,4],[3,4,7]]
Output: 2
Explanation: The path from city 1 to 4 with the minimum score is: 1 -> 2 -> 1 -> 3 -> 4. The score of this path is min(2,2,4,7) = 2.
 

Constraints:

2 <= n <= 105
1 <= roads.length <= 105
roads[i].length == 3
1 <= ai, bi <= n
ai != bi
1 <= distancei <= 104
There are no repeated edges.
There is at least one path between 1 and n.
"""



# Solving it Using DFS with time: O(v + e) and space: O(v + e)
from collections import defaultdict

def minScoreDFS(n, roads):
    adj = defaultdict(list) # map of node to (neighbor, distant)

    for src, dst, dist in roads:
        adj[src].append((dst, dist))
        adj[dst].append((src, dist))

    def dfs(node):
        nonlocal res
        if node in visit:
            return
        visit.add(node)
        for nei, dist in adj[node]:
            res = min(res, dist)
            dfs(nei)

    res = float('inf')
    visit = set()
    dfs(1)
    return res




# Solving it Using DFS with time: O(v + e) and space: O(v + e)
from collections import deque

def minScoreBFS(n, roads):
    adj = defaultdict(list)

    for src, dst, dist in roads:
        adj[src].append((dst, dist))
        adj[dst].append((src, dist)) 

    q = deque()
    q.append(1)
    visit = set()
    visit.add(1)
    res = float('inf')

    while q:
        node = q.popleft()
        for nei, dist in adj[node]:
            res = min(res, dist)
            if nei not in visit:
                visit.add(nei)
                q.append(nei)

    return res




# Sovling it using DSU or Union Find with slight adjustment because we not gonna utilize all the DSU function, with time: O((v + e) * α(v)) and space: O(v)

def minScoreDSU(n, roads):
    par = [ i for i in range(n + 1) ]
    # par1 = [0, 1, 2, 3, 4]
    #         [1]
    #     7/       \9
    #   [4] ---5--- [2]
    #             /6
    #         [3]
    # roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]

    def find(x):
        if x != par[x]:
            par[x] = find(par[x])
        return par[x]

    # par1 = [0, 1, 2, 3, 4]
    for src, dst, dist in roads:
        par[find(src)] = find(dst)
        # src = 1 dst = 2 par = [0, 2, 2, 3, 4]
        # src = 2 dst = 3 par = [0, 2, 3, 3, 4]
        # src = 2 dst = 4 par = [0, 2, 3, 4, 4]
        # src = 1 dst = 4 par = [0, 4, 4, 4, 4]

    # par2 = [0, 4, 4, 4, 4]

    res = float('inf')
    leader = find(1)
    # leader = 4
    # compare every node to the leader node and get the minimum distant
    for src, dst, dist in roads:
        if find(src) == leader:
            # res = inf dist = 9
            # res = 9 dist = 6
            # res = 6 dist = 5
            # res = 5 dist = 7
            res = min(res, dist)

    return res


    #         [1]
    #     7/       \9
    #   [4] ---5--- [2]
    #             /6
    #         [3]
                
n = 4
roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]
output = 5

res = minScoreDFS(n, roads)
res2 = minScoreBFS(n, roads)
res3 = minScoreDSU(n, roads)

print(res)
print(res2)
print(res3)
print(output)