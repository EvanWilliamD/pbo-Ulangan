class Reservasi:
    def __init__(self, Nama, Nomor_Booking, Tipe_Lapangan, Durasi):
        self.nama = Nama
        self.nomor_booking = Nomor_Booking
        self.tipe_lapangan = Tipe_Lapangan
        self.durasi = Durasi

    def to_list(self):
        return [self.nama, self.nomor_booking, self.tipe_lapangan, self.durasi]

    def __str__(self):
        return f"{self.nama} - No. Booking: {self.nomor_booking} ({self.tipe_lapangan}, {self.durasi} jam)"