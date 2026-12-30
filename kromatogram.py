import math

def pik_ciz(yukseklik):
    noktalar = []
    for x in range(0, 601, 2):
        sinyal = yukseklik * math.exp(-((x - 370) / 12) ** 2)
        y = round(180 - sinyal / 1400, 1)
        noktalar.append(f"{x},{y}")
    return " ".join(noktalar)