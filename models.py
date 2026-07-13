from exceptions import InvalidProductValueError, DuplicateCodeProductError

class Product:
    def __init__(self, code, type, brand, model, cost, price, stock, categories):
        errors = []
        if cost < 0:
            errors.append("Error en costo: valor negativo.")
        
        if price < 0:
            errors.append("Error en precio: valor negativo.")

        if price < cost:
            errors.append("Error en precio: valor menor a costo.")

        if stock < 0:
            errors.append("Error en stock: valor negativo.")

        if errors:
            res = ','.join(errors)
            raise InvalidProductValueError(res)

        self.code = code
        self.type = type
        self.brand = brand
        self.model = model
        self.cost = cost
        self.price = price
        self.stock = stock
        self.categories = set(categories)

    def __str__(self):
        return f" #{self.code} | {self.type} {self.brand} {self.model} | Stock:{self.stock}u | Categorias: {', '.join(sorted(self.categories))}"
    
    def create_product(data_products):
        """
        data_products: lista de tuplas/diccionarios con los datos crudos de cada producto
        Retorna: (products_created, errors)
        """

        products = []
        errors = []

        for data in data_products:
            try:
                p = Product(*data)
                products.append(p)
            except InvalidProductValueError as ipve:
                errors.append(ipve)
            except DuplicateCodeProductError as dcpe:
                errors.append(dcpe)
        
        return products, errorsd