import math

a = int(input("Adad aval: "))
b = int(input("Adad dovom: "))

bmm = math.gcd(a, b)
kmm = abs(a * b) // bmm

print("BMM:", bmm)
print("KMM:", kmm)