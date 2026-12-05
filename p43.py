a = int(input("Adad aval: "))
b = int(input("Adad dovom: "))

x = a
y = b

while y != 0:
    baghimande = x % y
    x = y
    y = baghimande

bmm = x
kmm = (a * b) // bmm

print("BMM:", bmm)
print("KMM:", kmm)