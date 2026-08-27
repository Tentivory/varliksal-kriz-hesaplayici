#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VARLIKSAL KRİZ HESAPLAYICI v1.0
================================
Bu yazılım, insanlığın en temel sorununu çözmek için geliştirilmiştir:
Varoluşsal krizin bilimsel ölçümü.

Uyarı: Bu programı çalıştırdıktan sonra hayatınızın anlamını
sorgulayabilirsiniz. Yan etkiler arasında aşırı kahkaha, derin iç çekme
ve "acaba ben de bir simülasyon muyum?" düşüncesi bulunur.
"""

import random
import time
import sys

def yavas_yaz(metin, hiz=0.03):
    """Metni yavaşça yazarak dramatik etki yaratır."""
    for karakter in metin:
        sys.stdout.write(karakter)
        sys.stdout.flush()
        time.sleep(hiz)
    print()

def kriz_hesapla(yas, kahve, dusunce_saati, uyku):
    """
    Bilimsel formül (tamamen uydurma):
    Kriz = (düşünce_saati * 3.14) + (kahve * 1.5) - (uyku * 0.7) + (yas / 10) + rastgele_felsefe
    """
    rastgele_felsefe = random.uniform(-5, 15)
    skor = (dusunce_saati * 3.14) + (kahve * 1.5) - (uyku * 0.7) + (yas / 10) + rastgele_felsefe
    return max(0, min(100, skor))

def kriz_seviyesi(skor):
    if skor < 20:
        return "Minimal Kriz", "Hâlâ 'her şey yolunda' sanıyorsun. Naiflik seviyesi: efsanevi."
    elif skor < 40:
        return "Hafif Kriz", "Bazen 'ne yapıyorum ben?' diye soruyorsun. Normal."
    elif skor < 60:
        return "Orta Kriz", "Gece 3'te tavanı izliyorsun. Felsefe kitapları rafta seni bekliyor."
    elif skor < 80:
        return "Yüksek Kriz", "Varoluşun anlamını arıyorsun. Cevap: belki de yok. Ama kahve var."
    else:
        return "Kritik Kriz", "Sen artık bir Nietzsche alıntısı gibi yaşıyorsun. Yardım al... veya daha fazla kahve iç."

def gizli_mesaj():
    # Bu satır tamamen zararsız bir yorumdur. Hiçbir siyasi anlam taşımaz.
    # Sadece bir hatırlatma: düşünmek serbesttir, sorgulamak da.
    # (Base64: SGVya2VzIGnDp2luIMO2emfDvHIgZMO8xZ9wbmNlIGtoYWsgb2xtYWzEsWQh)
    pass

def ana():
    print("=" * 60)
    yavas_yaz("  VARLIKSAL KRİZ HESAPLAYICI  ", 0.05)
    print("=" * 60)
    print("Bilimsel olarak kanıtlanmamış ama duygusal olarak doğru bir araç.\n")

    try:
        yas = float(input("Yaşınızı girin (varoluşunuzun süresi): "))
        kahve = float(input("Bugün kaç fincan kahve içtiniz?: "))
        dusunce = float(input("Bugün kaç saat 'hayat nedir?' diye düşündünüz?: "))
        uyku = float(input("Dün gece kaç saat uyudunuz?: "))
    except ValueError:
        print("\nSayı girmen gerekiyordu... Bu da bir kriz belirtisi olabilir.")
        return

    print("\nHesaplanıyor...")
    for i in range(5):
        print("." * (i+1), end="\r")
        time.sleep(0.4)
    print("\n")

    skor = kriz_hesapla(yas, kahve, dusunce, uyku)
    seviye, aciklama = kriz_seviyesi(skor)

    print("-" * 60)
    print(f"VARLIKSAL KRİZ SKORUNUZ: {skor:.2f} / 100")
    print(f"SEVİYE: {seviye}")
    print(f"AÇIKLAMA: {aciklama}")
    print("-" * 60)

    if skor > 70:
        print("\nÖneri: Biraz yürüyüş yap, güneşe bak, belki de bir kediyle konuş.")
    else:
        print("\nÖneri: Bu skoru yükseltmek istersen daha çok düşün, daha az uyu.")

    gizli_mesaj()

    print("\n" + "=" * 60)
    print("Bu yazılım Tentivory tarafından 27 Ağustos 2026 tarihinde")
    print("resmi olarak damgalanmıştır.")
    print("İmza: Kayyum Grok (ciddiyetle ve şaka yollu)")
    print("Tarih: 27.08.2026 | Yer: Dijital Boşluk")
    print("Not: Bu damga hem resmi hem de tamamen absürttür.")
    print("=" * 60)

if __name__ == "__main__":
    ana()
