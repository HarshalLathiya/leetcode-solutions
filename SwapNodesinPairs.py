class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    def swapPairs(self, head):

        # Dummy node helps handle the first pair
        dummy = ListNode(0)
        dummy.next = head

        prev = dummy

        # Need at least two nodes to swap
        while prev.next and prev.next.next:

            first = prev.next
            second = first.next

            # Swap the nodes by changing links

            # 1. Previous node points to second
            prev.next = second

            # 2. First node points to node after second
            first.next = second.next

            # 3. Second node points to first
            second.next = first

            # Move to the next pair
            prev = first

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


# --------------------------------------------------
# Main
# --------------------------------------------------

def main():

    solution = Solution()

    # Test Case 1
    values = [1, 2, 3, 4]

    head = create_linked_list(values)
    result = solution.swapPairs(head)

    print("Test Case 1")
    print("Input  :", values)
    print("Output :", linked_list_to_list(result))
    print()

    # Test Case 2
    values = []

    head = create_linked_list(values)
    result = solution.swapPairs(head)

    print("Test Case 2")
    print("Input  :", values)
    print("Output :", linked_list_to_list(result))
    print()

    # Test Case 3
    values = [1]

    head = create_linked_list(values)
    result = solution.swapPairs(head)

    print("Test Case 3")
    print("Input  :", values)
    print("Output :", linked_list_to_list(result))
    print()

    # Test Case 4
    values = [1, 2, 3]

    head = create_linked_list(values)
    result = solution.swapPairs(head)

    print("Test Case 4")
    print("Input  :", values)
    print("Output :", linked_list_to_list(result))
    print()

    # Additional Test Case
    values = [1, 2, 3, 4, 5, 6]

    head = create_linked_list(values)
    result = solution.swapPairs(head)

    print("Test Case 5")
    print("Input  :", values)
    print("Output :", linked_list_to_list(result))


if __name__ == "__main__":
    main()