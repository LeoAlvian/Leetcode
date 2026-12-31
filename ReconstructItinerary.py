"""
332. Reconstruct Itinerary

Solved
Hard
Topics
premium lock icon
Companies

You are given a list of airline tickets where tickets[i] = [fromi, toi] represent the departure and the arrival airports of one flight. Reconstruct the itinerary in order and return it.

All of the tickets belong to a man who departs from "JFK", thus, the itinerary must begin with "JFK". If there are multiple valid itineraries, you should return the itinerary that has the smallest lexical order when read as a single string.

For example, the itinerary ["JFK", "LGA"] has a smaller lexical order than ["JFK", "LGB"].
You may assume all tickets form at least one valid itinerary. You must use all the tickets once and only once.

 

Example 1:


    ["MUC"]------>["LHR"]------>["SFO"]
       ^                           |
       |                           |
       |                           v
    ["JFK"]                     ["SJC"]

Input: tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
Output: ["JFK","MUC","LHR","SFO","SJC"]



Example 2:

    ["SFO"]<--|
       ^      |                      
       |      |---------|                       
       |                v             
    ["JFK"]<-------->["ALT"]

Input: tickets = [["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]
Output: ["JFK","ATL","JFK","SFO","ATL","SFO"]
Explanation: Another possible reconstruction is ["JFK","SFO","ATL","JFK","ATL","SFO"] but it is larger in lexical order.
 

Constraints:

1 <= tickets.length <= 300
tickets[i].length == 2
fromi.length == 3
toi.length == 3
fromi and toi consist of uppercase English letters.
fromi != toi
"""



# Solving it using DFS with time: O(e^2) and space: O(e)
from collections import defaultdict

def findItinerary(tickets):
    adj = defaultdict(list)
    res = ["JFK"]

    tickets.sort()
    for src, dst in tickets:
        adj[src].append(dst)
    # adj = {
    #   'ATL': ['JFK', 'SFO'], 
    #   'JFK': ['ATL', 'SFO'], 
    #   'SFO': ['ATL']}

    def dfs(node):
        if len(res) == len(tickets) + 1:
            return True
        if node not in adj:
            return False

        temp = adj[node]
        for i, nei in enumerate(temp):
            adj[node].pop(i)
            res.append(nei)
            if dfs(nei):
                return True
            adj[node].insert(i, nei)
            res.pop()
        return False

    dfs("JFK")
    return res



# Adding Second functions that is faster on leetcode

def findItineraryII(tickets):
    adj = defaultdict(list)
    res = []

    tickets.sort(reverse = True)
    for src, dst in tickets:
        adj[src].append(dst)
    # adj = {
    #       'SFO': ['ATL'], 
    #       'JFK': ['SFO', 'ATL'],
    #       'ATL': ['SFO', 'JFK']})

    def dfs(node):
        while adj[node]:
            nei = adj[node].pop()
            dfs(nei)
        res.append(node)
        # res = ['SFO']
        # res = ['SFO', 'ATL']
        # res = ['SFO', 'ATL', 'SFO']
        # res = ['SFO', 'ATL', 'SFO', 'JFK']
        # res = ['SFO', 'ATL', 'SFO', 'JFK', 'ATL']
        # res = ['SFO', 'ATL', 'SFO', 'JFK', 'ATL', 'JFK']

    dfs("JFK")
    return res[::-1]
    




tickets = [["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]
output = ["JFK","ATL","JFK","SFO","ATL","SFO"]

res = findItinerary(tickets)
res2 = findItineraryII(tickets)

print(res)
print(res2)
print(output)