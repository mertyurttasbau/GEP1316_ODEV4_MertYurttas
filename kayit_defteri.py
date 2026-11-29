"""
GEP1316 - Ödev 4: Fonksiyon ve Listelerle Mini Uygulama
Senaryo: Çekim ve Sahne Kayıt Defteri
"""


def kayit_ekle(kayitlar: list[dict]) -> dict | None:
    """Yeni bir çekim kaydı alır, doğrular ve listeye sözlük olarak ekler."""
    sahne = input("Sahne / Çekim adı: ").strip()
    if not sahne:
        print("Uyarı: Sahne adı boş bırakılamaz.")
        return None

    tarih = input("Tarih (YYYY-AA-GG, örn. 2026-11-29): ").strip()
    if len(tarih) != 10 or tarih[4] != "-" or tarih[7] != "-":
        print("Uyarı: Tarih biçimini YYYY-AA-GG olarak girin (örn. 2026-11-29).")
        return None

    sure_metin = input("Tahmini süre (dakika, örn. 45 veya 12.5): ").strip().replace(",", ".")
    try:
        sure_dk = float(sure_metin)
        if sure_dk <= 0:
            print("Uyarı: Süre 0'dan büyük bir sayı olmalıdır.")
            return None
    except ValueError:
        print("Uyarı: Lütfen geçerli bir sayısal süre girin.")
        return None

    yeni_kayit = {
        "sahne": sahne,
        "tarih": tarih,
        "sure_dk": sure_dk,
    }
    kayitlar.append(yeni_kayit)
    print(f"Eklendi: '{sahne}' ({tarih}) - {sure_dk:.1f} dk")
    return yeni_kayit


def kayitlari_listele(kayitlar: list[dict]) -> None:
    """Tüm kayıtları düzenli sütunlarla ekrana yazdırır."""
    if not kayitlar:
        print("\nKayıt defteri şu an boş.")
        return

    print("\n--- ÇEKİM KAYIT LİSTESİ ---")
    print(f"{'No':<4} {'Tarih':<12} {'Süre (dk)':>10}  {'Sahne Adı'}")
    print("-" * 52)
    for sira, kayit in enumerate(kayitlar, start=1):
        print(
            f"{sira:<4} {kayit['tarih']:<12} {kayit['sure_dk']:>10.1f}  {kayit['sahne']}"
        )


def tarihe_gore_filtrele(kayitlar: list[dict], baslangic_tarihi: str) -> list[dict]:
    """Verilen tarihten (YYYY-AA-GG) itibaren olan kayıtları döndürür ve gösterir."""
    temiz_tarih = baslangic_tarihi.strip()
    bulunanlar = [k for k in kayitlar if k["tarih"] >= temiz_tarih]

    print(f"\n--- {temiz_tarih} VE SONRASINDAKİ KAYITLAR ({len(bulunanlar)} adet) ---")
    if not bulunanlar:
        print("Bu tarihten sonra kayıt bulunamadı.")
        return []

    for kayit in bulunanlar:
        print(f"* [{kayit['tarih']}] {kayit['sahne']} ({kayit['sure_dk']:.1f} dk)")
    return bulunanlar


def ozet_hesapla(kayitlar: list[dict]) -> dict | None:
    """Toplam süre, ortalama süre ve en uzun çekim süresini hesaplar."""
    if not kayitlar:
        print("\nÖzet hesaplamak için önce kayıt ekleyin.")
        return None

    toplam_sure = sum(k["sure_dk"] for k in kayitlar)
    ortalama_sure = toplam_sure / len(kayitlar)
    en_uzun_kayit = max(kayitlar, key=lambda k: k["sure_dk"])

    print("\n--- SÜRE ÖZETİ ---")
    print(f"Toplam kayıt sayısı : {len(kayitlar)}")
    print(f"Toplam çekim süresi : {toplam_sure:.1f} dk")
    print(f"Ortalama süre       : {ortalama_sure:.1f} dk")
    print(
        f"En uzun çekim       : {en_uzun_kayit['sahne']} "
        f"({en_uzun_kayit['sure_dk']:.1f} dk)"
    )

    return {
        "adet": len(kayitlar),
        "toplam_sure": toplam_sure,
        "ortalama_sure": ortalama_sure,
        "en_uzun_dk": en_uzun_kayit["sure_dk"],
    }


def menu_calistir() -> None:
    """Kullanıcı çıkış yapana kadar çalışan ana menü döngüsü."""
    kayitlar = [
        {"sahne": "Açılış - Atölye Masası", "tarih": "2026-11-20", "sure_dk": 35.0},
        {"sahne": "Koridor Takip Çekimi", "tarih": "2026-11-25", "sure_dk": 50.0},
    ]

    while True:
        print("\n=== ÇEKİM & SAHNE KAYIT DEFTERİ ===")
        print("1. Yeni kayıt ekle")
        print("2. Tüm kayıtları listele")
        print("3. Tarihe göre filtrele")
        print("4. Özet istatistik hesapla")
        print("5. Çıkış")

        secim = input("Seçiminiz (1-5): ").strip().lower()

        if secim in ("1", "ekle"):
            kayit_ekle(kayitlar)
        elif secim in ("2", "listele"):
            kayitlari_listele(kayitlar)
        elif secim in ("3", "filtrele"):
            tarih_girdisi = input("Başlangıç tarihi (YYYY-AA-GG): ")
            tarihe_gore_filtrele(kayitlar, tarih_girdisi)
        elif secim in ("4", "ozet"):
            ozet_hesapla(kayitlar)
        elif secim in ("5", "çıkış", "cikis", "q"):
            print("Program sonlandırıldı. İyi çalışmalar!")
            break
        else:
            print("Geçersiz seçim! Lütfen 1 ile 5 arasında bir değer girin.")


if __name__ == "__main__":
    menu_calistir()