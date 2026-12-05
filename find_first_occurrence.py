class Solution:

    def strStr(self, haystack, needle):
        n = len(haystack)
        m = len(needle)

        # Check every possible starting position
        for i in range(n - m + 1):

            # Compare the substring of haystack
            # with needle.
            if haystack[i:i + m] == needle:
                return i

        # Needle was not found
        return -1


def main():

    solution = Solution()

    test_cases = [
        ("sadbutsad", "sad"),
        ("leetcode", "leeto"),
        ("hello", "ll"),
        ("hello", "lo"),
        ("abc", "abc"),
        ("abc", "abcd"),
        ("abc", "xyz"),
        ("aaaaa", "aaa"),
        ("mississippi", "issip"),
        ("mississippi", "pi")
    ]

    print("=" * 60)
    print("LeetCode #28 - Find the Index of the First Occurrence")
    print("=" * 60)

    for haystack, needle in test_cases:

        result = solution.strStr(haystack, needle)

        print(f"\nHaystack: {haystack}")
        print(f"Needle:   {needle}")
        print(f"Index:    {result}")


if __name__ == "__main__":
    main()