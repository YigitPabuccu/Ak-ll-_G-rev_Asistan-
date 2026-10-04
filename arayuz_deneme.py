from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QListWidget, QVBoxLayout, QLineEdit
from services.veritabani import VeritabaniYoneticisi
from models.gorev import Gorev
from datetime import datetime

import sys

gorevler_listesi = []

app = QApplication(sys.argv)    #uygulamayı başlatır
db = VeritabaniYoneticisi()

window = QWidget()              #pencere nesnesini olusturur

window.setWindowTitle("Uygulama İsmi")
window.resize(1000, 700)


etiket = QLabel("Merhaba", window)
ekle = QPushButton("Ekle", window)
sil = QPushButton("Sil", window)
tamamlandi = QPushButton("Tamamlandi", window)
liste_widget = QListWidget(window)

#Etiket özellikleri
etiket.move(10, 10)


#Liste_Widget özellikleri
liste_widget.move(300, 200)
liste_widget.resize(400, 300)


#Gorev_kutu özellikleri
gorev_kutu = QLineEdit(window)
gorev_kutu.move(10, 50)
gorev_kutu.resize(200, 30)


#Ekle özellikleri
ekle.move(300, 10)


#Sil özellikleri
sil.move(300, 40)


#Tamamlandı özellikleri
tamamlandi.move(290, 70)
tamamlandi.resize(100,30)


def listeyi_yenile ():

    global gorevler_listesi

    gorevler_listesi = db.gorevleri_getir()
    etiket.setText("Gorev sayisi: " + str(len(gorevler_listesi)))
    etiket.adjustSize()      #Kutunun boyutunu yazının boyutuna göre otomatik ayarlar


    liste_widget.clear()

    for g in gorevler_listesi:

        if g.tamamlandi:
            liste_widget.addItem("[✓] " + g.baslik)

        else:
            liste_widget.addItem(g.baslik)


def ekle_tiklandi():

    baslik = gorev_kutu.text()

    if not baslik:
        return

    yeni_gorev = Gorev(baslik, datetime.now())
    db.gorev_ekle(yeni_gorev)
    gorev_kutu.clear()

    listeyi_yenile()



def sil_tiklandi():

    satir = liste_widget.currentRow()

    if satir == -1:
        return

    secilen = gorevler_listesi[satir]
    db.gorev_sil(secilen.id)

    listeyi_yenile()




def tamamlandi_tiklandi():

    satir = liste_widget.currentRow()

    if satir == -1:
        return

    secilen = gorevler_listesi[satir]
    db.gorev_guncelle(secilen.id, {"tamamlandi": True})

    listeyi_yenile()


ekle.clicked.connect(ekle_tiklandi)
sil.clicked.connect(sil_tiklandi)
tamamlandi.clicked.connect(tamamlandi_tiklandi)

listeyi_yenile()
    

window.show()                   #pencereyi gosterir

app.exec()                      #pencereyi acık tutar tıklamaların algılanmasını saglar
