"""
2477. Minimum Fuel Cost to Report to the Capital

Solved
Medium
Topics
premium lock icon
Companies
Hint

There is a tree (i.e., a connected, undirected graph with no cycles) structure country network consisting of n cities numbered from 0 to n - 1 and exactly n - 1 roads. The capital city is city 0. You are given a 2D integer array roads where roads[i] = [ai, bi] denotes that there exists a bidirectional road connecting cities ai and bi.

There is a meeting for the representatives of each city. The meeting is in the capital city.

There is a car in each city. You are given an integer seats that indicates the number of seats in each car.

A representative can use the car in their city to travel or change the car and ride with another representative. The cost of traveling between two cities is one liter of fuel.

Return the minimum number of liters of fuel to reach the capital city.

 

Example 1:

        [2]
         |
        [0]
       /   \
     [1]   [3]


Input: roads = [[0,1],[0,2],[0,3]], seats = 5
Output: 3
Explanation: 
- Representative1 goes directly to the capital with 1 liter of fuel.
- Representative2 goes directly to the capital with 1 liter of fuel.
- Representative3 goes directly to the capital with 1 liter of fuel.
It costs 3 liters of fuel at minimum. 
It can be proven that 3 is the minimum number of liters of fuel needed.




Example 2:

                [3]
               /   \
             [1]   [2]
                \
                [0]
               /   \
            [4]     [5]
           /
         [6]

Input: roads = [[3,1],[3,2],[1,0],[0,4],[0,5],[4,6]], seats = 2
Output: 7
Explanation: 
- Representative2 goes directly to city 3 with 1 liter of fuel.
- Representative2 and representative3 go together to city 1 with 1 liter of fuel.
- Representative2 and representative3 go together to the capital with 1 liter of fuel.
- Representative1 goes directly to the capital with 1 liter of fuel.
- Representative5 goes directly to the capital with 1 liter of fuel.
- Representative6 goes directly to city 4 with 1 liter of fuel.
- Representative4 and representative6 go together to the capital with 1 liter of fuel.
It costs 7 liters of fuel at minimum. 
It can be proven that 7 is the minimum number of liters of fuel needed.




Example 3:


Input: roads = [], seats = 1
Output: 0
Explanation: No representatives need to travel to the capital city.
 

Constraints:

1 <= n <= 105
roads.length == n - 1
roads[i].length == 2
0 <= ai, bi < n
ai != bi
roads represents a valid tree.
1 <= seats <= 105
"""




# Solving it using DFS with time: O(n) and space: O(n)
from collections import defaultdict
from math import ceil

def minimumFuelCost(roads, seats):
    adj = defaultdict(list)

    for src, dst in roads:
        adj[src].append(dst)
        adj[dst].append(src)

    #         [3]
    #        /   \
    #      [1]   [2]
    #         \
    #         [0]
    #        /   \
    #     [4]     [5]
    #    /
    #  [6]
    # defaultdict(<class 'list'>, 
    # {
    # 3: [1, 2], 
    # 1: [3, 0], 
    # 2: [3], 
    # 0: [1, 4, 5], 
    # 4: [0, 6], 
    # 5: [0], 
    # 6: [4]
    # })

    def dfs(node, parent):
        nonlocal res
        passanger = 0

        for child in adj[node]:
            if child != parent:
                # parent | node | child | passanger
                #   -1       0      1         0
                #    0       1      3         0
                #    1       3      2         0
                #   -1       0      4         3
                #    0       4      6         0
                #   -1       0      5         5
                p = dfs(child, node)
                # parent | node | child | passanger
                #   1        3      2         0
                #   0        1      3         0
                #  -1        0      1         0
                #   0        4      6         0
                #  -1        0      4         3
                #  -1        0      5         5
                passanger += p
                res += int(ceil(p / seats))
        return passanger + 1

    res = 0
    dfs(0, -1) # node, parent
    return res


# Using array manipulation and array marking with time: O(n) and space: O(n) but faster on leetcode 

def minimumFuelCostII(roads, seats):
    n = len(roads) + 1
    graph = [ [] for _ in range(n) ]

    for src, dst in roads:
        graph[src].append(dst)
        graph[dst].append(src)

    #         [3]
    #        /   \
    #      [1]   [2]
    #         \
    #         [0]
    #        /   \
    #     [4]     [5]
    #    /
    #  [6]
    # graph = [[1, 4, 5], [3, 0], [3], [1, 2], [0, 6], [0], [4]]
    
    parent = [-1] * n
    # parent = [-1, -1, -1, -1, -1, -1, -1]
    parent[0] = 0
    # parent = [0, -1, -1, -1, -1, -1, -1]
    order = [0]
    for city in order:
        for nei in graph[city]:
            if nei != parent[city]:
                parent[nei] = city
                order.append(nei)
                # nei = 1 city = 0   parent[nei] = city     order.append(nei)
                # parent = [0, 0, -1, -1, -1, -1, -1]       order = [0, 1]
                # nei = 4 city = 0
                # parent = [0, 0, -1, -1, 0, -1, -1]        order = [0, 1, 4]
                # nei = 5 city = 0
                # parent = [0, 0, -1, -1, 0, 0, -1]         order = [0, 1, 4, 5]
                # nei = 3 city = 1
                # parent = [0, 0, -1, 1, 0, 0, -1]          order = [0, 1, 4, 5, 3]
                # nei = 6 city = 4
                # parent = [0, 0, -1, 1, 0, 0, 4]           order = [0, 1, 4, 5, 3, 6]
                # nei = 2 city = 3
                # parent = [0, 0, 3, 1, 0, 0, 4]            order = [0, 1, 4, 5, 3, 6, 2]




    people = [1] * n
    fuel = 0
    for city in reversed(order[1:]):
        fuel += (people[city] + seats - 1) // seats
        people[parent[city]] += people[city]
    return fuel



        #         [3]
        #        /   \
        #      [1]   [2]
        #         \
        #         [0]
        #        /   \
        #     [4]     [5]
        #    /
        #  [6]

roads = [[3,1],[3,2],[1,0],[0,4],[0,5],[4,6]]
seats = 2
output = 7

res = minimumFuelCost(roads, seats)
res2 = minimumFuelCostII(roads, seats)

print(res)
print(res2)
print(output)