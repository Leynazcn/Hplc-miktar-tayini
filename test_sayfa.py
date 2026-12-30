from playwright.sync_api import expect

def test_numune_1_uygun(page):
    page.goto("http://127.0.0.1:5000")
    satir = page.locator("tr", has_text="Numune 1")
    sonuc = satir.locator("td").last
    expect(sonuc).to_have_text("uygun")
    expect(sonuc).to_have_class("yesil")

def test_dort_kromatogram(page):
    page.goto("http://127.0.0.1:5000")
    expect(page.locator(".kromatogram")).to_have_count(4)

def test_numune_2_uygun_degil(page):
    page.goto("http://127.0.0.1:5000")
    satir = page.locator("tr", has_text="Numune 2")
    sonuc = satir.locator("td").last
    expect(sonuc).to_have_text("uygun değil")
    expect(sonuc).to_have_class("kirmizi")

