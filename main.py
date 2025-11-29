"""Minimize cost of connecting network cables using min heap"""
import heapq


def min_cost_to_connect_cables(cable_lengths):
    """Find minimum cost to connect all cables using greedy algorithm with min heap"""
    if len(cable_lengths) < 2:
        return 0

    heapq.heapify(cable_lengths)
    total_cost = 0

    while len(cable_lengths) > 1:
        first = heapq.heappop(cable_lengths)
        second = heapq.heappop(cable_lengths)
        cost = first + second
        total_cost += cost
        heapq.heappush(cable_lengths, cost)

    return total_cost


if __name__ == "__main__":
    cables = [4, 3, 2, 6]
    print(f"Cable lengths: {cables}")
    min_cost = min_cost_to_connect_cables(cables.copy())
    print(f"Minimum cost: {min_cost}")

    print("\nStep-by-step process:")
    cables_demo = [4, 3, 2, 6,]
    heapq.heapify(cables_demo)
    step = 1
    total = 0

    while len(cables_demo) > 1:
        cable1 = heapq.heappop(cables_demo)
        cable2 = heapq.heappop(cables_demo)
        connection_cost = cable1 + cable2
        total += connection_cost
        print(f"Step {step}: Connect {cable1} and {cable2}, cost = {connection_cost}, total = {total}")
        heapq.heappush(cables_demo, connection_cost)
        step += 1
