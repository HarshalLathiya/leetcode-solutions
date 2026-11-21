# LeetCode #23 - Merge k Sorted Lists

import heapq


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    def mergeKLists(self, lists):

        heap = []

        # Step 1:
        # Put the first node of every non-empty list into the heap.
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(
                    heap,
                    (node.val, i, node)
                )

        # Dummy node
        dummy = ListNode(0)
        current = dummy

        # Step 2:
        # Repeatedly take the smallest node.
        while heap:

            value, i, node = heapq.heappop(heap)

            # Add the node to the merged list
            current.next = node
            current = current.next

            # Step 3:
            # Add the next node from the same list.
            if node.next:

                heapq.heappush(
                    heap,
                    (node.next.val, i, node.next)
                )

        return dummy.next


# --------------------------------------------------
# Helper Functions
# --------------------------------------------------

def create_linked_list(values):

    dummy = ListNode(0)
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


def linked_list_to_list(head):

    result = []

    while head:
        result.append(head.val)
        head = head.next

    return result


def create_lists(list_values):

    lists = []

    for values in list_values:
        lists.append(create_linked_list(values))

    return lists


# --------------------------------------------------
# Main
# --------------------------------------------------

def main():

    solution = Solution()

    # Test Case 1
    input_data = [
        [1, 4, 5],
        [1, 3, 4],
        [2, 6]
    ]

    lists = create_lists(input_data)

    result = solution.mergeKLists(lists)

    print("Test Case 1")
    print("Input  :", input_data)
    print("Output :", linked_list_to_list(result))
    print()

    # Test Case 2
    input_data = []

    lists = create_lists(input_data)

    result = solution.mergeKLists(lists)

    print("Test Case 2")
    print("Input  :", input_data)
    print("Output :", linked_list_to_list(result))
    print()

    # Test Case 3
    input_data = [[]]

    lists = create_lists(input_data)

    result = solution.mergeKLists(lists)

    print("Test Case 3")
    print("Input  :", input_data)
    print("Output :", linked_list_to_list(result))
    print()

    # Test Case 4
    input_data = [
        [1, 2, 3],
        [4, 5],
        [0, 10],
        [2, 7]
    ]

    lists = create_lists(input_data)

    result = solution.mergeKLists(lists)

    print("Test Case 4")
    print("Input  :", input_data)
    print("Output :", linked_list_to_list(result))


if __name__ == "__main__":
    main()