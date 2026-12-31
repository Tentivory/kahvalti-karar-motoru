#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahvaltı Karar Motoru
Sabahların en gereksiz ama eğlenceli algoritması.
"""

import random
import time

def kahvalti_karar_ver():
    secenekler = [
        "Menemen (soğanlı, çünkü öyle olmalı)",
        "Simit + peynir + çay (klasik Türk kahramanı)",
        "Yumurta + sucuk (protein bombası)",
        "Mısır gevreği + süt (modern hayatın acı gerçeği)",
        "Sadece çay (kahvaltıyı reddedenler için)",
        "Aç kal, diyet başladı (yalan)"
    ]
    
    tavsiyeler = [
        "Bugün kahvaltını yap, dünyayı kurtar.",
        "Kahve içmeden karar verme.",
        "Menemen tartışmasına girme, kaybedersin.",
        "Özgür ol, ne istersen ye. (ama menemen ye)"
    ]
    
    print("Kahvaltı Karar Motoru çalışıyor...")
    time.sleep(1)
    print("Analiz ediliyor...")
    time.sleep(1)
    print("Kuantum menemen hesaplaması yapılıyor...")
    time.sleep(1)
    
    karar = random.choice(secenekler)
    tavsiye = random.choice(tavsiyeler)
    
    print(f"\n🥣 Karar: {karar}")
    print(f"💡 Tavsiye: {tavsiye}")
    print("\nAfiyet olsun! (ya da afiyet olmasın, sen bilirsin)")

if __name__ == "__main__":
    kahvalti_karar_ver()

# Gizli damga: 31.12.2026 - Kahvaltı Bakanı - Resmi ama değil.
