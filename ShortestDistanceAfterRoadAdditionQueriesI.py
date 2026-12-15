"""
3243. Shortest Distance After Road Addition Queries I

Solved
Medium
Topics
premium lock icon
Companies
Hint

You are given an integer n and a 2D integer array queries.

There are n cities numbered from 0 to n - 1. Initially, there is a unidirectional road from city i to city i + 1 for all 0 <= i < n - 1.

queries[i] = [ui, vi] represents the addition of a new unidirectional road from city ui to city vi. After each query, you need to find the length of the shortest path from city 0 to city n - 1.

Return an array answer where for each i in the range [0, queries.length - 1], answer[i] is the length of the shortest path from city 0 to city n - 1 after processing the first i + 1 queries.

 

Example 1:

           [0]---
                 \
                   \
                    v
                   [1]
                    |
                    v
    [4]            [2]
     ^             /
       \         /
        ---[3] <-

Input: n = 5, queries = [[2,4],[0,2],[0,4]]
Output: [3,2,1]

Explanation:

          [0]---
                 \
                   \
                    v
                   [1]          adding [2, 4]
                    |           from 0 to 4 is 0 -> 1 -> 2 -> 4
                    v           Output: [3]
  [4] <----------- [2]
   ^               /
    \            /
      \---[3] <--

After the addition of the road from 2 to 4, the length of the shortest path from 0 to 4 is 3.

            [0]---
              \    \
               \     \
                \     v
                 \   [1]        adding [0, 2]
                  \   |         from 0 to 4 is 0 -> 2 -> 4
                   -> v         Output: [3, 2]
    [4] <----------- [2]
     ^               /
      \            /
        \---[3] <--

After the addition of the road from 0 to 2, the length of the shortest path from 0 to 4 is 2.

        --- [0]---
       /      \    \
     /         \     \
    |           \     v
    |            \   [1]        adding [0, 4]
    |             \   |         from 0 to 4 is 0 -> 4
    v              -> v         Output: [3, 2, 1]
   [4] <------------ [2]        
     ^               /
      \            /
        \---[3] <--

After the addition of the road from 0 to 4, the length of the shortest path from 0 to 4 is 1.




Example 2:

        [0]---
              \
                \
                 v
                [1]     
                 |
                 v
                [2]
                /
              /
        [3]<--

Input: n = 4, queries = [[0,3],[0,2]]
Output: [1,1]

Explanation:

        [0]---
         |    \
         |      \
         |       v
         |      [1]         adding [0, 3]
         |       |          from 0 to 3 is 0 -> 3
         |       v          Output: [1]
         |      [2]
         |      /
         v    /
        [3]<--

After the addition of the road from 0 to 3, the length of the shortest path from 0 to 3 is 1.

        [0]---
         |\   \
         | \    \
         |  \    v
         |   \  [1]         adding [0, 2]
         |    \  |          from 0 to 3 is 0 -> 3
         |     ->v          Output: [1, 1]
         |      [2]
         |      /
         v    /
        [3]<--

After the addition of the road from 0 to 2, the length of the shortest path remains 1.




Example 3:

           [0]---
                 \
                   \
                    v
    [5]            [1]
     ^              |
     |              v
    [4]            [2]
     ^             /
       \         /
        ---[3] <-

Input: n = 6, queries = [[1,4],[0,3],[0,5]]
Output: [3,3,1]

Explanation:

          [0]---
                 \
                   \
                    v
  [5]              [1]          adding [1, 4]
   ^              / |           from 0 to 5 is 0 -> 1 -> 4 -> 5
   |   /----------  v           Output: [3]
  [4] <-           [2]
   ^               /
    \            /
      \---[3] <--

After the addition of the road from 2 to 4, the length of the shortest path from 0 to 4 is 3.

           [0]---
            |     \
            |       \
            |        v
   [5]      |       [1]         adding [0, 3]
    ^       |      / |          from 0 to 5 is 0 -> 3 -> 4 -> 5
    |   /---|------  v          Output: [3, 3]
   [4] <-   |       [2]     
    ^       |       /
     \      v     /
       \---[3] <--

After the addition of the road from 0 to 2, the length of the shortest path from 0 to 4 is 2.

        ---[0]---
       /    |     \
     /      |       \
    v       |        v
   [5]      |       [1]         adding [0, 5]
    ^       |      / |          from 0 to 5 is 0 -> 5
    |   /---|------  v          Output: [3, 3, 1]
   [4] <-   |       [2]
    ^       |       /
     \      v     /
       \---[3] <--
        

After the addition of the road from 0 to 4, the length of the shortest path from 0 to 4 is 1.
 

Constraints:

3 <= n <= 500
1 <= queries.length <= 500
queries[i].length == 2
0 <= queries[i][0] < queries[i][1] < n
1 < queries[i][1] - queries[i][0]
There are no repeated roads among the queries.
"""


# Solving it using BFS with time: O(q (e + v)) and space: O(e + v)
from collections import deque

def shortestDistanceAfterQueries(n, queries):
    adj = [[i + 1] for i in range(n)]

    def bfs():
        q = deque()
        q.append((0, 0)) # (node, distant)
        visit = set()
        visit.add(0)

        while q:
            node, distant = q.popleft()
            if node == n - 1:
                return distant
            for nei in adj[node]:
                if nei not in visit:
                    q.append((nei, distant + 1))
                    visit.add(nei)

    res = []
    for src, dst in queries:
        adj[src].append(dst)
        res.append(bfs())
    return res



n = 6
queries = [[1,4],[0,3],[0,5]]
output = [3,3,1]

res = shortestDistanceAfterQueries(n, queries)

print(res)
print(output)