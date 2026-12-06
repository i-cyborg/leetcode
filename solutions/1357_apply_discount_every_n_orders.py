"""
Problem: 1357. Apply Discount Every n Orders
Link: https://leetcode.com/problems/apply-discount-every-n-orders/
Difficulty: Medium | Pattern: Array, Hash Table, Design

Intuition:
N/A

Time Complexity: O(K * P) K -> len(product), P -> len(products)
Space Complexity: O(1)
"""

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.count = 0
        self.discount = discount
        self.products = products
        self.prices = prices

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        bill = 0
        length = len(product)
        for i in range(length):
            bill += self.prices[self.products.index(product[i])] * amount[i]
        if self.count % self.n == 0:
            return bill * ((100 - self.discount) / 100)
        else:
            return bill