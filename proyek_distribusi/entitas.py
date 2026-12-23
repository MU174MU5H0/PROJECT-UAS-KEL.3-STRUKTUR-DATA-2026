from datetime import date
from linked_list import RiwayatStatus

STATUS_PAKET = ["Diterima", "Dikemas", "Siap Kirim", "Dikirim", "Tiba", "Dibatalkan"]
STATUS_PENGIRIMAN = ["Diproses", "Dalam Perjalanan", "Selesai"]

class Paket:
    def __init__(self, id_paket, deskripsi, berat, tujuan, tanggal=None):
        self.id_paket = id_paket        
        self.deskripsi = deskripsi
        self.berat = berat             
        self.tujuan = tujuan
        self.status = "Diterima"     
        self.riwayat_status = RiwayatStatus()   
        self.riwayat_status.insert_akhir(self.status, tanggal or date.today().isoformat())

    def ubah_status(self, status_baru, tanggal=None):
        if status_baru not in STATUS_PAKET:
            print(f"Status '{status_baru}' tidak valid.")
            return None
        status_lama = self.status
        self.status = status_baru
        self.riwayat_status.insert_akhir(status_baru, tanggal or date.today().isoformat())
        return status_lama              
    
    def tampilkan_info(self):
        print(f"[Paket] ID: {self.id_paket} | {self.deskripsi} | "
              f"{self.berat} kg | Tujuan: {self.tujuan} | Status: {self.status}")
        
    def __str__(self):
        return f"Paket {self.id_paket} ({self.deskripsi})"

class Pelanggan:
    def __init__(self, id_pelanggan, nama, kontak):
        self.id_pelanggan = id_pelanggan 
        self.nama = nama
        self.kontak = kontak         
        
    def tampilkan_info(self):
        print(f"[Pelanggan] ID: {self.id_pelanggan} | {self.nama} | {self.kontak}")

class Kurir:
    def __init__(self, id_kurir, nama, wilayah_tugas):
        self.id_kurir = id_kurir
        self.nama = nama
        self.wilayah_tugas = wilayah_tugas

    def ubah_wilayah(self, wilayah_baru):
        self.wilayah_tugas = wilayah_baru

    def tampilkan_info(self):
        print(f"[Kurir] ID: {self.id_kurir} | {self.nama} | Wilayah: {self.wilayah_tugas}")

class Pengiriman:
    def __init__(self, id_pengiriman, id_paket, id_kurir, tanggal):
        self.id_pengiriman = id_pengiriman
        self.id_paket = id_paket         
        self.id_kurir = id_kurir       
        self.tanggal = tanggal
        self.status = "Diproses"

    def ubah_status(self, status_baru):
        if status_baru not in STATUS_PENGIRIMAN:
            print(f"Status '{status_baru}' tidak valid.")
            return None
        status_lama = self.status
        self.status = status_baru
        return status_lama
    
    def tampilkan_info(self):
        print(f"[Pengiriman] ID: {self.id_pengiriman} | Paket: {self.id_paket} | "
              f"Kurir: {self.id_kurir} | {self.tanggal} | Status: {self.status}")

class Lokasi:
    def __init__(self, id_lokasi, nama_wilayah):
        self.id_lokasi = id_lokasi
        self.nama_wilayah = nama_wilayah
        
    def tampilkan_info(self):
        print(f"[Lokasi] ID: {self.id_lokasi} | {self.nama_wilayah}")


# ----- Uji coba dengan data simulasi -----
if __name__ == "__main__":
    paket = Paket(101, "Laptop", 2.5, "Pekanbaru", "2026-11-01")
    pelanggan = Pelanggan(12, "Budi", "0812-0000-0001")
    kurir = Kurir(1, "Andi", "Pekanbaru")
    pengiriman = Pengiriman(5001, 101, 1, "2026-11-03")
    lokasi = Lokasi(1, "Pekanbaru")

    print("--- Data awal ---")
    for objek in (paket, pelanggan, kurir, pengiriman, lokasi):
        objek.tampilkan_info()

    print("\n--- Ubah status paket ---")
    lama = paket.ubah_status("Dikemas", "2026-11-02")
    print(f"Status lama: {lama}")
    paket.ubah_status("Dikirim", "2026-11-03")
    paket.tampilkan_info()

    print("\n--- Status tidak valid ---")
    paket.ubah_status("Hilang")

    print("\n--- Riwayat status paket (Linked List) ---")
    paket.riwayat_status.tampilkan()

    print("\n--- Ubah wilayah kurir ---")
    kurir.ubah_wilayah("Dumai")
    kurir.tampilkan_info()
