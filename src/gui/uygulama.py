import tkinter as tk

import numpy as np
from PIL import Image, ImageTk

from src.core import islemler as F

ORNEK_FOTO = "ornek/manzara.png"


class Uygulama:
    def __init__(self, kok):
        self.kok = kok
        kok.title("Mini Foto Filtre")

        self.orijinal = None
        self.dizi = None
        self.tk_resim = None
        self._buton_cubugu([
            ("↻ Döndür", lambda: self.uygula(F.dondur)),
            ("⇄ Aynala", lambda: self.uygula(F.aynala)),
        ])

        self.resim_etiketi = tk.Label(kok, bd=0, highlightthickness=0)
        self.resim_etiketi.pack(padx=10, pady=10)

    
        self._buton_cubugu([
            ("Gri", lambda: self.uygula(F.gri)),
            ("Negatif", lambda: self.uygula(F.negatif)),
            ("Eşikle", lambda: self.uygula(lambda d: F.esik(d, 128))),
            ("Sepya", lambda: self.uygula(F.sepya)),
        ])
        self._buton_cubugu([
            ("Bulanık", lambda: self.uygula(lambda d: F.bulanik(d, 3))),
            ("Kenar", lambda: self.uygula(F.kenar)),
            ("Keskinleştir", lambda: self.uygula(F.keskinlestir)),
        ])

    
        cerceve = tk.Frame(kok)
        cerceve.pack(pady=3)
        self.damga_metni = tk.Entry(cerceve, width=24)
        self.damga_metni.insert(0, "© Adınız")
        self.damga_metni.pack(side="left", padx=5)
        tk.Button(cerceve, text="Damga Bas", command=self.damgala).pack(side="left")

        self.yeni_foto(F.yukle(ORNEK_FOTO))

    def _buton_cubugu(self, liste):
        cerceve = tk.Frame(self.kok)
        cerceve.pack(pady=3)
        for yazi, fonksiyon in liste:
            tk.Button(cerceve, text=yazi, width=11, command=fonksiyon).pack(side="left", padx=2)

    def goster(self):
        im = Image.fromarray(self.dizi.astype(np.uint8))
        self.tk_resim = ImageTk.PhotoImage(im)  # saklamazsak resim kayboluyor!
        self.resim_etiketi.config(image=self.tk_resim, width=im.width, height=im.height)

    def yeni_foto(self, d):
        self.orijinal = d
        self.dizi = d.copy()
        self.goster()

    def uygula(self, fn):
        if self.dizi is None:
            return
        self.dizi = fn(self.dizi)
        self.goster()

    def damgala(self):
        if self.dizi is None:
            return
        metin = self.damga_metni.get().strip() or "© Foto Filtre"
        self.uygula(lambda d: F.damga(d, metin))


def calistir():
    kok = tk.Tk()
    Uygulama(kok)
    kok.mainloop()