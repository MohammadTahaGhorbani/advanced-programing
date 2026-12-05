import pygame, math, random, json, os

pygame.init()

tool = 900
ertefa = 650
safheh = pygame.display.set_mode((tool, ertefa))
pygame.display.set_caption("Golden Time Ring")
saat = pygame.time.Clock()
fps = 60

font = pygame.font.SysFont("Arial", 20)
font_bozorg = pygame.font.SysFont("Arial", 32, True)
font_kheili_bozorg = pygame.font.SysFont("Arial", 48, True)
font_motavasset = pygame.font.SysFont("Arial", 24, True)


def load_rekord():
    if os.path.exists("highscore.json"):
        f = open("highscore.json", "r")
        data = json.load(f)
        f.close()
        return data["high"]
    else:
        return 0


def save_rekord(s):
    f = open("highscore.json", "w")
    json.dump({"high": s}, f)
    f.close()


rekord = load_rekord()

setareha = []
for i in range(150):
    s = {}
    s["x"] = random.randint(0, tool)
    s["y"] = random.randint(0, ertefa)
    s["sorat"] = random.uniform(30, 150)
    s["andazeh"] = random.choice([1, 1, 1, 2])
    s["tw"] = random.uniform(0, math.pi * 2)
    setareha.append(s)

nebula_ha = []
rang_ha = [(60, 20, 90), (20, 50, 100), (90, 25, 80),
           (30, 60, 110), (100, 30, 60)]
for i in range(5):
    n = {}
    n["x"] = random.randint(0, tool)
    n["y"] = random.randint(0, ertefa)
    n["shoaa"] = random.randint(150, 300)
    n["rang"] = random.choice(rang_ha)
    nebula_ha.append(n)

sayareh_x = tool // 2
sayareh_y = ertefa + 150
sayareh_shoaa = 300
sayareh_bala = sayareh_y - sayareh_shoaa

chaleha = []
for i in range(18):
    a = random.uniform(0, math.pi * 2)
    d = random.uniform(0, sayareh_shoaa * 0.9)
    chaleha.append((
        sayareh_x + math.cos(a) * d,
        sayareh_y + math.sin(a) * d,
        random.randint(10, 35)
    ))

zavieh_shoroo = 90.0
payan_mantagheh = 89.0
nesf_avalieh = 35.0
kamtarin_nesf = 6.0

zarreha = []


def to_golden_hast(zavieh, markaz, nesf):
    diff = (zavieh - markaz + 180) % 360 - 180
    if abs(diff) <= nesf:
        return True
    return False


def keshidan_ghos(surf, rang, markaz, shoaa, s_deg, e_deg, pokhni):
    rect = pygame.Rect(markaz[0] - shoaa, markaz[1] - shoaa,
                       shoaa * 2, shoaa * 2)
    s_deg = s_deg % 360
    e_deg = e_deg % 360
    if e_deg < s_deg:
        pygame.draw.arc(surf, rang, rect,
                        math.radians(s_deg), math.radians(360), pokhni)
        pygame.draw.arc(surf, rang, rect, 0, math.radians(e_deg), pokhni)
    else:
        pygame.draw.arc(surf, rang, rect,
                        math.radians(s_deg), math.radians(e_deg), pokhni)


def dayereh_narm(surf, x, y, shoaa, rang, alpha):
    if shoaa < 1:
        return
    s = pygame.Surface((shoaa * 2, shoaa * 2), pygame.SRCALPHA)
    pygame.draw.circle(s, (rang[0], rang[1], rang[2], alpha),
                       (shoaa, shoaa), shoaa)
    surf.blit(s, (int(x - shoaa), int(y - shoaa)))


def keshidan_nebula(surf, x, y, shoaa, rang):
    i = 0
    while i < 3:
        andazeh = int(shoaa * (1 - i * 0.25))
        alpha = 10 + i * 4
        dayereh_narm(surf, x, y, andazeh, rang, alpha)
        i = i + 1


