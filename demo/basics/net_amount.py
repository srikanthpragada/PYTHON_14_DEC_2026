# Take qty and price and display net amount after a discount of 15%

#input
price = int(input("Enter price :"))
qty = int(input("Enter quantity :"))

#calculation
amount = price * qty
discount = amount * 15 // 100
net_amount = amount - discount

#output
print(f'Amount     : {amount:6}')
print(f'-Discount  : {discount:6}')
print(f'Net Amount : {net_amount:6}')

