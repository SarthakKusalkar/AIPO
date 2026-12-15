values = []

for i in range(8):
    values.append(int(input("Enter value: ")))

def alphabeta(depth, index, maximum, alpha, beta):
    if depth == 3:
        return values[index]

    if maximum:
        best = float('-inf')

        for i in range(2):
            val = alphabeta(depth+1, index*2+i,
                            False, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            val = alphabeta(depth+1, index*2+i,
                            True, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best

print("Best Value:", alphabeta(0, 0, True, float('-inf'), float('inf')))
