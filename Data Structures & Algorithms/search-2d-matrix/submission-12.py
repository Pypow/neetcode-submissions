class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in range(len(matrix)):
            if matrix[row][0] <= target <= matrix[row][len(matrix[0]) - 1]:
                l, r = 0, len(matrix[0]) - 1
                while l <= r:
                    m = (l + r) // 2
                    if target > matrix[row][m]:
                        r = m - 1
                    elif target < matrix[row][m]:
                        l = m + 1
                    else:
                        return True
        return False

