class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Negative numbers aren't palindromes.
        # Numbers ending in 0 (except 0 itself) can't be palindromes
        # because a palindrome wouldn't have a leading zero.
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reverted_half = 0
        while x > reverted_half:
            reverted_half = reverted_half * 10 + x % 10
            x //= 10

        # For even digits: x == reverted_half (e.g., 1221 -> x=12, reverted_half=12)
        # For odd digits: x == reverted_half // 10 (e.g., 121 -> x=1, reverted_half=12)
        return x == reverted_half or x == reverted_half // 10