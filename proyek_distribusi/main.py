from datetime import date
from entitas import Paket, Pelanggan, Kurir, Pengiriman, Lokasi
from stack import Stack, ubah_status_dengan_catatan, batalkan_perubahan_terakhir
from queue_antrean import Queue, siapkan_kirim, kirim_paket_berikutnya
from bst import BST
from hash_table import HashTable
from graph import Graph

STATUS_MANUAL = ["Diterima", "Dikemas", "Dibatalkan"]   

def hari_ini():
    return date.today().isoformat()

def baca_teks(prompt):
    while True:
        teks = input(prompt).strip()
        if teks:
            return teks
        print("Input tidak boleh kosong.")

def baca_angka(prompt, minimal=None):
    while True:
        try:
            nilai = int(input(prompt).strip())
        except ValueError:
            print("Input tidak valid: masukkan angka bulat.")
            continue
        if minimal is not None and nilai < minimal:
            print(f"Nilai minimal adalah {minimal}.")
            continue
        return nilai

def baca_desimal(prompt):
    while True:
        try:
            nilai = float(input(prompt).strip().replace(",", "."))
        except ValueError:
            print("Input tidak valid: masukkan angka (contoh: 2.5).")
            continue
        if nilai <= 0:
            print("Berat harus lebih dari 0.")
            continue
        return nilai

def jalankan_menu(judul, opsi, label_nol="Kembali"):
    """Tampilkan menu berulang sampai pengguna memilih 0. opsi = [(label, fungsi), ...]"""
    while True:
        print(f"\n=== {judul} ===")
        for nomor, (label, _) in enumerate(opsi, start=1):
            print(f"{nomor}. {label}")
        print(f"0. {label_nol}")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            return
        if pilihan.isdigit() and 1 <= int(pilihan) <= len(opsi):
            opsi[int(pilihan) - 1][1]()
        else:
            print("Pilihan tidak valid.")

