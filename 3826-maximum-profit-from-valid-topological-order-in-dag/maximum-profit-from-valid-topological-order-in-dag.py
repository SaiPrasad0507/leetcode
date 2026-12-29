class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:

        # Store prerequisites using bitmasks
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        # dp[mask] = maximum profit after processing mask
        size = 1 << n
        dp = [-1] * size

        dp[0] = 0

        for mask in range(size):

            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            for node in range(n):

                # Skip already processed nodes
                if mask & (1 << node):
                    continue

                # All prerequisites must be processed
                if (pre[node] & mask) == pre[node]:

                    new_mask = mask | (1 << node)

                    new_profit = (
                        dp[mask] + score[node] * pos
                    )

                    dp[new_mask] = max(
                        dp[new_mask], new_profit
                    )

        return dp[size - 1]