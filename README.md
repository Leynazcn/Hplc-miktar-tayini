# HPLC Miktar Tayini Sonuçları

Numune ve standardın pik alanlarından miktarı hesaplayan, sonucu metottaki limitle karşılaştırıp uygun veya uygun değil diyen bir program.

![Program ekranı](ekran.gif)

## Özellikler

- Numune ve standart pik alanlarından miktarı hesaplar.
- Numune ve standart tartımlarını hesaba katar.
- Standardın saflığını hesaba katar.
- Sonucu metottaki limitle karşılaştırıp uygun veya uygun değil der.
- Sıfır ya da eksi numune tartımını kabul etmez.
- Sonuçları renkli bir tabloda ve kromatogramda gösterir.

## Nasıl çalıştırılır

1. Gerekli paketleri kur: `pip install -r requirements.txt`
2. Test tarayıcısını kur: `python -m playwright install chromium`
3. Siteyi aç: `python sayfa.py`
4. Site açıkken ikinci bir terminalde testleri çalıştır: `python -m pytest -v`

## Not

Veriler örnektir. Farkın görünmesi için bazı sonuçlar abartıldı. Kromatogram gerçek cihaz verisi değil, pik yüksekliğinden çizilen bir simülasyondur.
