class Pompa:

    def __init__(self, banyak_cairan):
        self.bc = banyak_cairan

    def hitung_durasi(self, kebutuhan):
        return kebutuhan / self.bc #banyaknya cairan