import sqlite3
sepet={}
veritabanı=sqlite3.connect('cafe_veritabani.sqlite')
imleç=veritabanı.cursor()

imleç.execute("CREATE TABLE IF NOT EXISTS menü (isim,fiyat)")
imleç.execute("SELECT *FROM menü")

if len(imleç.fetchall())==0:
    ürünler=[("Filtre Kahve",60),("Latte",85),("Americano",65),("Çay",25),("Mocha",95)]
    for u in ürünler:
        imleç.execute("INSERT INTO menü VALUES (?, ?)", u)
        veritabanı.commit()
while True:
    print("""
          1.Menü
          2.Sipariş Ekle
          3.Ödeme
          4.Çıkış
          """)
    
    seçim=input("Seçiniz: ").strip()

    if seçim=="1":
        imleç.execute("SELECT *FROM menü")
        for i,ürün in enumerate(imleç.fetchall(),1):
            print(f"{i}. {ürün[0]}- {ürün[1]}TL")
    elif seçim=="2":
        try:
            imleç.execute("SELECT *FROM menü")
            liste=imleç.fetchall()

            no=int(input("Ürün no: "))
            adet=int(input("Adet: "))

            if 1<=no<=len(liste):
                alınan=liste[no-1][0]
                if alınan in sepet:
                    sepet[alınan]+=adet
                else:
                    sepet[alınan]=adet
                print("Sepete eklendi")
            else:
                print("Hatalı no")
        except ValueError:
            print("Lütfen tekrar deneyiniz")
    elif seçim=="3":
        if not sepet:
            print("Sepet boş")
        else:
            toplam=0
            for ürün,miktar in sepet.items():
                imleç.execute("SELECT fiyat FROM menü WHERE isim=?",(ürün,))
                fyt=imleç.fetchone()[0]
                ara=fyt*miktar
                toplam+=ara
                print(f"{miktar}x{ürün}={ara}TL")
            print(f"Toplam tutar {toplam}TL")
            onay=input("Ödeme yap (e/h): ").lower()
            if onay=="e":
                while True:
                    kart_no=input("Lütfen 16 haneli kart no girin: ").strip()
                    if len(kart_no)==16 and kart_no.isdigit():
                        print("Ödeme başarılı")
                        sepet.clear()
                        break
                    else:
                        print("Hatalı giriş tekrar deneyin")
            else:
                print("İptal edildi")
    elif seçim=="4":
        print("Çıkış yapıldı")
        break
    else:
        print("Yanlış tuşlama")
    

