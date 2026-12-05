import math

peyda_shod = False

for n in range(1, 1001):

    kol = 4 * n

    halat_kol = math.comb(kol, 2)

    halat_hamrang = 4 * math.comb(n, 2)

    ehtemal = (halat_hamrang / halat_kol) * 100

    if 1 <= ehtemal <= 2:

        print("Tedad har rang:", n)
        print("Tedad kol:", kol)
        print("Ehtemal:", round(ehtemal, 2), "%")

        peyda_shod = True

if peyda_shod == False:
    print("Hich javabi peyda nashod!")