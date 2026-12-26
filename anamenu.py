def anamenü():
    while True:
        print("╔════════════════════════════════╗")
        print("║            Ürün Takip          ║")
        print("╠════════════════════════════════╣")
        print("║   1-Ürün Kayıt                 ║")
        print("║   2-Ürün Liste                 ║")
        print("║   3-Ürün Arama                 ║")
        print("║   4-Ürün Düzenle               ║")
        print("║   5-Ürün K. Stok               ║")
        print("║   6-Ürün Sil                   ║")
        print("║   7-Ürün Satış                 ║")
        print("║   9-Çıkış                      ║")
        print("╚════════════════════════════════╝")

        secim = input("Seçiminizi Giriniz: ")

        if secim == '1':
            from urun_islemler import urunKayit
            urunKayit()

        elif secim == '2':
            from urun_islemler import urunListe
            urunListe()

        elif secim == '3':
            from urun_islemler import urunAra
            urunAra()

        elif secim == '4':
            from urun_islemler import urunDuzenle
            urunDuzenle()

        elif secim == '5':
            from urun_islemler import urunKritikStok
            urunKritikStok()

        elif secim == '6':
            from urun_islemler import urunSil
            urunSil()

        elif secim == '7':
            from urun_islemler import urunSatis
            urunSatis()

        elif secim == '9':
            print("Programdan çıkılıyor...")
            break

        else:
            print("Geçersiz seçim!")

        input("\nAna menüye dönmek için Enter'a basın...")
        
anamenü()