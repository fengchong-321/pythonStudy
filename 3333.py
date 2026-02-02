from typing import List


def twoSum(nums: List[int], target: int) -> List[int]:
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]


def isPalindrome(x: int) -> bool:
    x = str(x)
    left, right = 0, len(x) - 1
    while left < right:
        if x[left] != x[right]:
            return False
        left += 1
        right -= 1
    return True


def romanToInt(s: str) -> int:
    d = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    result = 0
    n = len(s)
    for i in range(n):
        if i < n - 1 and d[s[i]] < d[s[i + 1]]:
            result -= d[s[i]]
        else:
            result += d[s[i]]
    return result


def longestCommonPrefix(strs: List[str]) -> str:
    if not strs:
        return ""

    result = []
    s = zip(*strs)
    for char in s:
        if len(set(char)) == 1:
            result.append(char[0])
        else:
            break
    return "".join(result)


def longestCommonPrefix2(strs: List[str]) -> str:
    if not strs:
        return ""
    result = []
    n = len(strs[0])
    s = 0
    for i in range(n):
        for j in strs[1:]:
            if i == len(j):
                s = 1
            if j[i] != strs[0][i]:
                s = 1
        if s == 0:
            result.append(strs[0][i])
        if s == 1:
            return "".join(result)


if __name__ == '__main__':
    print(twoSum([3, 2, 4], 6))
    print(isPalindrome(1232))
    print(romanToInt("XIV"))
    print(longestCommonPrefix(["flower", "fly", "flew"]))
    print(longestCommonPrefix2(["flower", "fly", "flew"]))
