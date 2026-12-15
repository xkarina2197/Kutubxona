from fayl import yuklash, saqlash, tarixga_yozish, tarixni_oqish
from kutubxona import korsatish, qidirish, berish, qaytarish, janrlar, kitob_qoshish

MENYU = (
    "1. Barcha kitoblar",
    "2. Kitob qidirish",
    "3. Kitob berish",
    "4. Kitobni qaytarish",
    "5. Janrlar",
    "6. Yangi kitob qo'shish",
    "7. Tarix",
    "0. Chiqish",
)


def menyuni_chiqar():
    print("\n=== KUTUBXONA ===")
    for band in MENYU:
        print(band)


def ozgarishni_saqlash(kitoblar, xabar):
    if xabar != "":
        print(xabar)
        saqlash(kitoblar)
        tarixga_yozish(xabar)


def main():
    kitoblar = yuklash()

    while True:
        menyuni_chiqar()
        tanlov = input("Tanlang: ").strip()

        match tanlov:
            case "1":
                korsatish(kitoblar)
            case "2":
                qidirish(kitoblar)
            case "3":
                ozgarishni_saqlash(kitoblar, berish(kitoblar))
            case "4":
                ozgarishni_saqlash(kitoblar, qaytarish(kitoblar))
            case "5":
                janrlar(kitoblar)
            case "6":
                ozgarishni_saqlash(kitoblar, kitob_qoshish(kitoblar))
            case "7":
                tarixni_oqish()
            case "0":
                print("Xayr!")
                break
            case _:
                print("Bunday bo'lim yo'q.")


main()
