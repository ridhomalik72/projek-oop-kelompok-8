from abc import ABC, abstractmethod

class Tanaman(ABC):

    def __init__(self, nama, ppm):
        self._nama = nama
        self._ppm = ppm

    @property
    def get_nama(self):
        return self._nama
    
    @get_nama.setter
    def get_nama(self, nama_baru):
        self.nama = nama_baru

    @property
    def get_ppm(self):
        return self._ppm
    
    @get_ppm.setter
    def get_ppm(self, ppm_baru):
        if ppm_baru < 0:
            print("Nilai ppm tidak valid")
        else:
            self._ppm = ppm_baru

    @abstractmethod
    def hitung_nutrisi(self):
        pass


class TanamanDaun(Tanaman):

    def hitung_nutrisi(self):
        return self._ppm * 0.8


class TanamanBuah(Tanaman):

    def hitung_nutrisi(self):
        return self._ppm * 1.2