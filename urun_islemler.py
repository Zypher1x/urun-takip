import datetime
import os



def urunKayit():
    ürünismi = input('Ürün İsmi:')
    ürünbarkod = input('Ürün Barkodu:')

    while True:
        try:
            ürünsayı = int(input('Ürün Sayısı:'))
            if ürünsayı <= 0:
                print('Ürün sayısı 0 dan büyük olmalıdır.')
                continue
            break
        except ValueError:
            print('Lütfen geçerli bir sayı giriniz.')

    ürünskt = input('Ürün SKT/TETT:')
    ürünraf = input('Ürün Raf No:')
    ürüntarih = datetime.datetime.now().strftime('%d.%m.%Y %H:%M')

    urun_var = False

    if os.path.exists('ürün_liste.txt'):
        with open('ürün_liste.txt', 'r', encoding='utf8') as dosya:
            liste = dosya.readlines()
    else:
        liste = []

    yeni_liste = []

    for satir in liste:
        bilgiler = satir.strip().split(', ')

        if bilgiler[1] == ürünbarkod and bilgiler[0].lower() == ürünismi.lower():
            eski_stok = int(bilgiler[2])
            yeni_stok = eski_stok + ürünsayı

            yeni_liste.append(
                f'{bilgiler[0]}, {bilgiler[1]}, {yeni_stok}\n'
            )
            urun_var = True

        else:
            yeni_liste.append(satir)

    if urun_var:

        with open('ürün_liste.txt', 'w', encoding='utf8') as dosya:
            dosya.writelines(yeni_liste)

        if os.path.exists('ürün_bilgi.txt'):
            with open('ürün_bilgi.txt', 'r', encoding='utf8') as dosya:
                bilgiler_listesi = dosya.readlines()

            yeni_bilgiler = []

            for satir in bilgiler_listesi:
                bilgiler = satir.strip().split(', ')

                if bilgiler[1] == ürünbarkod and bilgiler[0].lower() == ürünismi.lower():
                    bilgiler[2] = str(yeni_stok)

                yeni_bilgiler.append(', '.join(bilgiler) + '\n')

            with open('ürün_bilgi.txt', 'w', encoding='utf8') as dosya:
                dosya.writelines(yeni_bilgiler)

        print(f'\nMevcut ürün bulundu: {ürünismi}')
        print(f'Eski stok: {eski_stok}')
        print(f'Eklenen stok: {ürünsayı}')
        print(f'Yeni stok: {yeni_stok}')

    else:
        # Yeni ürün oluştur
        with open('ürün_liste.txt', 'a', encoding='utf8') as dosya:
            dosya.write(f'{ürünismi}, {ürünbarkod}, {ürünsayı}\n')

        with open('ürün_bilgi.txt', 'a', encoding='utf8') as dosya:
            dosya.write(
                f'{ürünismi}, {ürünbarkod}, {ürünsayı}, '
                f'{ürünskt}, {ürünraf}, {ürüntarih}\n'
            )

        print(f'\nYeni ürün oluşturuldu: {ürünismi}')

    with open('ürün_geçmişi.txt', 'a', encoding='utf8') as dosya:
        dosya.write(
            f'{ürünismi}, {ürünsayı}, {ürünskt}, {ürüntarih}\n'
        )

    print('Ürün kayıt işlemi tamamlandı.')



def urunListe():
    print('1- Ürün Liste')
    print('2- Ürün Bilgi')
    print('3- Ürün Satın Alım Geçmişi')

    tercih = input('Hangi Listeyi Görmek İstiyorsunuz:')

    dosyalar = {
        '1': ('ürün_liste.txt', ['Ürün İsmi', 'Ürün Barkodu', 'Stok']),
        '2': ('ürün_bilgi.txt', ['Ürün İsmi', 'Ürün Barkodu', 'Stok', 'SKT-TETT', 'Raf No', 'Satın Alınan Tarih']),
        '3': ('ürün_geçmişi.txt', ['Ürün İsmi', 'Stok', 'SKT-TETT', 'Satın Alınan Tarih'])
    }

    if tercih not in dosyalar:
        print('Geçerli bir işlem giriniz.')
        return

    dosya, basliklar = dosyalar[tercih]

    if not os.path.exists(dosya):
        print('Henüz kayıt bulunmuyor.')
        return

    with open(dosya, 'r', encoding='utf8') as liste:
        okunan = liste.readlines()

    print('\n' + ' '.join(f'{baslik:<22}' for baslik in basliklar))
    print('═' * 120)

    for satir in okunan:
        veriler = satir.strip().split(', ')
        print(' '.join(f'{veri:<22}' for veri in veriler))

