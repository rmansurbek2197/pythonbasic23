def sonning_raqamlar_yigindisi(n):
    if n == 0:
        return 0
    else:
        return n % 10 + sonning_raqamlar_yigindisi(n // 10)

def asosiy_dastur():
    son = int(input("Son kiriting: "))
    yigindisi = sonning_raqamlar_yigindisi(son)
    print(f"Sonning raqamlar yig'indisi: {yigindisi}")

def qayta_ishlatish():
    qayta = input("Dasturni qayta ishlatmoqchimisiz? (ha/yo'q): ")
    if qayta.lower() == "ha":
        asosiy_dastur()
        qayta_ishlatish()
    else:
        print("Dastur tugadi.")

def xato_kiritish():
    try:
        asosiy_dastur()
        qayta_ishlatish()
    except ValueError:
        print("Xato! Iltimos, son kiriting.")
        xato_kiritish()

def boshlangich_dastur():
    print("Sonning raqamlar yig'indisini hisoblaydigan dastur.")
    print("Dastur uchun son kiriting.")
    xato_kiritish()

boshlangich_dastur()