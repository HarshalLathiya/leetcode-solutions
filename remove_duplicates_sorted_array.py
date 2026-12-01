
class Solution:

    def removeDuplicates(self, nums):
        # i points to the last unique element
        i = 0

        # j scans through the array
        for j in range(1, len(nums)):

            # If a new unique element is found
            if nums[j] != nums[i]:

                # Move the write pointer
                i += 1

                # Store the new unique element
                nums[i] = nums[j]

        # Number of unique elements
        return i + 1


def main():

    solution = Solution()

    test_cases = [
        [1, 1, 2],
        [0, 0, 1, 1, 1, 2, 2, 3, 3, 4],
        [1, 2, 3, 4, 5],
        [2, 2, 2, 2],
        [5],
        [-3, -3, -2, -1, -1, 0],
        [1, 1, 1, 2, 2, 3]
    ]

    print("=" * 60)
    print("LeetCode #26 - Remove Duplicates from Sorted Array")
    print("=" * 60)

    for original in test_cases:

        # Create a copy so each test case remains independent
        nums = original.copy()

        k = solution.removeDuplicates(nums)

        print(f"\nInput:  {original}")
        print(f"k:      {k}")
        print(f"Unique: {nums[:k]}")
        print(f"Array:  {nums}")


if __name__ == "__main__":
    main()