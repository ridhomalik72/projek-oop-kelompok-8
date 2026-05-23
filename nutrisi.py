class Nutrisi:

    def __init__(self, stok):
        self.__stok = stok

    @property
    def get_stok(self):
        return self.__stok
    
    @get_stok.setter
    def get_stok(self, stok_baru):
        self.__stok = stok_baru

    def kurangi_stok(self, jumlah):
        if jumlah > self.__stok:
            print("Stok nutrisi tidak cukup!")
        else:
            self.__stok -= jumlah