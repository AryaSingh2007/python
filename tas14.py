# Programed by:Arya Singh
# Roll no:22
# List assignment no:14
price_item=[15,56,44,87,23]
price=0
for i in range(len(price_item)):
    price+=price_item[i]
    avg=price//len(price_item)
print("total bill ",price)
print("average price ",avg)
