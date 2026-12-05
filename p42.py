a = int(input("Adad aval: "))
b = int(input("Adad dovom: "))

for i in range(1, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
        bmm = i

kmm = (a * b) // bmm

print("BMM:", bmm)
print("KMM:", kmm)