
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head, k):
        dummy = ListNode(0)
        dummy.next = head

        group_prev = dummy

        while True:

            # -----------------------------------------
            # Step 1: Find the kth node
            # -----------------------------------------
            kth = group_prev

            for _ in range(k):
                kth = kth.next

                # Fewer than k nodes remain
                if kth is None:
                    return dummy.next

            # -----------------------------------------
            # Step 2: Save the node after this group
            # -----------------------------------------
            group_next = kth.next

            # -----------------------------------------
            # Step 3: Reverse the current group
            # -----------------------------------------
            prev = group_next
            current = group_prev.next

            while current != group_next:
                next_node = current.next

                current.next = prev

                prev = current
                current = next_node

            # -----------------------------------------
            # Step 4: Reconnect the reversed group
            # -----------------------------------------

            # The original first node is now
            # the last node of the reversed group.
            old_start = group_prev.next

            # Connect previous part to new first node
            group_prev.next = kth

            # Move group_prev to the end of this group
            group_prev = old_start


# -------------------------------------------------
# Helper: Convert Python list to Linked List
# -------------------------------------------------

def create_linked_list(values):
    dummy = ListNode(0)
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# -------------------------------------------------
# Helper: Convert Linked List to Python list
# -------------------------------------------------

def linked_list_to_list(head):
    result = []

    current = head

    while current:
        result.append(current.val)
        current = current.next

    return result


# -------------------------------------------------
# Main
# -------------------------------------------------

def main():

    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4, 5], 2),
        ([1, 2, 3, 4, 5], 3),
        ([1, 2, 3, 4, 5], 1),
        ([1, 2, 3, 4, 5], 5),
        ([1, 2, 3, 4, 5, 6], 2),
        ([1, 2, 3, 4, 5, 6], 3),
        ([1, 2, 3, 4, 5, 6, 7], 3),
        ([], 2),
        ([1], 1)
    ]

    print("=" * 60)
    print("LeetCode #25 - Reverse Nodes in k-Group")
    print("=" * 60)

    for values, k in test_cases:

        head = create_linked_list(values)

        result = solution.reverseKGroup(head, k)

        print(f"\nInput:  {values}")
        print(f"k:      {k}")
        print(f"Output: {linked_list_to_list(result)}")


if __name__ == "__main__":
    main()