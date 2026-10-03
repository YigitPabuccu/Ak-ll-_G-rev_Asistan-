from datetime import datetime
from models.gorev import Gorev
from services.veritabani import VeritabaniYoneticisi

db = VeritabaniYoneticisi()

id_ = db.gorev_ekle(Gorev("Silme testi", datetime(2026, 10, 6, 10, 0)))
print(db.gorev_sil(id_))     # True
print(db.gorev_sil(id_))     # False