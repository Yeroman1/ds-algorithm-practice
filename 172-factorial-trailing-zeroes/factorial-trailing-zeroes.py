class Solution:
    def trailingZeroes(self, n: int) -> int:
        def factorial_trailing_zeros(n):
            count = 0
            while n >= 5:
                n //= 5
                count += n
            return count


        return factorial_trailing_zeros(n)