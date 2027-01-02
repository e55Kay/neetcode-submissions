class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix)
        m = len(matrix[0])

        l = 0
        r = (n * m) - 1

        while l <= r:
            mid = (r + l) // 2

            i = mid // m
            j = mid % m

            if matrix[i][j] == target:
                return True

            if matrix[i][j] > target:
                r = mid - 1
            else:
                l = mid + 1

        return False
