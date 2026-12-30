def miktar_hesapla(numune_alan, std_alan, saflik, std_tartim=50.0, numune_tartim=50.0):
     if numune_tartim<=0:
            raise ValueError("Geçerli bir tartim girin.")

     alan_orani = numune_alan / std_alan
     tartim_orani = std_tartim / numune_tartim
     miktar = alan_orani * tartim_orani * saflik
     return round(miktar, 1)

