from dataclasses import dataclass
from datetime import  datetime
from typing import Optional


@dataclass

class Gorev:
    baslik: str
    tarih_saat: datetime
    kategori: str = "genel"
    konum: str =""                                                       #Burada gorev sınıfını açıp alanları nesne olarak tanımladık
    acik_havada: bool = False
    tamamlandi: bool = False
    user_id: str = ""
    id: Optional[str] = None

    def to_dict(self) -> dict:

        return{
            "user_id": self.user_id,
            "baslik": self.baslik,
            "tarih_saat": self.tarih_saat,
            "kategori": self.kategori,                                   #Burada tanımlanan nesneleri MongoDB anlasın dıye dict'e çeviriyoruz
            "konum": self.konum,
            "acik_havada": self.acik_havada,
            "tamamlandi": self.tamamlandi,
        }

    @classmethod
    def from_dict(cls, d: dict) -> "Gorev":
        return cls(
            id=str(d["_id"]),
            user_id=d["user_id"],                                        #Tanımlanan nesneleri dict'e çevirmiştik ve onları tekrar nesneye çevirdik
            baslik=d["baslik"],
            tarih_saat=d["tarih_saat"],
            kategori=d.get("kategori", "genel"),
            konum=d.get("konum", ""),
            acik_havada=d.get("acik_havada", False),
            tamamlandi=d.get("tamamlandi", False),
        )