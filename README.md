# ✈️ LeetCode 787 — Cheapest Flights Within K Stops

<p align="center">

<img src="https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white">

<img src="https://img.shields.io/badge/Difficulty-Medium-orange?style=for-the-badge">

<img src="https://img.shields.io/badge/Pattern-Graph%20%7C%20BFS-success?style=for-the-badge">

<img src="https://img.shields.io/badge/Status-Solved-brightgreen?style=for-the-badge">

</p>

---

# 📖 Problem Statement

You are given:

* `n` cities numbered from `0` to `n-1`
* `flights[i] = [from, to, price]`
* Source city `src`
* Destination city `dst`
* Maximum allowed stops `k`

Return the **minimum cost** to travel from `src` to `dst` using **at most `k` stops**. If no such route exists, return **`-1`**.

---

# 🧠 Pattern Used

* Graph
* Breadth-First Search (BFS)
* Shortest Path

---

# 💡 Intuition

This problem is different from a standard shortest path problem because the cheapest route may use **too many stops**.

Instead of exploring only by minimum cost, we must consider:

* Current city
* Total travel cost
* Number of flights (or stops) used

A **level-order BFS** naturally limits the number of flights explored.

---

# 🚀 Key Insight

* Convert the flight list into an **adjacency list**.
* Each **BFS level** represents **one additional flight**.
* Use a temporary cost array (`temp`) so updates made in the current level do not affect other nodes in the same level.
* After completing one level, copy `temp` back to `cost`.

This ensures that all cities in the same BFS level are processed using the previous level's costs.

---

# 🏗️ Example

Input

```text
n = 4

flights = [
    [0,1,100],
    [1,2,100],
    [2,3,100],
    [0,3,500]
]

src = 0
dst = 3
k = 1
```

Graph

```text
0 ─100→ 1 ─100→ 2 ─100→ 3
│
└────────────500─────────→ 3
```

Possible Routes

```text
Route 1

0 → 3

Cost = 500
Stops = 0
```

```text
Route 2

0 → 1 → 2 → 3

Cost = 300
Stops = 2
```

Since only **1 stop** is allowed:

```text
0 → 1 → 2 → 3
```

is invalid.

Output

```text
500
```

---

# ⚙️ Algorithm

```text
Build an adjacency list.

Initialize:

Queue = [(src, 0)]
Cost array

Repeat for at most (k + 1) BFS levels

    Copy current cost array

    Process every city in the current level

        Relax all outgoing edges

        Update only the temporary array

    Replace cost with the temporary array

Return the destination cost if reachable; otherwise return -1.
```

---

# 💻 Python Solution

```python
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
```

---

# 🔍 Dry Run

Input

```python
src = 0
dst = 3
k = 1
```

### Level 0

```text
Queue

(0, 0)
```

Reach

```text
1 → Cost = 100

3 → Cost = 500
```

---

### Level 1

Process

```text
City 1
```

Reach

```text
2 → Cost = 200
```

Maximum allowed stops reached.

Final Cost

```text
City 3 = 500
```

Answer

```text
500
```

---

# 📊 Complexity Analysis

| Operation            |         Complexity |
| -------------------- | -----------------: |
| Build Graph          |               O(E) |
| BFS Traversal        |     O((V + E) × K) |
| **Time Complexity**  | **O((V + E) × K)** |
| **Space Complexity** |       **O(V + E)** |

Where:

* `V` = Number of cities
* `E` = Number of flights
* `K` = Maximum allowed stops

---

# 🎯 Key Learning

* ✅ Represented flights using an adjacency list.
* ✅ Learned level-order BFS for graph traversal.
* ✅ Understood why a temporary cost array is required.
* ✅ Explored shortest paths while respecting stop constraints.
* ✅ Solved the problem efficiently without violating BFS levels.

---

# 🔗 Related Problems

* Network Delay Time
* Path With Minimum Effort
* Swim in Rising Water
* Dijkstra's Algorithm
* Bellman-Ford Algorithm

---

# ⭐ Conclusion

Cheapest Flights Within K Stops combines **Graph traversal**, **Breadth-First Search**, and **Shortest Path** concepts. By processing the graph level by level and delaying cost updates until the current level is complete, the algorithm correctly respects the stop limit while finding the minimum travel cost. This approach achieves an efficient solution with **O((V + E) × K)** time complexity.
