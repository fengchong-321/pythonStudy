from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l = len(nums)
        for i in range(l):
            for j in range(i + 1, l):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []

    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        x = str(x)
        left, right = 0, len(x) - 1
        while left < right:
            if x[left] != x[right]:
                return False
            left += 1
            right -= 1
        return True

    def romanToInt(self, s: str) -> int:
        values = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        total = 0
        n = len(s)
        for i in range(n):
            if i < n - 1 and values[s[i]] < values[s[i + 1]]:
                total -= values[s[i]]
            else:
                total += values[s[i]]
        return total

    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        result = []
        print(*strs)
        r = (zip(*strs))
        print(list(r))
        for chars in zip(*strs):
            if len(set(chars)) == 1:
                result.append(chars[0])
            else:
                break
        return "".join(result)


if __name__ == '__main__':
    s = Solution()
    # print(s.twoSum([3, 2, 4], 6))
    # print(s.isPalindrome(123))
    print(s.longestCommonPrefix(["flower", "fly", "flew"]))