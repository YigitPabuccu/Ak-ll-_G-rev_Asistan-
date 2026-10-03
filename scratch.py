from datetime import datetime
from models.gorev import Gorev
from services.veritabani import VeritabaniYoneticisi

db = VeritabaniYoneticisi()

db.gorev_ekle(Gorev("A", datetime(2026, 10, 5, 10, 0), kategori="is"))
db.gorev_ekle(Gorev("B", datetime(2026, 10, 6, 10, 0), kategori="spor"))
db.gorev_ekle(Gorev("C", datetime(2026, 10, 7, 10, 0), kategori="is"))

print(len(db.gorevleri_getir()))                                   # hepsi
print(len(db.gorevleri_getir(kategori="is")))                      # 2 beklenir (A ve C)
print(len(db.gorevleri_getir(baslangic=datetime(2026, 10, 6),
                             bitis=datetime(2026, 10, 7))))        # 1 beklenir (sadece B)

for g in db.gorevleri_getir(baslangic=datetime(2026, 10, 5), bitis=datetime(2026, 10, 6)):
    print(g.baslik, g.tarih_saat)