class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        # Start from the row above the bottom row and move upwards
        for i in range(len(triangle) - 2, -1, -1):
            for j in range(len(triangle[i])):
                # Update the current element with the minimum path sum from below
                triangle[i][j] += min(triangle[i + 1][j], triangle[i + 1][j + 1])
                
        # The top element will now hold the minimum path sum
        return triangle[0][0]