ENG_KOP_KITOB = 3


def matn_sora(xabar):
    while True:
        matn = input(xabar).strip()
        if matn != "" and ";" not in matn:
            return matn
        print("Bo'sh qoldirmang va ';' belgisini ishlatmang.")


def kitob_tanlash(kitoblar):
    while True:
        try:
            raqam = int(input("Kitob raqami (0 - bekor qilish): "))
        except ValueError:
            print("Faqat son kiriting.")
            continue

        if raqam == 0 or raqam in kitoblar:
            return raqam
        print("Bunday raqamli kitob yo'q.")


def kitobni_chiqar(raqam, kitob):
    if kitob["oquvchi"] == "":
        holat = "mavjud"
    else:
        holat = f"{kitob['oquvchi']} olgan"
    print(f"{raqam:>3}. {kitob['nom']:<22} {kitob['muallif']:<20} {holat}")


def korsatish(kitoblar):
    band = 0
    for raqam, kitob in kitoblar.items():
        kitobni_chiqar(raqam, kitob)
        if kitob["oquvchi"] != "":
            band += 1
    print(f"Jami: {len(kitoblar)} ta, berilgan: {band} ta")


def qidirish(kitoblar):
    soz = matn_sora("Kitob nomi yoki muallif: ").lower()
    topildi = False

    for raqam, kitob in kitoblar.items():
        if soz in kitob["nom"].lower() or soz in kitob["muallif"].lower():
            kitobni_chiqar(raqam, kitob)
            topildi = True

    if not topildi:
        print("Hech narsa topilmadi.")


def olingan_kitoblar(kitoblar, oquvchi):
    nomlar = []
    for kitob in kitoblar.values():
        if kitob["oquvchi"].lower() == oquvchi.lower():
            nomlar.append(kitob["nom"])
    return nomlar


def berish(kitoblar):
    raqam = kitob_tanlash(kitoblar)
    if raqam == 0:
        return ""

    kitob = kitoblar[raqam]
    if kitob["oquvchi"] != "":
        print(f"Bu kitobni {kitob['oquvchi']} olgan.")
        return ""

    oquvchi = matn_sora("O'quvchi ismi: ")
    olinganlar = olingan_kitoblar(kitoblar, oquvchi)
    if len(olinganlar) >= ENG_KOP_KITOB:
        print(f"{oquvchi} avval kitob qaytarishi kerak: {', '.join(olinganlar)}")
        return ""

    kitob["oquvchi"] = oquvchi
    return f"{oquvchi} \"{kitob['nom']}\" kitobini oldi"


def qaytarish(kitoblar):
    raqam = kitob_tanlash(kitoblar)
    if raqam == 0:
        return ""

    kitob = kitoblar[raqam]
    if kitob["oquvchi"] == "":
        print("Bu kitob kutubxonada turibdi.")
        return ""

    oquvchi = kitob["oquvchi"]
    kitob["oquvchi"] = ""
    return f"{oquvchi} \"{kitob['nom']}\" kitobini qaytardi"


def janrlar(kitoblar):
    janrlar_toplami = set()
    for kitob in kitoblar.values():
        janrlar_toplami.add(kitob["janr"])

    for janr in sorted(janrlar_toplami):
        print(f"\n[{janr}]")
        for raqam, kitob in kitoblar.items():
            if kitob["janr"] == janr:
                kitobni_chiqar(raqam, kitob)


def kitob_qoshish(kitoblar):
    nom = matn_sora("Nomi: ")
    muallif = matn_sora("Muallifi: ")
    janr = matn_sora("Janri: ").lower()

    raqam = max(kitoblar, default=0) + 1
    kitoblar[raqam] = {"nom": nom, "muallif": muallif, "janr": janr, "oquvchi": ""}
    return f"Yangi kitob qo'shildi: \"{nom}\""
