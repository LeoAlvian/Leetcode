"""
2092. Find All People With Secret

Solved
Hard
Topics
premium lock icon
Companies
Hint

You are given an integer n indicating there are n people numbered from 0 to n - 1. You are also given a 0-indexed 2D integer array meetings where meetings[i] = [xi, yi, timei] indicates that person xi and person yi have a meeting at timei. A person may attend multiple meetings at the same time. Finally, you are given an integer firstPerson.

Person 0 has a secret and initially shares the secret with a person firstPerson at time 0. This secret is then shared every time a meeting takes place with a person that has the secret. More formally, for every meeting, if a person xi has the secret at timei, then they will share the secret with person yi, and vice versa.

The secrets are shared instantaneously. That is, a person may receive the secret and share it with people in other meetings within the same time frame.

Return a list of all the people that have the secret after all the meetings have taken place. You may return the answer in any order.

 

Example 1:

Input: n = 6, meetings = [[1,2,5],[2,3,8],[1,5,10]], firstPerson = 1
Output: [0,1,2,3,5]
Explanation:
At time 0, person 0 shares the secret with person 1.
At time 5, person 1 shares the secret with person 2.
At time 8, person 2 shares the secret with person 3.
At time 10, person 1 shares the secret with person 5.​​​​
Thus, people 0, 1, 2, 3, and 5 know the secret after all the meetings.



Example 2:

Input: n = 4, meetings = [[3,1,3],[1,2,2],[0,3,3]], firstPerson = 3
Output: [0,1,3]
Explanation:
At time 0, person 0 shares the secret with person 3.
At time 2, neither person 1 nor person 2 know the secret.
At time 3, person 3 shares the secret with person 0 and person 1.
Thus, people 0, 1, and 3 know the secret after all the meetings.



Example 3:

Input: n = 5, meetings = [[3,4,2],[1,2,1],[2,3,1]], firstPerson = 1
Output: [0,1,2,3,4]
Explanation:
At time 0, person 0 shares the secret with person 1.
At time 1, person 1 shares the secret with person 2, and person 2 shares the secret with person 3.
Note that person 2 can share the secret at the same time as receiving it.
At time 2, person 3 shares the secret with person 4.
Thus, people 0, 1, 2, 3, and 4 know the secret after all the meetings.
 

Constraints:

2 <= n <= 105
1 <= meetings.length <= 105
meetings[i].length == 3
0 <= xi, yi <= n - 1
xi != yi
1 <= timei <= 105
1 <= firstPerson <= n - 1


Hint 1
Could you model all the meetings happening at the same time as a graph?
Hint 2
What data structure can you use to efficiently share the secret?
Hint 3
You can use the union-find data structure to quickly determine who knows the secret and share the secret.
"""




# Solving this problem using DFS with time: O(m logm + n) with space: O(m + n) where m is the number of meeting and n is the number of people
from collections import defaultdict, deque

def findAllPeople(n, meetings, firstPerson):
    secrets  = set([0, firstPerson])
    time = {}
    for src, dst, t in meetings:
        if t not in time:
            time[t] = defaultdict(list)
        time[t][src].append(dst)
        time[t][dst].append(src)
    # time = {
    # 2: defaultdict(<class 'list'>, {
    #   3: [4], 
    #   4: [3]
    #   }), 
    # 1: defaultdict(<class 'list'>, {
    #   1: [2], 
    #   2: [1, 3], 
    #   3: [2]
    #   })}

    def dfs(node, adj):
        if node in visit:
            return
        visit.add(node)
        secrets.add(node)
        for nei in adj[node]:
            dfs(nei, adj)

    for t in sorted(time.keys()):
        visit = set()
        for src in time[t]:
            if src in secrets:
                dfs(src, time[t])

    return list(secrets)



# This functions is faster on leetcode with time: O(n) and space: O(n)
# because we didn't need to sort the adjecency list

def findAllPeopleBFS(n, meetings, firstPerson):
    graph = defaultdict(list)

    for src, dst, t in meetings:
        graph[src].append((dst, t))
        graph[dst].append((src, t))

    # graph = defaultdict(<class 'list'>, {
    #   3: [(4, 2), (2, 1)], 
    #   4: [(3, 2)], 
    #   1: [(2, 1)], 
    #   2: [(1, 1), (3, 1)]
    #       })

    secretTime = [float('inf')] * n
    # secretTime = [inf, inf, inf, inf, inf]
    secretTime[0] = 0
    secretTime[firstPerson] = 0
    # secretTime = [0, 0, inf, inf, inf]
    q = deque([(0, 0), (firstPerson, 0)])
    while q:
        curNode, curTime = q.popleft()
        if curTime > secretTime[curNode]:
            continue
        for nextNode, meetingTime in graph[curNode]:
            if meetingTime >= curTime and meetingTime < secretTime[nextNode]:
                secretTime[nextNode] = meetingTime
                q.append((nextNode, meetingTime))
    return [i for i in range(n) if secretTime[i] != float('inf')]



n = 5
meetings = [[3,4,2],[1,2,1],[2,3,1]]
firstPerson = 1
output = [0,1,2,3,4]

res = findAllPeople(n, meetings, firstPerson)
res2 = findAllPeopleBFS(n, meetings, firstPerson)

print(res)
print(res2)
print(output)