def urunAra():
    aranan = input('Ürün İsmi veya Barkodu Giriniz:').lower()

    if not os.path.exists('ürün_liste.txt'):
        print('Ürün listesi bulunamadı.')
        return

    with open('ürün_liste.txt', 'r', encoding='utf8') as dosya:
        urunler = dosya.readlines()

    bulundu = False

    for urun in urunler:
        bilgiler = urun.strip().split(', ')

        if aranan in bilgiler[0].lower() or aranan in bilgiler[1].lower():
            print('\nÜrün Bulundu!')
            print(f'Ürün İsmi: {bilgiler[0]}')
            print(f'Barkod: {bilgiler[1]}')
            print(f'Stok: {bilgiler[2]}')
            bulundu = True

    if not bulundu:
        print('Aranan ürün bulunamadı.')
    


def urunKritikStok():
    if not os.path.exists('ürün_liste.txt'):
        print('Ürün listesi bulunamadı.')
        return

    with open('ürün_liste.txt', 'r', encoding='utf8') as dosya:
        urunler = dosya.readlines()

    print('\nKRİTİK STOK LİSTESİ')
    print('Ürün İsmi'.ljust(25), 'Barkod'.ljust(20), 'Stok')
    print('═' * 65)

    bulundu = False

    for urun in urunler:
        bilgiler = urun.strip().split(', ')

        try:
            stok = int(bilgiler[2])
        except ValueError:
            continue

        if stok < 50:
            print(bilgiler[0].ljust(25), bilgiler[1].ljust(20), stok)
            bulundu = True

    if not bulundu:
        print('Kritik stokta ürün bulunmuyor.')


def urunDuzenle():
    barkod = input('Düzenlenecek Ürünün Barkodunu Giriniz:')

    dosyalar = [
        'ürün_liste.txt',
        'ürün_bilgi.txt'
    ]

    if not os.path.exists('ürün_liste.txt'):
        print('Ürün bulunamadı.')
        return

    with open('ürün_liste.txt', 'r', encoding='utf8') as dosya:
        liste = dosya.readlines()

    urun_bulundu = False
    yeni_liste = []

    for satir in liste:
        bilgiler = satir.strip().split(', ')

        if bilgiler[1] == barkod:
            urun_bulundu = True

            print('\nMevcut Bilgiler:', bilgiler)

            yeni_isim = input(f'Yeni Ürün İsmi ({bilgiler[0]}):') or bilgiler[0]
            yeni_barkod = input(f'Yeni Barkod ({bilgiler[1]}):') or bilgiler[1]
            yeni_stok = input(f'Yeni Stok ({bilgiler[2]}):') or bilgiler[2]

            yeni_liste.append(f'{yeni_isim}, {yeni_barkod}, {yeni_stok}\n')
        else:
            yeni_liste.append(satir)

    if not urun_bulundu:
        print('Ürün bulunamadı.')
        return

    with open('ürün_liste.txt', 'w', encoding='utf8') as dosya:
        dosya.writelines(yeni_liste)

    if os.path.exists('ürün_bilgi.txt'):
        with open('ürün_bilgi.txt', 'r', encoding='utf8') as dosya:
            bilgiler_listesi = dosya.readlines()

        yeni_bilgiler = []

        for satir in bilgiler_listesi:
            bilgiler = satir.strip().split(', ')

            if bilgiler[1] == barkod:
                bilgiler[0] = yeni_isim
                bilgiler[1] = yeni_barkod
                bilgiler[2] = yeni_stok

            yeni_bilgiler.append(', '.join(bilgiler) + '\n')

        with open('ürün_bilgi.txt', 'w', encoding='utf8') as dosya:
            dosya.writelines(yeni_bilgiler)

    print('Ürün başarıyla güncellendi.')


