class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # 1. Count how many items have each factor
        freq = [0] * (n + 1)

        min_price = float("inf")

        for factor, price in items:
            freq[factor] += 1
            min_price = min(min_price, price)

        # 2. Calculate free-item gain for each factor
        gain = [0] * (n + 1)

        for factor in range(1, n + 1):
            total = 0

            for multiple in range(factor, n + 1, factor):
                total += freq[multiple]

            # Exclude the item itself
            gain[factor] = total - 1

        # 3. Process cheaper items first
        items.sort(key=lambda x: x[1])

        ans = 0

        # A free-item purchase gives 2 total items.
        # It is useful only when price < 2 * min_price.
        for factor, price in items:

            if price >= 2 * min_price:
                break

            free_count = gain[factor]

            if free_count == 0:
                continue

            # Buy at most the number of available free rewards
            take = min(free_count, budget // price)

            ans += take * 2
            budget -= take * price

            # No more boosted purchases can fit
            if take < free_count:
                break

        # 4. Use remaining budget for cheapest ordinary items
        ans += budget // min_price

        return ans


