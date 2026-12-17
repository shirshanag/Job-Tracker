# from pydantic import BaseModel

# class Product(BaseModel):
#     productName: str
#     price: int
#     inStock: bool = True
# product=Product(productName="Keyboard",price=1500,inStock=True)
# print(product)
# print(product.productName)
# print(product.price)
# print(product.inStock)

# # In json format 
# print(product.model_dump_json())

from pydantic import validate_call

@validate_call
def calculate_total(a:int,b:int):
    return a+b
print(calculate_total("10",20))