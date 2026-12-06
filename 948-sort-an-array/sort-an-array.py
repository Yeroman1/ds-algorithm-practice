class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def merge(left_half, right_half):
            left, right = 0, 0
            merged = []

            while left < len(left_half) and right < len(right_half):
                if left_half[left] <= right_half[right]:
                    merged.append(left_half[left])
                    left += 1
                else:
                    merged.append(right_half[right])
                    right += 1

            while left < len(left_half):
                merged.append(left_half[left])
                left += 1

            while right < len(right_half):
                merged.append(right_half[right])
                right += 1

            return merged

        def mergeSort(left, right, arr):
            if left >= right:
                return [arr[left]]

            mid = (left + right) // 2

            a = mergeSort(left, mid, arr)
            b = mergeSort(mid + 1, right, arr)

            return merge(a, b)

        return mergeSort(0, len(nums) - 1, nums)