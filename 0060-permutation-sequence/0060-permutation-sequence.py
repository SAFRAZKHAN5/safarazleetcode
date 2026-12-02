import math


class Solution:

  def getPermutation(self, n: int, k: int) -> str:
    digits = [str(i) for i in range(1, n + 1)]
    k -= 1  # convert to 0-based index
    result = []

    for remaining in range(n, 0, -1):
      block_size = math.factorial(remaining - 1)
      idx = k // block_size
      result.append(digits.pop(idx))
      k %= block_size

    return "".join(result)