def keshidan_sayareh(surf, cx, cy, shoaa):
    i = 0
    while i < 3:
        gr = shoaa + 5 + i * 6
        dayereh_narm(surf, cx, cy, gr, (70, 110, 200), 18 - i * 6)
        i = i + 1
    pygame.draw.circle(surf, (45, 35, 75), (int(cx), int(cy)), shoaa)
    pygame.draw.circle(surf, (85, 70, 125),
                       (int(cx - shoaa * 0.18), int(cy - shoaa * 0.18)),
                       int(shoaa * 0.88))
    for cr_x, cr_y, cr_shoaa in chaleha:
        if cr_y - cr_shoaa > ertefa:
            continue
        pygame.draw.circle(surf, (35, 25, 55), (int(cr_x), int(cr_y)), cr_shoaa)
        pygame.draw.circle(surf, (65, 50, 95),
                           (int(cr_x - cr_shoaa * 0.15),
                            int(cr_y - cr_shoaa * 0.15)),
                           int(cr_shoaa * 0.72))


def keshidan_safineh(surf, x, y, motor):
    if motor == True:
        fl = int(35 * random.uniform(0.8, 1.2))
    else:
        fl = 8
    pygame.draw.polygon(surf, (255, 100, 0),
                        [(x - 9, y + 18), (x, y + 18 + fl), (x + 9, y + 18)])
    pygame.draw.polygon(surf, (255, 220, 0),
                        [(x - 5, y + 18), (x, y + 18 + int(fl * 0.6)),
                         (x + 5, y + 18)])
    pygame.draw.polygon(surf, (230, 230, 255),
                        [(x, y - 32), (x - 20, y + 20), (x + 20, y + 20)])
    pygame.draw.polygon(surf, (80, 160, 255),
                        [(x, y - 32), (x - 8, y + 6), (x + 8, y + 6)])
    pygame.draw.circle(surf, (0, 255, 255), (x, y - 2), 5)
    pygame.draw.polygon(surf, (200, 220, 255),
                        [(x, y - 32), (x - 20, y + 20), (x + 20, y + 20)], 1)


def keshidan_halgheh(surf, markaz, shoaa, zavieh, markaz_mantagheh, nesf_mantagheh):
    cx = int(markaz[0])
    cy = int(markaz[1])
    pygame.draw.circle(surf, (70, 70, 95), (cx, cy), shoaa, 3)

    s = (markaz_mantagheh - nesf_mantagheh) % 360
    e = (markaz_mantagheh + nesf_mantagheh) % 360
    keshidan_ghos(surf, (255, 160, 20), (cx, cy), shoaa, s, e, 12)
    keshidan_ghos(surf, (255, 220, 60), (cx, cy), shoaa, s, e, 8)
    keshidan_ghos(surf, (255, 255, 200), (cx, cy), shoaa, s, e, 3)

    rad = math.radians(zavieh)
    px = cx + shoaa * math.cos(rad)
    py = cy - shoaa * math.sin(rad)
    pygame.draw.line(surf, (0, 255, 255), (cx, cy), (int(px), int(py)), 3)
    pygame.draw.circle(surf, (255, 255, 255), (cx, cy), 6)
    pygame.draw.circle(surf, (0, 255, 255), (cx, cy), 4)


def sakhtan_zarreh(x, y, tedad=18):
    for i in range(tedad):
        a = random.uniform(0, math.pi * 2)
        sorat = random.uniform(60, 220)
        p = {}
        p["x"] = x
        p["y"] = y
        p["vx"] = math.cos(a) * sorat
        p["vy"] = math.sin(a) * sorat
        p["zendegi"] = 1.0
        p["rang"] = random.choice([(255, 200, 40),
                                   (255, 240, 150),
                                   (255, 255, 255)])
        zarreha.append(p)


def update_zarreha(dt):
    for p in zarreha[:]:
        p["x"] = p["x"] + p["vx"] * dt
        p["y"] = p["y"] + p["vy"] * dt
        p["vy"] = p["vy"] + 200 * dt
        p["zendegi"] = p["zendegi"] - dt * 1.5
        if p["zendegi"] <= 0:
            zarreha.remove(p)


def keshidan_zarreha(surf):
    for p in zarreha:
        alpha = int(255 * p["zendegi"])
        if alpha < 0:
            alpha = 0
        if alpha > 255:
            alpha = 255
        andazeh = int(5 * p["zendegi"])
        if andazeh < 1:
            andazeh = 1
        dayereh_narm(surf, p["x"], p["y"], andazeh, p["rang"], alpha)


