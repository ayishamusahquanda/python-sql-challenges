stock = {"apple":3, "banana": 2, "tomato":5}

class OutOfStockError(Exception):
    pass

class UnknownProductError(Exception):
    pass


def restock(product, quantity):
    if product in stock:
        stock[product] += quantity
    else:
        stock[product] = quantity


def sell(product, quantity):
    if product not in stock:
        raise UnknownProductError(f"'{product}' is not a product we carry.")
    if quantity > stock[product]:
        raise OutOfStockError(f"Cannot sell {quantity} {product}(s): only {stock[product]} in stock.")
    if quantity <= 0:
        raise ValueError(f"Sale quantity must be positive, got {quantity}.")
    stock[product] -= quantity


restock("apple", 4)
orders = [("banana", 5), ("mango", 1), ("apple", -3), ("apple", 2)]

for products, quantity in orders:
    try:
        sell(products, quantity)
        print(f"Sold {quantity} {products}.")
    except (OutOfStockError, UnknownProductError, ValueError) as error:
        print(f"Sale failed: {error}")


print(stock)