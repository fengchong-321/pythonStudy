def func1(s: str, isalnum=False, islower=False) -> bool:
    if not s:
        return False

    if isalnum:
        s = "".join(i for i in s if i.isalnum())

    if islower:
        s = s.lower()

    left, right = 0, len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True


def func2(s: str):
    s1 = s.upper()
    l = [*s1]
    l.reverse()
    print(l)


if __name__ == '__main__':
    l = [1, 2, 3, 5, -1, -2]
    # l.pop(0)
    # print(l)
    # l1 = ['A','C','B']
    # l2 = ['A','D']
    # l3 = ['B','E']
    # newlist = l1+l2+l3
    # # print(newlist)
    # newlist2 = []
    # # [newlist2.append(i) for i in newlist if i not in newlist2]
    # # newlist2 = sorted(set(newlist))
    # newlist2 = list(dict.fromkeys(newlist))
    #
    # newList = [i for i in l if i % 3 == 0 or i % 5 == 0]
    # newList2 = [i for i in l if i >= 0]
    #
    # str1 = "上海 自 来 水来自海上"
    # l1 = [*str1]
    # cleaned = ''.join(i for i in str1 if i.isalnum())
    # print(cleaned)
    #
    # print(func1(str1, isalnum=True, islower=True))
    # func2("abcdefghijklmn")
    #
    s1 = {'a','b','c'}
    s2 = {'c','d'}

    print(s1.difference(s2))
    print(s1.union(s2))
    print(s1.intersection(s2))
    print(s1 & s2)