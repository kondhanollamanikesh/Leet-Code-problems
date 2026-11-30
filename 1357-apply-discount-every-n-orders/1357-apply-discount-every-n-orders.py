class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.price_map = {}
        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]
        self.counter=0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0

        # Calculate subtotal
        for i in range(len(product)):
            bill += amount[i] * self.price_map[product[i]]

        # Update customer counter
        self.counter += 1

        # Apply discount to every nth customer
        if self.counter % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return bill

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)