def urunSil():
    barkod = input('Silinecek Ürünün Barkodunu Giriniz:')

    if not os.path.exists('ürün_liste.txt'):
        print('Ürün bulunamadı.')
        return

    with open('ürün_liste.txt', 'r', encoding='utf8') as dosya:
        liste = dosya.readlines()

    yeni_liste = []
    bulundu = False

    for satir in liste:
        bilgiler = satir.strip().split(', ')

        if bilgiler[1] == barkod:
            bulundu = True
        else:
            yeni_liste.append(satir)

    if not bulundu:
        print('Ürün bulunamadı.')
        return

    onay = input('Ürünü silmek istediğinize emin misiniz? (E/H):').upper()

    if onay != 'E':
        print('Silme işlemi iptal edildi.')
        return

    with open('ürün_liste.txt', 'w', encoding='utf8') as dosya:
        dosya.writelines(yeni_liste)

    for dosya_adi in ['ürün_bilgi.txt']:
        if os.path.exists(dosya_adi):
            with open(dosya_adi, 'r', encoding='utf8') as dosya:
                satirlar = dosya.readlines()

            yeni_satirlar = []

            for satir in satirlar:
                bilgiler = satir.strip().split(', ')

                if len(bilgiler) > 1 and bilgiler[1] != barkod:
                    yeni_satirlar.append(satir)

            with open(dosya_adi, 'w', encoding='utf8') as dosya:
                dosya.writelines(yeni_satirlar)

    print('Ürün başarıyla silindi.')


def urunSatis():

    aranan = input('Satılacak Ürün İsmi veya Barkodu:').strip().lower()

    if not os.path.exists('ürün_liste.txt'):
        print('Ürün listesi bulunamadı.')
        return

    with open('ürün_liste.txt', 'r', encoding='utf8') as dosya:
        liste = dosya.readlines()

    bulundu = False
    yeni_liste = []
    satis_bilgisi = None

    for satir in liste:
        bilgiler = satir.strip().split(', ')

        if (aranan == bilgiler[0].lower() or
                aranan == bilgiler[1].lower()):

            bulundu = True

            print(f'\nÜrün: {bilgiler[0]}')
            print(f'Barkod: {bilgiler[1]}')
            print(f'Mevcut Stok: {bilgiler[2]}')

            try:
                stok = int(bilgiler[2])
                satilan = int(input('Satılan Ürün Miktarı:'))

                if satilan <= 0:
                    print('Satış miktarı 0 dan büyük olmalıdır.')
                    return

                if satilan > stok:
                    print('Yetersiz stok! Satış yapılamadı.')
                    return

            except ValueError:
                print('Geçerli bir sayı giriniz.')
                return

            yeni_stok = stok - satilan

            satis_bilgisi = (
                bilgiler[0],
                bilgiler[1],
                satilan,
                yeni_stok
            )

            yeni_liste.append(
                f'{bilgiler[0]}, {bilgiler[1]}, {yeni_stok}\n'
            )

        else:
            yeni_liste.append(satir)

    if not bulundu:
        print('Ürün bulunamadı.')
        return

    # Stok listesini güncelle
    with open('ürün_liste.txt', 'w', encoding='utf8') as dosya:
        dosya.writelines(yeni_liste)

    if os.path.exists('ürün_bilgi.txt'):

        with open('ürün_bilgi.txt', 'r', encoding='utf8') as dosya:
            bilgiler_listesi = dosya.readlines()

        yeni_bilgiler = []

        for satir in bilgiler_listesi:
            bilgiler = satir.strip().split(', ')

            if bilgiler[1] == satis_bilgisi[1]:
                bilgiler[2] = str(satis_bilgisi[3])

            yeni_bilgiler.append(', '.join(bilgiler) + '\n')

        with open('ürün_bilgi.txt', 'w', encoding='utf8') as dosya:
            dosya.writelines(yeni_bilgiler)

    satis_tarihi = datetime.datetime.now().strftime('%d.%m.%Y %H:%M')

    with open('ürün_satış_geçmişi.txt', 'a', encoding='utf8') as dosya:
        dosya.write(
            f'{satis_bilgisi[0]}, {satis_bilgisi[1]}, '
            f'{satis_bilgisi[2]}, {satis_tarihi}\n'
        )

    print('\n========== SATIŞ TAMAMLANDI ==========')
    print(f'Ürün: {satis_bilgisi[0]}')
    print(f'Satılan: {satis_bilgisi[2]}')
    print(f'Kalan Stok: {satis_bilgisi[3]}')
    print('======================================')
