# Cash Register

A small Python model of an e-commerce cash register. It tracks items and transaction history, applies percentage discounts, and can void the most recent transaction.

## Features

- Optional integer discount from 0 to 100 percent.
- Add one item or a quantity of items to the register.
- Apply the configured discount to the current total.
- Void the most recent item addition, including after a discount.

## Usage

The module is in `lib/`. Start Python from the repository root with `PYTHONPATH=lib`:

```python
from cash_register import CashRegister

register = CashRegister(discount=20)
register.add_item("MacBook Air", 1000)
register.add_item("USB-C adapter", 25, quantity=2)
register.apply_discount()

print(register.total)  # 840.0
print(register.items)  # ['MacBook Air', 'USB-C adapter', 'USB-C adapter']

register.void_last_transaction()
print(register.total)  # 800.0
```

`previous_transactions` stores one record per `add_item` call, with the item name, unit price, and quantity. `items` contains one entry for each unit. Invalid discounts print `Not valid discount` and leave the current discount unchanged.

## Tests

Install the project dependencies and run the test suite:

```sh
pipenv install
pipenv run pytest -q
```

## Demo

![Cash register demo](cash-register-demo.png)
