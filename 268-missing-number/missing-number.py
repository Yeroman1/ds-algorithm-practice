def merge_sort(a):
    if len(a) <= 1:
        return a

    m = len(a) // 2
    l = merge_sort(a[:m])
    r = merge_sort(a[m:])

    b = []
    i = j = 0

    while i < len(l) and j < len(r):
        if l[i] < r[j]:
            b.append(l[i])
            i += 1
        else:
            b.append(r[j])
            j += 1

    b.extend(l[i:])
    b.extend(r[j:])

    return b

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums = merge_sort(nums)
        for i in range(len(nums)):
            if i != nums[i]:
                return i
        return len(nums)