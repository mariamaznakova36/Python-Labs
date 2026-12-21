def find_product_index(products, product):
    for index, current_product in enumerate(products):
        if current_product == product:
            return index
    return None


products = ["хлеб", "молоко", "сыр", "молоко"]
product = "молоко"
print(find_product_index(products, product))
