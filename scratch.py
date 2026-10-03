from datetime import datetime
from models.gorev import Gorev
from services.veritabani import VeritabaniYoneticisi

db = VeritabaniYoneticisi()

for g in db.gorevleri_getir():
    print(g)
