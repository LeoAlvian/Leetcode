"""
743. Network Delay Time

Solved
Medium
Topics
premium lock icon
Companies
Hint

You are given a network of n nodes, labeled from 1 to n. You are also given times, a list of travel times as directed edges times[i] = (ui, vi, wi), where ui is the source node, vi is the target node, and wi is the time it takes for a signal to travel from source to target.

We will send a signal from a given node k. Return the minimum time it takes for all the n nodes to receive the signal. If it is impossible for all the n nodes to receive the signal, return -1.

 

Example 1:

        [2]
    1 /     \ 1 
    [1]     [3]
           /  1 
        [4]   

Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
Output: 2


Example 2:

Input: times = [[1,2,1]], n = 2, k = 1
Output: 1



Example 3:

Input: times = [[1,2,1]], n = 2, k = 2
Output: -1



Example 4:

            [1]
        1 /     \ 4 
        [2]     [4]
        1 \     / 1 
            [3] 

Input: times = [[1,2,1],[2,3,1],[1,4,4],[3,4,1]], n = 4, k = 1
Output: 3
 

Constraints:

1 <= k <= n <= 100
1 <= times.length <= 6000
times[i].length == 3
1 <= ui, vi <= n
ui != vi
0 <= wi <= 100
All the pairs (ui, vi) are unique. (i.e., no multiple edges.)

Hint 1
We visit each node at some time, and if that time is better than the fastest time we've reached this node, we travel along outgoing edges in sorted order. Alternatively, we could use Dijkstra's algorithm.
"""

from collections import defaultdict
import heapq

def networkDelayTime(times, n, k):
    adj = defaultdict(list)
    for src, dst, w in times:
        adj[src].append((dst, w))

    minHeap = [(0, k)]
    visit = set()
    t = 0

    while minHeap:
        weight, node = heapq.heappop(minHeap)
        if node in visit:
            continue
        visit.add(node)
        t = max(t, weight)
        for nei, neiW in adj[node]:
            if nei not in visit:
                heapq.heappush(minHeap, (weight + neiW, nei))

    return t if len(visit) == n else -1


def networkDelayTime(times, n, k):
    adj = [[] for i in range(n + 1)]

    for src, dst, w in times:
        adj[src].append((dst, w))

    min_heap = [(0, k)]
    dist = [float('inf')] * (n + 1)
    # dist = [inf, inf, inf, inf, inf]
    dist[k] = 0
    # dist = [inf, 0, inf, inf, inf]

    # Dist for every iteration
    # dist = [inf, 0, 1, inf, inf]
    # dist = [inf, 0, 1, inf, 4]
    # dist = [inf, 0, 1, 2, 4]
    # dist = [inf, 0, 1, 2, 3]

    while min_heap:
        time, node = heapq.heappop(min_heap)

        if time > dist[node]:
            continue

        for nei, neiW in adj[node]:
            new_time = time + neiW

            if new_time < dist[nei]:
                dist[nei] = new_time
                heapq.heappush(min_heap, (new_time, nei))

    ans = max(dist[1:])

    return ans if ans != float('inf') else -1


times = [[1,2,1],[2,3,1],[1,4,4],[3,4,1]]
n = 4
k = 1
output = 3

res = networkDelayTime(times, n, k)

print(res)
print(output)