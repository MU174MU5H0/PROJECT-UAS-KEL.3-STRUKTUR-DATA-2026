KAPASITAS_AWAL = 5
BATAS_LOAD_FACTOR = 0.75     

class HashTable:
    def __init__(self, kapasitas=KAPASITAS_AWAL):
        self.kapasitas = kapasitas                        
        self.tabel = [[] for _ in range(kapasitas)]     
        self.jumlah = 0                                   
        self.langkah_terakhir = 0                          

    def fungsi_hash(self, key):
        return key % self.kapasitas

    def load_factor(self):
        return self.jumlah / self.kapasitas
    
    def insert(self, pelanggan):
        key = pelanggan.id_pelanggan
        if self.search(key) is not None:
            return False                                    
        self.tabel[self.fungsi_hash(key)].append(pelanggan)
        self.jumlah += 1
        if self.load_factor() > BATAS_LOAD_FACTOR:
            self.resize()
        return True

    def search(self, key):
        self.langkah_terakhir = 0
        for pelanggan in self.tabel[self.fungsi_hash(key)]:
            self.langkah_terakhir += 1
            if pelanggan.id_pelanggan == key:
                return pelanggan
        return None

    def delete(self, key):
        rantai = self.tabel[self.fungsi_hash(key)]
        for i, pelanggan in enumerate(rantai):
            if pelanggan.id_pelanggan == key:
                del rantai[i]
                self.jumlah -= 1
                return True
        return False

    def resize(self):
        lf_lama = self.load_factor()
        kapasitas_lama = self.kapasitas
        semua_data = [p for rantai in self.tabel for p in rantai]

        self.kapasitas = kapasitas_lama * 2
        self.tabel = [[] for _ in range(self.kapasitas)]
        for pelanggan in semua_data:                        
            self.tabel[self.fungsi_hash(pelanggan.id_pelanggan)].append(pelanggan)

        print(f"   RESIZE: load factor {lf_lama:.2f} > {BATAS_LOAD_FACTOR} -> "
              f"kapasitas {kapasitas_lama} menjadi {self.kapasitas} (semua data di-hash ulang)")

    def tampilkan(self):
        print(f"Tabel hash (m={self.kapasitas}, n={self.jumlah}, load factor={self.load_factor():.2f}):")
        for nomor, rantai in enumerate(self.tabel):
            if rantai:
                isi = " -> ".join(f"[{p.id_pelanggan}]" for p in rantai)
                print(f"  Slot {nomor}: {isi}")
        print("  (slot lain kosong)")


# ----- Uji coba dengan data simulasi -----
if __name__ == "__main__":
    from entitas import Pelanggan

    ht = HashTable()        # kapasitas awal 5

    def masukkan(id_pelanggan, nama):
        pel = Pelanggan(id_pelanggan, nama, f"0812-0000-{id_pelanggan:04d}")
        slot = ht.fungsi_hash(id_pelanggan)
        catatan = ""
        if ht.tabel[slot]:
            ids = ", ".join(str(p.id_pelanggan) for p in ht.tabel[slot])
            catatan = f"  <-- COLLISION dengan ID {ids}"
        print(f"Insert ID {id_pelanggan} -> slot {slot} (m={ht.kapasitas}){catatan}")
        ht.insert(pel)
        print(f"   n={ht.jumlah}, m={ht.kapasitas}, load factor={ht.load_factor():.2f}")

    print("--- Insert 3 data (kapasitas awal 5) ---")
    masukkan(12, "Budi")
    masukkan(17, "Sari")
    masukkan(23, "Dewi")
    ht.tampilkan()

    print("\n--- Insert ID 30 (memicu resize) ---")
    masukkan(30, "Agus")
    ht.tampilkan()

    print("\n--- Insert ID 42 dan 47 (collision lagi di kapasitas baru) ---")
    masukkan(42, "Rina")
    masukkan(47, "Toni")
    ht.tampilkan()

    print("\n--- Search ---")
    hasil = ht.search(42)
    print(f"Cari 42 : {hasil.nama} (langkah: {ht.langkah_terakhir})")
    print(f"Cari 999: {ht.search(999)} (langkah: {ht.langkah_terakhir})")

    print("\n--- Insert ID 55 dan 61 (resize kedua) ---")
    masukkan(55, "Maya")
    masukkan(61, "Joko")
    ht.tampilkan()

    print("\n--- ID duplikat dan delete ---")
    print(f"Insert ID 12 lagi: {ht.insert(Pelanggan(12, 'Budi', '0812-0000-0012'))}")
    print(f"Hapus 42 : {ht.delete(42)}")
    print(f"Hapus 999: {ht.delete(999)}")
    ht.tampilkan()
