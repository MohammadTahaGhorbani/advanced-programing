tedad_kol = 6 * 6 * 6

for a in range(1, 7):
    for b in range(a, 7):
        for c in range(b, 7):

            if a == b and b == c:
                halat = 1

            elif a == b or b == c:
                halat = 3

            else:
                halat = 6

            ehtemal = (halat / tedad_kol) * 100

            print(a, b, c)
            print("Ehtemal:", round(ehtemal, 2), "%")
            print("------------------")