class Aplikasi:
    def __init__(self):
        self.daftar_paket = []                  
        self.pohon_paket = BST()                  
        self.tabel_pelanggan = HashTable()         
        self.antrean = Queue()                  
        self.riwayat_undo = Stack()                
        self.daftar_kurir = []
        self.daftar_pengiriman = []
        self.jaringan = Graph(berarah=False, berbobot=True)
        self.id_pengiriman_berikut = 5001
        self.muat_data_simulasi()

    def muat_data_simulasi(self):
        for id_paket, deskripsi, berat, tujuan in (
                (105, "Laptop", 2.5, "Pekanbaru"), (102, "Buku", 1.0, "Dumai"),
                (108, "Sepatu", 1.5, "Siak"), (101, "Kamera", 3.0, "Pekanbaru"),
                (104, "Tas", 1.2, "Bengkalis"), (107, "Meja Lipat", 8.0, "Kampar"),
                (110, "Jam Tangan", 0.5, "Dumai")):
            paket = Paket(id_paket, deskripsi, berat, tujuan, "2026-11-01")
            self.pohon_paket.insert(paket)
            self.daftar_paket.append(paket)
        for id_pelanggan, nama in ((12, "Budi"), (17, "Sari"), (23, "Dewi")):
            self.tabel_pelanggan.insert(
                Pelanggan(id_pelanggan, nama, f"0812-0000-{id_pelanggan:04d}"))
        for id_kurir, nama, wilayah in ((1, "Andi", "Pekanbaru"), (2, "Rudi", "Dumai"),
                                        (3, "Sinta", "Siak")):
            self.daftar_kurir.append(Kurir(id_kurir, nama, wilayah))
        for id_lokasi, nama in ((1, "Pekanbaru"), (2, "Siak"), (3, "Kampar"),
                                (4, "Dumai"), (5, "Bengkalis"), (6, "Rokan Hilir")):
            self.jaringan.tambah_simpul(Lokasi(id_lokasi, nama))
        for asal, tujuan, jarak in ((1, 2, 90), (1, 3, 60), (1, 4, 190),
                                    (2, 5, 120), (4, 5, 80), (4, 6, 150)):
            self.jaringan.tambah_sisi(asal, tujuan, jarak)

    def _ambil_paket(self):
        id_paket = baca_angka("ID Paket: ", minimal=1)
        paket = self.pohon_paket.search(id_paket)       # pencarian lewat BST
        if paket is None:
            print(f"Paket dengan ID {id_paket} tidak ditemukan.")
        return paket

    def tambah_paket(self):
        id_paket = baca_angka("ID Paket (angka)  : ", minimal=1)
        if self.pohon_paket.search(id_paket) is not None:
            print(f"ID Paket {id_paket} sudah terdaftar. Gunakan ID lain.")
            return
        deskripsi = baca_teks("Deskripsi barang  : ")
        berat = baca_desimal("Berat (kg)        : ")
        tujuan = baca_teks("Tujuan            : ")
        paket = Paket(id_paket, deskripsi, berat, tujuan, hari_ini())
        self.pohon_paket.insert(paket)
        self.daftar_paket.append(paket)
        print(f"Paket berhasil ditambahkan: {paket}")

    def cari_paket(self):
        paket = self._ambil_paket()
        if paket is not None:
            paket.tampilkan_info()
            print(f"(BST: ditemukan dalam {self.pohon_paket.langkah_terakhir} langkah)")

    def tampilkan_semua_paket(self):
        if not self.daftar_paket:
            print("Belum ada paket.")
            return
        print(f"Daftar paket (urutan input, {len(self.daftar_paket)} paket):")
        for paket in self.daftar_paket:
            paket.tampilkan_info()

    def tampilkan_paket_terurut(self):
        urutan_id = self.pohon_paket.inorder()
        if not urutan_id:
            print("Belum ada paket.")
            return
        print("Daftar paket terurut berdasarkan ID (inorder BST):")
        for id_paket in urutan_id:
            self.pohon_paket.search(id_paket).tampilkan_info()

    def tampilkan_traversal_bst(self):
        print(f"Preorder : {self.pohon_paket.preorder()}")
        print(f"Inorder  : {self.pohon_paket.inorder()}")
        print(f"Postorder: {self.pohon_paket.postorder()}")
        print("Bentuk tree:")
        self.pohon_paket.tampilkan_tree()
        print(f"Jumlah node: {self.pohon_paket.jumlah} | Tinggi: {self.pohon_paket.tinggi()}")

    def hapus_paket(self):
        paket = self._ambil_paket()
        if paket is None:
            return
        if paket.status not in ("Diterima", "Dibatalkan"):
            print(f"Paket tidak dapat dihapus karena berstatus '{paket.status}'.")
            return
        self.pohon_paket.delete(paket.id_paket)
        self.daftar_paket.remove(paket)
        print(f"{paket} dihapus dari sistem.")

    def menu_paket(self):
        jalankan_menu("KELOLA PAKET (Array/List + BST)", [
            ("Tambah paket", self.tambah_paket),
            ("Cari paket berdasarkan ID (BST)", self.cari_paket),
            ("Tampilkan semua paket (urutan input)", self.tampilkan_semua_paket),
            ("Tampilkan paket terurut berdasarkan ID", self.tampilkan_paket_terurut),
            ("Traversal dan bentuk tree BST", self.tampilkan_traversal_bst),
            ("Hapus paket", self.hapus_paket),
        ])

    def tampilkan_riwayat(self):
        paket = self._ambil_paket()
        if paket is not None:
            print(f"Riwayat {paket}:")
            paket.riwayat_status.tampilkan()

    def cari_status_riwayat(self):
        paket = self._ambil_paket()
        if paket is None:
            return
        status = baca_teks("Status yang dicari: ").capitalize()
        node = paket.riwayat_status.search(status)
        if node is None:
            print(f"Status '{status}' tidak pernah dialami {paket}.")
        else:
            print(f"Status '{status}' tercatat pada tanggal {node.tanggal}.")

    def menu_riwayat(self):
        jalankan_menu("RIWAYAT STATUS PAKET (Linked List)", [
            ("Tampilkan riwayat status paket", self.tampilkan_riwayat),
            ("Cari status dalam riwayat paket", self.cari_status_riwayat),
        ])

    def ubah_status_paket(self):
        paket = self._ambil_paket()
        if paket is None:
            return
        if paket.status not in ("Diterima", "Dikemas"):
            print(f"Status '{paket.status}' tidak dapat diubah manual. "
                  "(Siap Kirim, Dikirim, Tiba diatur lewat menu Antrean Pengiriman.)")
            return
        print("Status yang tersedia: " + ", ".join(STATUS_MANUAL))
        status_baru = baca_teks("Status baru: ").capitalize()
        if status_baru not in STATUS_MANUAL:
            print(f"Status '{status_baru}' tidak valid.")
            return
        if status_baru == paket.status:
            print(f"Paket sudah berstatus '{status_baru}'.")
            return
        status_lama = paket.status
        ubah_status_dengan_catatan(paket, status_baru, self.riwayat_undo, hari_ini())
        print(f"Status {paket} diubah: {status_lama} -> {status_baru}")

    def lihat_perubahan_terakhir(self):
        self.riwayat_undo.tampilkan()

    def undo_perubahan(self):
        batalkan_perubahan_terakhir(self.riwayat_undo)

    def menu_status(self):
        jalankan_menu("UBAH STATUS DAN UNDO (Stack)", [
            ("Ubah status paket", self.ubah_status_paket),
            ("Lihat perubahan terakhir (isi stack)", self.lihat_perubahan_terakhir),
            ("Batalkan perubahan terakhir (undo)", self.undo_perubahan),
        ])

    def masukkan_ke_antrean(self):
        paket = self._ambil_paket()
        if paket is not None and siapkan_kirim(paket, self.antrean, hari_ini()):
            print(f"{paket} masuk antrean (posisi {self.antrean.ukuran()}).")

    def _pilih_kurir(self, tujuan):
        for kurir in self.daftar_kurir:
            if kurir.wilayah_tugas.lower() == tujuan.lower():
                return kurir
        return self.daftar_kurir[0]                 

    def kirim_paket_terdepan(self):
        depan = self.antrean.front()
        if depan is None:
            print("Tidak ada paket dalam antrean.")
            return
        if not self.daftar_kurir:
            print("Belum ada kurir yang tersedia.")
            return
        kurir = self._pilih_kurir(depan.tujuan)
        paket = kirim_paket_berikutnya(self.antrean, hari_ini())
        pengiriman = Pengiriman(self.id_pengiriman_berikut, paket.id_paket,
                                kurir.id_kurir, hari_ini())
        pengiriman.ubah_status("Dalam Perjalanan")
        self.daftar_pengiriman.append(pengiriman)
        self.id_pengiriman_berikut += 1
        print(f"Dibawa oleh kurir {kurir.nama} (wilayah {kurir.wilayah_tugas}).")
        pengiriman.tampilkan_info()

    def lihat_antrean(self):
        self.antrean.tampilkan()
        if not self.antrean.is_empty():
            print(f"Paket terdepan: {self.antrean.front()} | Jumlah antrean: {self.antrean.ukuran()}")

    def tandai_tiba(self):
        paket = self._ambil_paket()
        if paket is None:
            return
        if paket.status != "Dikirim":
            print(f"Paket belum dalam pengiriman (status: {paket.status}).")
            return
        paket.ubah_status("Tiba", hari_ini())
        for pengiriman in self.daftar_pengiriman:
            if pengiriman.id_paket == paket.id_paket:
                pengiriman.ubah_status("Selesai")
                break
        print(f"{paket} telah tiba di tujuan.")

    def menu_antrean(self):
        jalankan_menu("ANTREAN PENGIRIMAN (Queue)", [
            ("Masukkan paket ke antrean", self.masukkan_ke_antrean),
            ("Kirim paket terdepan", self.kirim_paket_terdepan),
            ("Lihat antrean", self.lihat_antrean),
            ("Tandai paket tiba", self.tandai_tiba),
        ])

    def tambah_pelanggan(self):
        ht = self.tabel_pelanggan
        id_pelanggan = baca_angka("ID Pelanggan (angka): ", minimal=1)
        if ht.search(id_pelanggan) is not None:
            print(f"ID Pelanggan {id_pelanggan} sudah terdaftar.")
            return
        nama = baca_teks("Nama                 : ")
        kontak = baca_teks("Kontak (simulasi)    : ")
        slot = ht.fungsi_hash(id_pelanggan)
        if ht.tabel[slot]:
            ids = ", ".join(str(p.id_pelanggan) for p in ht.tabel[slot])
            print(f"COLLISION: slot {slot} sudah berisi ID {ids}, ditangani dengan chaining.")
        ht.insert(Pelanggan(id_pelanggan, nama, kontak))
        print(f"Pelanggan {nama} disimpan. n={ht.jumlah}, m={ht.kapasitas}, "
              f"load factor={ht.load_factor():.2f}")

    def cari_pelanggan(self):
        id_pelanggan = baca_angka("ID Pelanggan: ", minimal=1)
        pelanggan = self.tabel_pelanggan.search(id_pelanggan)
        if pelanggan is None:
            print(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")
        else:
            pelanggan.tampilkan_info()
            print(f"(Hash Table: slot {self.tabel_pelanggan.fungsi_hash(id_pelanggan)}, "
                  f"{self.tabel_pelanggan.langkah_terakhir} langkah dalam rantai)")

    def hapus_pelanggan(self):
        id_pelanggan = baca_angka("ID Pelanggan: ", minimal=1)
        if self.tabel_pelanggan.delete(id_pelanggan):
            print(f"Pelanggan {id_pelanggan} dihapus.")
        else:
            print(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")

    def tampilkan_tabel_hash(self):
        self.tabel_pelanggan.tampilkan()

    def menu_pelanggan(self):
        jalankan_menu("DATA PELANGGAN (Hash Table)", [
            ("Tambah pelanggan", self.tambah_pelanggan),
            ("Cari pelanggan berdasarkan ID", self.cari_pelanggan),
            ("Hapus pelanggan", self.hapus_pelanggan),
            ("Tampilkan isi tabel hash", self.tampilkan_tabel_hash),
        ])

    def _daftar_wilayah(self):
        print("Daftar wilayah: " + ", ".join(
            f"{i}={l.nama_wilayah}" for i, l in self.jaringan.lokasi.items()))

    def _baca_lokasi(self, prompt):
        id_lokasi = baca_angka(prompt, minimal=1)
        if id_lokasi not in self.jaringan.lokasi:
            print(f"Wilayah dengan ID {id_lokasi} tidak ditemukan.")
            return None
        return id_lokasi

    def tampilkan_jaringan(self):
        self.jaringan.tampilkan()

    def traversal_bfs(self):
        self._daftar_wilayah()
        awal = self._baca_lokasi("ID wilayah awal: ")
        if awal is not None:
            print("BFS: " + self.jaringan.nama_urutan(self.jaringan.bfs(awal)))

    def traversal_dfs(self):
        self._daftar_wilayah()
        awal = self._baca_lokasi("ID wilayah awal: ")
        if awal is not None:
            print("DFS: " + self.jaringan.nama_urutan(self.jaringan.dfs(awal)))

    def tambah_wilayah(self):
        id_lokasi = baca_angka("ID wilayah baru: ", minimal=1)
        nama = baca_teks("Nama wilayah    : ")
        if self.jaringan.tambah_simpul(Lokasi(id_lokasi, nama)):
            print(f"Wilayah {nama} ditambahkan.")
        else:
            print(f"ID wilayah {id_lokasi} sudah terdaftar.")

    def tambah_jalur(self):
        self._daftar_wilayah()
        asal = baca_angka("ID wilayah asal  : ", minimal=1)
        tujuan = baca_angka("ID wilayah tujuan: ", minimal=1)
        jarak = baca_angka("Jarak (km)       : ", minimal=1)
        if self.jaringan.tambah_sisi(asal, tujuan, jarak):
            print("Jalur berhasil ditambahkan.")
        else:
            print("Jalur tidak ditambahkan.")

    def menu_jaringan(self):
        jalankan_menu("JARINGAN ANTARWILAYAH (Graph)", [
            ("Tampilkan jaringan (adjacency list)", self.tampilkan_jaringan),
            ("Telusuri dengan BFS", self.traversal_bfs),
            ("Telusuri dengan DFS", self.traversal_dfs),
            ("Tambah wilayah", self.tambah_wilayah),
            ("Tambah jalur antarwilayah", self.tambah_jalur),
        ])

    def tampilkan_kurir(self):
        for kurir in self.daftar_kurir:
            kurir.tampilkan_info()

    def ubah_wilayah_kurir(self):
        id_kurir = baca_angka("ID Kurir: ", minimal=1)
        for kurir in self.daftar_kurir:
            if kurir.id_kurir == id_kurir:
                kurir.ubah_wilayah(baca_teks("Wilayah tugas baru: "))
                kurir.tampilkan_info()
                return
        print(f"Kurir dengan ID {id_kurir} tidak ditemukan.")

    def tampilkan_pengiriman(self):
        if not self.daftar_pengiriman:
            print("Belum ada pengiriman.")
            return
        for pengiriman in self.daftar_pengiriman:
            pengiriman.tampilkan_info()

    def menu_kurir(self):
        jalankan_menu("DATA KURIR DAN PENGIRIMAN", [
            ("Daftar kurir", self.tampilkan_kurir),
            ("Ubah wilayah tugas kurir", self.ubah_wilayah_kurir),
            ("Daftar pengiriman", self.tampilkan_pengiriman),
        ])

    def jalankan(self):
        print("SISTEM MANAJEMEN DISTRIBUSI DAN PENGIRIMAN BARANG")
        print("(seluruh data adalah data simulasi)")
        jalankan_menu("MENU UTAMA", [
            ("Kelola Paket (Array/List + BST)", self.menu_paket),
            ("Riwayat Status Paket (Linked List)", self.menu_riwayat),
            ("Ubah Status dan Undo (Stack)", self.menu_status),
            ("Antrean Pengiriman (Queue)", self.menu_antrean),
            ("Data Pelanggan (Hash Table)", self.menu_pelanggan),
            ("Jaringan Antarwilayah (Graph)", self.menu_jaringan),
            ("Data Kurir dan Pengiriman", self.menu_kurir),
        ], label_nol="Keluar")
        print("Terima kasih.")

if __name__ == "__main__":
    try:
        Aplikasi().jalankan()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")
