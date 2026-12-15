from collections import deque

def solve(n):
    start = (tuple(range(n, 0, -1)), (), ())
    goal = ((), (), tuple(range(n, 0, -1)))

    q = deque([(start, [])])
    visited = {start}

    while q:
        state, path = q.popleft()

        if state == goal:
            for move in path:
                print(move)
            print("Total Moves:", len(path))
            return

        for i in range(3):
            if not state[i]:
                continue

            for j in range(3):
                if i == j:
                    continue

                if state[j] and state[i][-1] > state[j][-1]:
                    continue

                rods = [list(x) for x in state]
                disk = rods[i].pop()
                rods[j].append(disk)
                new = tuple(tuple(x) for x in rods)

                if new not in visited:
                    visited.add(new)
                    q.append((new, path + [(chr(65+i), chr(65+j))]))

n = int(input("Enter number of disks: "))
solve(n)
