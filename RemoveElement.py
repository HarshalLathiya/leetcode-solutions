class Solution:

    def removeElement(self, nums, val):
        # i represents the position where
        # the next valid element should be written.
        i = 0

        # j scans the entire array.
        for j in range(len(nums)):

            # Keep only elements that are
            # different from val.
            if nums[j] != val:

                # Write the valid element
                # into the next available position.
                nums[i] = nums[j]

                # Move the write pointer.
                i += 1

        # i is the number of elements
        # that are not equal to val.
        return i


def main():

    solution = Solution()

    test_cases = [
        ([3, 2, 2, 3], 3),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2),
        ([1, 2, 3, 4, 5], 10),
        ([2, 2, 2, 2], 2),
        ([], 5),
        ([5], 5),
        ([5], 3),
        ([1, 1, 2, 3, 3, 4], 3)
    ]

    print("=" * 60)
    print("LeetCode #27 - Remove Element")
    print("=" * 60)

    for original, val in test_cases:

        # Copy the array so that the original
        # test case remains unchanged.
        nums = original.copy()

        k = solution.removeElement(nums, val)

        print(f"\nInput:  {original}")
        print(f"Value:  {val}")
        print(f"k:      {k}")
        print(f"Result: {nums[:k]}")
        print(f"Array:  {nums}")


if __name__ == "__main__":
    main()