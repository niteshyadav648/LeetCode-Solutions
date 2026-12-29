class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        i = 1
        while i < len(matrix):
            matrix[0].extend(matrix[i])
            i += 1

        del matrix[1:]
        result = matrix.pop(0)
        result.sort()
        return result[k-1]