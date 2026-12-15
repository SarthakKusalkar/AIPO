import heapq

goal = (1,2,3,4,5,6,7,8,0)

def h(s):
    return sum(abs(i//3-goal.index(x)//3) +
               abs(i%3-goal.index(x)%3)
               for i,x in enumerate(s) if x)

def solve(start):
    pq = [(h(start), 0, start)]
    visited = set()

    while pq:
        f, g, s = heapq.heappop(pq)

        if s == goal:
            print("Goal Reached:", s)
            return

        if s in visited:
            continue
        visited.add(s)

        z = s.index(0)
        r, c = divmod(z, 3)

        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                j = nr*3+nc
                a = list(s)
                a[z], a[j] = a[j], a[z]
                ns = tuple(a)

                if ns not in visited:
                    heapq.heappush(pq, (g+1+h(ns), g+1, ns))

    print("No solution")

solve((1,2,3,4,5,6,0,7,8))
