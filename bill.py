product=(input("enter the name of product :"))
price=int(input("enter the price:"))
quantity=int(input("enter the quantity:")) 
discount=int(input("enter the discount percentage:")) 

total=(price*quantity) 
discount_percentage=total*discount/100
grand_total=total-discount_percentage   

print("product:",product)
print("quantity:",quantity)
print("unit price: $",price)

print("subtotal: $",total)
print("discount: $",discount)
print("grand total :$",grand_total)