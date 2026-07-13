from models import Product
from inventory import Inventory
from seed_data import add_test_products

""" test add products """
i = Inventory()
i = add_test_products(i)
for product in i.products:
    print(product)

