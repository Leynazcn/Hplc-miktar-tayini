import pytest
def test_tartim_sifir():
    with pytest.raises(ValueError):
        miktar_hesapla(990,1000,99.8,numune_tartim=0)


from hesap import miktar_hesapla

def test_miktar_hesabi():
    assert miktar_hesapla(990, 1000, 99.8) == 98.8



def test_alanları_esit():
    assert miktar_hesapla(numune_alan=1000, std_alan=1000, saflik=99.8) == 99.8

def test_tartim_farkli():
    assert miktar_hesapla(990, 1000, 99.8, std_tartim=50.0, numune_tartim=49.5) == 99.8