import math

ghermez = int(input("Tedad toop haye ghermez: "))
abi = int(input("Tedad toop haye abi: "))
zard = int(input("Tedad toop haye zard: "))

kol = ghermez + abi + zard

if ghermez < 0 or abi < 0 or zard < 0:
    print("Error: Tedad nemitavanad manfi bashad")

elif kol < 3:
    print("Tedad toop ha bayad bishtar az 2 bashad")

else:
    halat_kol = math.comb(kol, 3)

    for g in range(4):
        for a in range(4 - g):

            z = 3 - g - a

            if g <= ghermez and a <= abi and z <= zard:

                halat_mored = math.comb(ghermez, g) * math.comb(abi, a) * math.comb(zard, z)

                ehtemal = halat_mored / halat_kol

                print(g, "ghermez,", a, "abi,", z, "zard")
                print("Ehtemal:", round(ehtemal * 100, 2), "%")
                print("----------------------")