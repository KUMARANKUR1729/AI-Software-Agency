import sys

def longest_increasing_subsequence_string(s):
    """
    Finds the longest increasing subsequence in a string.
    This is based on the classic O(n^2) dynamic programming approach.
    If multiple longest subsequences exist, this returns the first one found.
    """
    if not s:
        return ""

    n = len(s)
    # lis[i] will store the longest increasing subsequence ending at index i
    lis = [[char] for char in s]

    for i in range(1, n):
        for j in range(i):
            # Check if the current character can extend the subsequence ending at j
            if s[i] > s[j]:
                # If it can, check if this new subsequence is longer than
                # the best one we've found so far for index i.
                if len(lis[j]) + 1 > len(lis[i]):
                    lis[i] = lis[j] + [s[i]]

    # Find the longest subsequence among all possible ending positions
    max_lis = []
    if lis:
        max_lis = max(lis, key=len)

    return "".join(max_lis)

def main():
    """
    Main function to demonstrate the LIS function with hardcoded test cases.
    """
    test_cases = [
        "abchgfbca",      # Expected: "abch" (or "abcf", "abcg")
        "programming",    # Expected: "agim" (among others like "agmn")
        "zyxw",           # Expected: "z" (or "y", "x", "w")
        "abcdefg",        # Expected: "abcdefg"
        "a",              # Expected: "a"
        "",               # Expected: ""
        "agettkga",       # Expected: "agtk"
        "mississippi",    # Expected: "isp" (one of the possibilities)
        "banana",         # Expected: "bna" (or "aan")
        "13245",          # Expected: "1245"
    ]

    print("--- Longest Increasing Subsequence in a String ---")
    for s in test_cases:
        result = longest_increasing_subsequence_string(s)
        # Using repr() to clearly show empty strings in output
        print(f"Input: {repr(s):<15} -> LIS: {repr(result)}")

if __name__ == "__main__":
    main()