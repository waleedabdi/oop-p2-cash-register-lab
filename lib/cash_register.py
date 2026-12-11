#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    self._discount = 0
    self.discount = discount
    self.total = 0
    self.items = []
    self.previous_transactions = []
      # Keep effective amounts aligned so voiding remains correct after discounts.
    self._transaction_totals = []

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    if type(value) is int and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    transaction_total = price * quantity
    self.total += transaction_total
    self.items.extend([item] * quantity)
    self._transaction_totals.append(transaction_total)
    self.previous_transactions.append({
      "item": item,
      "price": price,
      "quantity": quantity,
    })

  def apply_discount(self):
    if self.discount == 0 or not self.previous_transactions:
      print("There is no discount to apply.")
      return

    discount_factor = (100 - self.discount) / 100
    self.total *= discount_factor
    self._transaction_totals = [
      transaction_total * discount_factor
      for transaction_total in self._transaction_totals
    ]
    print(f"After the discount, the total comes to ${self.total:g}.")

  def void_last_transaction(self):
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    transaction = self.previous_transactions.pop()
    self.total -= self._transaction_totals.pop()
    del self.items[-transaction["quantity"]:]
