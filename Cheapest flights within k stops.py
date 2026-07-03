from collections import defaultdict, deque

class Solution(object):
    def findCheapestPrice(self, n, flights, src, dst, k):

        graph = defaultdict(list)

        for u, v, price in flights:
            graph[u].append((v, price))

        queue = deque([(src, 0)])

        cost = [float("inf")] * n
        cost[src] = 0

        stops = 0

        while queue and stops <= k:

            temp = cost[:]

            for _ in range(len(queue)):

                city, current_cost = queue.popleft()

                if current_cost > cost[city]:
                    continue

                for next_city, price in graph[city]:

                    new_cost = current_cost + price

                    if new_cost < temp[next_city]:
                        temp[next_city] = new_cost
                        queue.append((next_city, new_cost))

            cost = temp
            stops += 1

        if cost[dst] == float("inf"):
            return -1

        return cost[dst]
