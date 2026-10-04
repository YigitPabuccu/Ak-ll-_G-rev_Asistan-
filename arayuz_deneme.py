from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QListWidget
from services.veritabani import VeritabaniYoneticisi

import sys



app = QApplication(sys.argv)    #uygulamayı başlatır
db = VeritabaniYoneticisi()

window = QWidget()              #pencere nesnesini olusturur

window.setWindowTitle("Uygulama İsmi")
window.resize(1000, 700)


etiket = QLabel("Merhaba", window)
buton = QPushButton("Tıkla",window)

etiket.move(10, 10)
# etiket.resize(300, 10) buda olur kutu boyutu için
buton.move(10, 150)

liste_widget = QListWidget(window)
liste_widget.move(300, 200)
liste_widget.resize(400, 300)

def tiklandi ():

    liste = db.gorevleri_getir()
    etiket.setText("Gorev sayisi: " + str(len(liste)))
    etiket.adjustSize()      #Kutunun boyutunu yazının boyutuna göre otomatik ayarlar

    liste_widget.clear()

    for g in liste:

        liste_widget.addItem(g.baslik)


buton.clicked.connect(tiklandi)
    

window.show()                   #pencereyi gosterir

app.exec()                      #pencereyi acık tutar tıklamaların algılanmasını saglar