def keshidan_setareha(surf, dt, zaman, harekat):
    for s in setareha:
        tw = 0.6 + 0.4 * math.sin(zaman * 3 + s["tw"])
        b = int(150 + 105 * tw)
        rang = (b, b, min(255, b + 20))
        pygame.draw.circle(surf, rang, (int(s["x"]), int(s["y"])), s["andazeh"])
        if harekat:
            s["y"] = s["y"] + s["sorat"] * dt
            if s["y"] > ertefa:
                s["y"] = 0
                s["x"] = random.randint(0, tool)


vaziat = "waiting"
safineh_x = tool // 2
safineh_y = sayareh_bala - 20
hadaf_y = ertefa * 0.30

zavieh = zavieh_shoroo
nesf_mantagheh = nesf_avalieh
markaz_mantagheh = payan_mantagheh - nesf_mantagheh
sorat = 160.0

emtiaz = 0
khataha = 0
payam = ""
zaman_payam = 0.0

ghablan_dakhel = False
zadeh_emrooz = False

sorat_oft = 0
rekord_jadid = False
rekord_ghabli = rekord
zaman = 0.0

ejra = True
while ejra:
    dt = saat.tick(fps) / 1000.0
    zaman = zaman + dt

    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            ejra = False
        elif ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                ejra = False
            elif ev.key == pygame.K_SPACE:
                if vaziat == "waiting":
                    vaziat = "playing"
                    rekord_ghabli = rekord
                    safineh_y = sayareh_bala - 20
                    zavieh = zavieh_shoroo
                    nesf_mantagheh = nesf_avalieh
                    markaz_mantagheh = payan_mantagheh - nesf_mantagheh
                    sorat = 160.0
                    emtiaz = 0
                    khataha = 0
                    payam = ""
                    zaman_payam = 0.0
                    ghablan_dakhel = False
                    zadeh_emrooz = False
                    rekord_jadid = False
                    zarreha.clear()

                elif vaziat == "playing":
                    if to_golden_hast(zavieh, markaz_mantagheh, nesf_mantagheh) == True:
                        emtiaz = emtiaz + 1
                        payam = "HIT!"
                        zaman_payam = 0.7
                        ppx = safineh_x + 105 + 55 * math.cos(math.radians(zavieh))
                        ppy = safineh_y - 55 * math.sin(math.radians(zavieh))
                        sakhtan_zarreh(ppx, ppy)
                        nesf_mantagheh = nesf_mantagheh * 0.88
                        if nesf_mantagheh < kamtarin_nesf:
                            nesf_mantagheh = kamtarin_nesf
                        markaz_mantagheh = payan_mantagheh - nesf_mantagheh
                        sorat = sorat + 18
                        if sorat > 420:
                            sorat = 420
                        zavieh = zavieh_shoroo
                        ghablan_dakhel = False
                        zadeh_emrooz = False
                    else:
                        khataha = khataha + 1
                        payam = "MISS!"
                        zaman_payam = 0.7
                        if khataha >= 3:
                            vaziat = "falling"
                            sorat_oft = -50
                            if emtiaz > rekord_ghabli:
                                rekord_jadid = True
                                rekord = emtiaz
                                save_rekord(rekord)
                            else:
                                rekord_jadid = False

                elif vaziat == "gameover":
                    vaziat = "waiting"
                    safineh_y = sayareh_bala - 20
                    emtiaz = 0
                    khataha = 0
                    payam = ""
                    zaman_payam = 0.0
                    zarreha.clear()

    if vaziat == "playing":
        if safineh_y > hadaf_y:
            safineh_y = safineh_y - 220 * dt
        zavieh = (zavieh + sorat * dt) % 360
        dakhel = to_golden_hast(zavieh, markaz_mantagheh, nesf_mantagheh)

        if dakhel and ghablan_dakhel == False:
            zadeh_emrooz = False

        if ghablan_dakhel == True and dakhel == False and zadeh_emrooz == False:
            khataha = khataha + 1
            payam = "MISS!"
            zaman_payam = 0.7
            if khataha >= 3:
                vaziat = "falling"
                sorat_oft = -50
                if emtiaz > rekord_ghabli:
                    rekord_jadid = True
                    rekord = emtiaz
                    save_rekord(rekord)
                else:
                    rekord_jadid = False
            else:
                zavieh = zavieh_shoroo
                ghablan_dakhel = False
                zadeh_emrooz = False

        ghablan_dakhel = dakhel

    elif vaziat == "falling":
        sorat_oft = sorat_oft + 800 * dt
        safineh_y = safineh_y + sorat_oft * dt
        if safineh_y >= sayareh_bala - 20:
            safineh_y = sayareh_bala - 20
            vaziat = "gameover"

    update_zarreha(dt)
    if zaman_payam > 0:
        zaman_payam = zaman_payam - dt

    safheh.fill((8, 10, 25))

    for n in nebula_ha:
        keshidan_nebula(safheh, n["x"], n["y"], n["shoaa"], n["rang"])

    harekat = vaziat == "playing" or vaziat == "falling"
    keshidan_setareha(safheh, dt, zaman, harekat)
    keshidan_sayareh(safheh, sayareh_x, sayareh_y, sayareh_shoaa)

    motor = vaziat == "playing"
    keshidan_safineh(safheh, safineh_x, int(safineh_y), motor)

    if vaziat == "playing" or vaziat == "falling":
        keshidan_halgheh(safheh, (safineh_x + 105, int(safineh_y)),
                         55, zavieh, markaz_mantagheh, nesf_mantagheh)

    keshidan_zarreha(safheh)

    bg = pygame.Surface((260, 42), pygame.SRCALPHA)
    bg.fill((0, 0, 0, 130))
    safheh.blit(bg, (tool // 2 - 130, 10))
    hs_txt = font_motavasset.render("HIGH SCORE: " + str(rekord),
                                    True, (255, 215, 0))
    safheh.blit(hs_txt, (tool // 2 - hs_txt.get_width() // 2, 16))

    safheh.blit(font.render("Score: " + str(emtiaz), True, (255, 255, 255)),
                (20, 20))
    safheh.blit(font.render("Misses: " + str(khataha) + "/3",
                            True, (255, 255, 255)), (20, 50))
    safheh.blit(font.render("Golden width: " + str(int(nesf_mantagheh * 2)) + " deg",
                            True, (255, 220, 80)), (20, 80))

    if zaman_payam > 0:
        if payam == "HIT!":
            c = (0, 255, 120)
        else:
            c = (255, 80, 80)
        safheh.blit(font.render(payam, True, c), (20, 115))

    if vaziat == "waiting":
        txt = font_bozorg.render("Press SPACE to start", True, (255, 255, 255))
        safheh.blit(txt, (tool // 2 - txt.get_width() // 2, 100))

    if vaziat == "gameover":
        ov = pygame.Surface((tool, ertefa), pygame.SRCALPHA)
        ov.fill((0, 0, 0, 120))
        safheh.blit(ov, (0, 0))

        if rekord_jadid == True:
            c1 = font_kheili_bozorg.render("CONGRATULATIONS!", True, (255, 215, 0))
            c2 = font_bozorg.render("NEW RECORD: " + str(emtiaz),
                                    True, (0, 255, 150))
            c3 = font.render("Press SPACE to play again",
                             True, (220, 220, 220))
            safheh.blit(c1, (tool // 2 - c1.get_width() // 2, ertefa // 2 - 100))
            safheh.blit(c2, (tool // 2 - c2.get_width() // 2, ertefa // 2 - 30))
            safheh.blit(c3, (tool // 2 - c3.get_width() // 2, ertefa // 2 + 40))
            for i in range(10):
                a = zaman * 2 + i * (math.pi * 2 / 10)
                rr = 180 + math.sin(zaman * 3 + i) * 40
                ppx = tool // 2 + math.cos(a) * rr
                ppy = ertefa // 2 + math.sin(a) * rr * 0.5
                pygame.draw.circle(safheh, (255, 215, 0),
                                   (int(ppx), int(ppy)), 5)
        else:
            l1 = font_kheili_bozorg.render("YOU ARE A LOSER!", True, (255, 80, 80))
            l2 = font_bozorg.render("Score: " + str(emtiaz) +
                                    "   Best: " + str(rekord),
                                    True, (200, 200, 200))
            l3 = font.render("Press SPACE to play again",
                             True, (220, 220, 220))
            safheh.blit(l1, (tool // 2 - l1.get_width() // 2, ertefa // 2 - 100))
            safheh.blit(l2, (tool // 2 - l2.get_width() // 2, ertefa // 2 - 30))
            safheh.blit(l3, (tool // 2 - l3.get_width() // 2, ertefa // 2 + 40))

    pygame.display.flip()

pygame.quit()