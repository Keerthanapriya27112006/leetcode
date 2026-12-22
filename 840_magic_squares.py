
class Solution:
    def numMagicSquaresInside(self, grid):
        rows = len(grid)
        cols = len(grid[0])
        ans = 0

        for i in range(rows - 2):
            for j in range(cols - 2):
                nums = []

                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        nums.append(grid[r][c])

                if sorted(nums) != list(range(1, 10)):
                    continue

                valid = True

                for r in range(i, i + 3):
                    if sum(grid[r][j:j+3]) != 15:
                        valid = False

                for c in range(j, j + 3):
                    if sum(grid[r][c] for r in range(i, i+3)) != 15:
                        valid = False

                if sum(grid[i+x][j+x] for x in range(3)) != 15:
                    valid = False

                if sum(grid[i+x][j+2-x] for x in range(3)) != 15:
                    valid = False

                if valid:
                    ans += 1

        return ans
