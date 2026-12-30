from kontrol import sonuc_kontrol

def test_normal_sonuc():
 assert sonuc_kontrol(99.8)== "uygun"

def test_dusuk_sonuc():
    assert sonuc_kontrol(94.9) == "uygun değil"

def test_alt_sinir():
    assert sonuc_kontrol(95.0) == "uygun"

def test_ust_sinir():
    assert sonuc_kontrol(105.0) == "uygun"

def test_yuksek_sonuc():
    assert sonuc_kontrol(105.1) == "uygun değil"

def test_hammadde_dusuk():
     assert sonuc_kontrol(97.9, 98.0,102.0)== "uygun değil"

def test_hammadde_alt_sinir():
    assert sonuc_kontrol(98.0, 98.0,102.0)== "uygun"