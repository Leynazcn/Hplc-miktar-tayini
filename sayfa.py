from flask import Flask, render_template_string
from hesap import miktar_hesapla
from kontrol import sonuc_kontrol
from kromatogram import pik_ciz

app = Flask(__name__)

STD_ALAN = 1520340
STD_TARTIM = 50.0
SAFLIK = 99.8
STD_YUKSEKLIK = 184200

numuneler = [
    {"ad": "Numune 1", "alan": 1512800, "yukseklik": 183300, "tartim": 50.2},
    {"ad": "Numune 2", "alan": 1216300, "yukseklik": 147400, "tartim": 50.1},
    {"ad": "Numune 3", "alan": 1531200, "yukseklik": 185500, "tartim": 49.9},
    {"ad": "Numune 4", "alan": 1824400, "yukseklik": 221000, "tartim": 50.0},
]

SAYFA = """
<style>
  body { font-family: Arial; margin: 40px; }
  table { border-collapse: collapse; }
  th, td { padding: 10px 18px; border-bottom: 1px solid #ddd; text-align: right; }
  .yesil { color: green; font-weight: bold; }
  .kirmizi { color: red; font-weight: bold; }
</style>
<h2>Miktar tayini sonuçları</h2>
<p>Limit: %95.0 - %105.0</p>
<table>
  <tr><th>Numune</th><th>Alan</th><th>Yükseklik</th><th>Tartım (mg)</th><th>Miktar (%)</th><th>Sonuç</th></tr>
  {% for n in numuneler %}
  <tr>
    <td>{{ n.ad }}</td><td>{{ n.alan }}</td><td>{{ n.yukseklik }}</td>
    <td>{{ n.tartim }}</td><td>{{ n.miktar }}</td><td class="{{ n.renk }}">{{ n.sonuc }}</td>
  </tr>
  {% endfor %}
</table>
<h2>Kromatogramlar</h2>
<p>Mavi: numune, kırmızı: standart</p>
{% for n in numuneler %}
<div class="kromatogram" style="display: inline-block; margin: 10px;">
  <b>{{ n.ad }}</b><br>
  <svg width="420" viewBox="0 0 600 205">
    <polyline points="{{ std_pik }}" fill="none" stroke="red" stroke-width="5" />
    <polyline class="pik" points="{{ n.pik }}" fill="none" stroke="blue" stroke-width="2" />
    <text x="0" y="200">0 dk</text>
    <text x="350" y="200">6.2 dk</text>
    <text x="555" y="200">10 dk</text>
  </svg>
</div>
{% endfor %}
"""

@app.route("/")
def tablo():
    for n in numuneler:
        n["miktar"] = miktar_hesapla(n["alan"], STD_ALAN, SAFLIK, STD_TARTIM, n["tartim"])
        n["sonuc"] = sonuc_kontrol(n["miktar"])
        if n["sonuc"] == "uygun":
            n["renk"] = "yesil"
        else:
            n["renk"] = "kirmizi"
        n["pik"] = pik_ciz(n["yukseklik"])
    return render_template_string(SAYFA, numuneler=numuneler, std_pik=pik_ciz(STD_YUKSEKLIK))

if __name__ == "__main__":
    app.run()