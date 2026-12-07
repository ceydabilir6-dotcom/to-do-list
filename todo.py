gorevler = []

while True:
    print("\n1) Ekle  2) Listele  3) Sil  4) Çıkış")
    secim = input("Seçim: ").strip()

    if secim == "1":
        gorevler.append(input("Görev: "))
    elif secim == "2":
        for i, g in enumerate(gorevler, start=1):
            print(f"{i}. {g}")
    elif secim == "3":
        no = int(input("Silinecek no: ")).strip()
        if 1 <= no <= len(gorevler):
            gorevler.pop(no - 1)
    elif secim == "4":
        break
