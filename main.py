from __future__ import annotations

import heapq
from typing import List, Sequence, Tuple


def min_cable_connection_cost(lengths: Sequence[int]) -> int:
    """
    Given cable lengths, connect them pairwise with minimal total cost.
    Cost of each соединение = sum of two lengths.
    Strategy: always соединяем два найкоротші (min-heap). (Huffman-like)
    """
    if not lengths:
        return 0
    if len(lengths) == 1:
        return 0

    heap = list(lengths)
    heapq.heapify(heap)

    total_cost = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total_cost += cost
        heapq.heappush(heap, cost)

    return total_cost


# -------- Optional task: merge k sorted lists using a min-heap --------
def merge_k_lists(lists: List[List[int]]) -> List[int]:
    """
    Merge k sorted lists into one sorted list using a min-heap.
    Complexity: O(N log k), N = total elements.
    """
    result: List[int] = []
    heap: List[Tuple[int, int, int]] = []  # (value, list_index, element_index)

    # push first element of each list
    for li, arr in enumerate(lists):
        if arr:
            heapq.heappush(heap, (arr[0], li, 0))

    while heap:
        val, li, ei = heapq.heappop(heap)
        result.append(val)

        next_i = ei + 1
        if next_i < len(lists[li]):
            heapq.heappush(heap, (lists[li][next_i], li, next_i))

    return result


def demo() -> None:
    # Task 1 demo
    cables = [4, 3, 2, 6]
    print("Cable lengths:", cables)
    print("Minimal total cost:", min_cable_connection_cost(cables))
    # expected: 29 (2+3=5, 4+5=9, 6+9=15; total 5+9+15=29)

    # Optional demo
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    print("\nLists:", lists)
    print("Merged list:", merge_k_lists(lists))


if __name__ == "__main__":
    demo()
