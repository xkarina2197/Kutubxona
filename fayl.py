from datetime import datetime

KITOBLAR_FAYLI = "kitoblar.txt"
TARIX_FAYLI = "tarix.txt"

BOSHLANGICH_KITOBLAR = (
    ("O'tkan kunlar", "Abdulla Qodiriy", "roman"),
    ("Mehrobdan chayon", "Abdulla Qodiriy", "roman"),
    ("Kecha va kunduz", "Cho'lpon", "roman"),
    ("Shum bola", "G'afur G'ulom", "qissa"),
    ("Dunyoning ishlari", "O'tkir Hoshimov", "qissa"),
)


def kitob_yaratish(nom, muallif, janr, oquvchi):
    return {"nom": nom, "muallif": muallif, "janr": janr, "oquvchi": oquvchi}


def yuklash():
    kitoblar = {}
    try:
        with open(KITOBLAR_FAYLI, "r", encoding="utf-8") as fayl:
            for qator in fayl:
                try:
                    raqam, nom, muallif, janr, oquvchi = qator.strip().split(";")
                    kitoblar[int(raqam)] = kitob_yaratish(nom, muallif, janr, oquvchi)
                except ValueError:
                    print("Noto'g'ri qator o'tkazib yuborildi.")
    except FileNotFoundError:
        print("Kitoblar fayli yo'q, boshlang'ich kitoblar olindi.")
        for raqam, malumot in enumerate(BOSHLANGICH_KITOBLAR, 1):
            nom, muallif, janr = malumot
            kitoblar[raqam] = kitob_yaratish(nom, muallif, janr, "")
    return kitoblar


def saqlash(kitoblar):
    with open(KITOBLAR_FAYLI, "w", encoding="utf-8") as fayl:
        for raqam, k in kitoblar.items():
            fayl.write(f"{raqam};{k['nom']};{k['muallif']};{k['janr']};{k['oquvchi']}\n")


def tarixga_yozish(xabar):
    vaqt = datetime.now().strftime("%d.%m.%Y %H:%M")
    with open(TARIX_FAYLI, "a", encoding="utf-8") as fayl:
        fayl.write(f"{vaqt} - {xabar}\n")


def tarixni_oqish():
    try:
        with open(TARIX_FAYLI, "r", encoding="utf-8") as fayl:
            qatorlar = fayl.readlines()
    except FileNotFoundError:
        print("Tarix hali bo'sh.")
        return

    for qator in qatorlar[-10:]:
        print(qator.strip())
