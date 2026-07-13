from models import Product
from exceptions import DuplicateCodeProductError

def add_test_products(inventory):
    p1 = Product("001", "Mouse", "Logitech", "MX Master 3", 90000.0, 110000.0, 15, ["Perifericos", "Inalambricos", "Premium"])
    p2 = Product("002", "Teclado", "Keychron", "K2 V2", 110000.0, 145000.0, 8, ["Perifericos", "Mecanicos", "Inalambricos"])
    p3 = Product("003", "Procesador", "AMD", "Ryzen 5 5600X", 180000.0, 230000.0, 12, ["Componentes", "CPUs", "AMD"])
    p4 = Product("004", "Procesador", "Intel", "Core i7 13700K", 390000.0, 485000.0, 5, ["Componentes", "CPUs", "Intel"])
    p5 = Product("005", "Placa de Video", "ASUS", "RTX 4060 Ti Dual", 420000.0, 530000.0, 6, ["Componentes", "GPUs", "Nvidia"])
    p6 = Product("006", "Memoria RAM", "Corsair", "Vengeance LPX 16GB DD4", 40000.0, 550000.0, 25, ["Componentes", "RAM", "DDR4"])
    p7 = Product("007", "Almacenamiento SSD", "Kingston", "NV2 1TB NVMe", 65000.0, 85000.0, 30, ["Componentes", "Almacenamiento", "SSD"])
    p8 = Product("008", "Fuente de Poder", "Evga", "600W 80 Plus Bronze", 70000.0, 92000.0, 14, ["Componentes", "Fuentes"])
    p9 = Product("009", "Gabinete", "Corsair", "4000D Airflow", 95000.0, 125000.0, 7, ["Componentes", "Gabinetes"])
    p10 = Product("010", "Monitor", "LG", "24MK430H 24\" IPS", 120000.0, 155000.0, 10, ["Monitores", "Oficina"])
    p11 = Product("011", "Monitor", "ASUS", "TUF Gaming 27\" 165Hz", 280000.0, 360000.0, 4, ["Monitores", "Gaming"])
    p12 = Product("012", "Auriculares", "HyperX", "Cloud Flight", 85000.0, 108000.0, 18, ["Perifericos", "Audio", "Gaming"])
    p13 = Product("013", "Notebook", "Lenovo", "IdeaPad 3 15ITL6", 550000.0, 690000.0, 5, ["Equipos", "Notebooks", "Oficina"])
    p14 = Product("014", "Router Wi-Fi", "TP-Link", "Archer C6 AC1200", 35000.0, 48000.0, 20, ["Conectividad", "Routers"])
    p15 = Product("015", "Pasta Termica", "Arctic", "MX-4 4g", 8000.0, 12000.0, 50, ["Componentes", "Refrigeracion", "Accesorios"])
    p16 = Product("016", "Motherboard", "MSI", "B550M PRO-VDH Wi-Fi", 125000.0, 160000.0, 9, ["Componentes", "Motherboards", "AMD"])
    p17 = Product("016", "Motherboard", "MSI", "B550M PRO-VDH Wi-Fi", 125000.0, 160000.0, 9, ["Componentes", "Motherboards", "AMD"])
    p18 = Product("016", "Motherboard", "MSI", "B550M PRO-VDH Wi-Fi", 125000.0, 160000.0, 9, ["Componentes", "Motherboards", "AMD"])

    
    errors = inventory.add_product(p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15, p16, p17, p18)

    if errors:
        print("Se encontraron los siguientes problemas")
        for each in errors:
            print(f" - {each}")

    return inventory