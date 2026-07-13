from models import Product
from exceptions import DuplicateCodeProductError, InvalidProductValueError

class Inventory:
    def __init__(self):
        self.products = []
    
    def add_product(self, *products):
        errors = []

        for each in products:
            try:
                if self.existProductInInventory(each.code):
                    raise DuplicateCodeProductError(f"Ya existe un articulo con el codigo {each.code}.")

                self.products.append(each)
            except DuplicateCodeProductError as e:
                errors.append(str(e))
            except InvalidProductValueError as e:
                errors.append(str(e))

        return errors
    
    def existProductInInventory(self, code):
        res = False
        for each in self.products:
            if each.code == code:
                res = True
        return res