taxRate = 0.08
cartTotal = float(input("Enter the total of your cart: "))

taxTotal = cartTotal * taxRate
receipt = cartTotal + taxTotal

print(f'Your total tax is {taxTotal:.2f}')
print(f'Your total with tax is {receipt:.2f}')
