class Solution:
    def floodFill(
        self, image: list[list[int]], sr: int, sc: int, color: int
    ) -> list[list[int]]:
        rows, cols = len(image), len(image[0])
        original_color = image[sr][sc]

        # If the starting pixel already has the target color, nothing needs to change
        if original_color == color:
            return image

        def dfs(r: int, c: int) -> None:
            # Check bounds and ensure the pixel matches the original color
            if (
                r < 0
                or r >= rows
                or c < 0
                or c >= cols
                or image[r][c] != original_color
            ):
                return

            # Recolor the current pixel
            image[r][c] = color

            # Explore 4-directionally (up, down, left, right)
            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)

        dfs(sr, sc)
        return image