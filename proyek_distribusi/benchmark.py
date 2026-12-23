import csv
import gc
import io
import os
import platform
import random
import sys
from contextlib import redirect_stdout
from time import perf_counter

from entitas import Paket, Pelanggan
from linked_list import RiwayatStatus
from bst import BST
from hash_table import HashTable

UKURAN_DATA = [100, 1000, 10000]
SEED = 2026

class UjiList:
    nama = "Array/List"

    def baru(self):
        return []

    def item(self, id_):
        return Paket(id_, "Barang", 1.0, "Pekanbaru", "2026-11-01")

    def kunci(self, id_):
        return id_

    def insert(self, s, item):
        s.append(item)

    def cari(self, s, kunci):                      
        for paket in s:
            if paket.id_paket == kunci:
                return paket
        return None

    def hapus(self, s, kunci):                    
        for i, paket in enumerate(s):
            if paket.id_paket == kunci:
                del s[i]
                return True
        return False

class UjiLinkedList:
    nama = "Linked List"

    def baru(self):
        return RiwayatStatus()

    def item(self, id_):
        return str(id_)

    def kunci(self, id_):
        return str(id_)

    def insert(self, s, item):
        s.insert_akhir(item, "2026-11-01")       

    def cari(self, s, kunci):
        return s.search(kunci)

    def hapus(self, s, kunci):
        return s.delete(kunci)

class UjiBST:
    nama = "BST"

    def baru(self):
        return BST()

    def item(self, id_):
        return Paket(id_, "Barang", 1.0, "Pekanbaru", "2026-11-01")

    def kunci(self, id_):
        return id_

    def insert(self, s, item):
        s.insert(item)

    def cari(self, s, kunci):
        return s.search(kunci)

    def hapus(self, s, kunci):
        return s.delete(kunci)

class UjiHashTable:
    nama = "Hash Table"

    def baru(self):
        return HashTable()

    def item(self, id_):
        return Pelanggan(id_, "Nama", "0812-0000-0000")

    def kunci(self, id_):
        return id_

    def insert(self, s, item):
        s.insert(item)

    def cari(self, s, kunci):
        return s.search(kunci)

    def hapus(self, s, kunci):
        return s.delete(kunci)

DAFTAR_UJI = [UjiList(), UjiLinkedList(), UjiBST(), UjiHashTable()]

TEORI = {
    ("Array/List", "Insert"): "O(1)", ("Array/List", "Search"): "O(n)", ("Array/List", "Delete"): "O(n)",
    ("Linked List", "Insert"): "O(n)", ("Linked List", "Search"): "O(n)", ("Linked List", "Delete"): "O(n)",
    ("BST", "Insert"): "O(log n)", ("BST", "Search"): "O(log n)", ("BST", "Delete"): "O(log n)",
    ("Hash Table", "Insert"): "O(1)", ("Hash Table", "Search"): "O(1)", ("Hash Table", "Delete"): "O(1)",
}
PERKIRAAN_RASIO = {"O(1)": "sekitar 1x", "O(log n)": "sekitar 2x", "O(n)": "sekitar 100x"}

def tenang():
    """Sembunyikan print dari struktur data (misalnya pesan RESIZE) selama pengukuran."""
    return redirect_stdout(io.StringIO())

def ukur_insert(uji, items, ulang):
    """Waktu membangun struktur dari kosong dengan n data. Mengembalikan (struktur, detik per insert)."""
    waktu = []
    s = None
    for _ in range(ulang):
        s = uji.baru()
        gc.collect()
        gc.disable()
        awal = perf_counter()
        for item in items:
            uji.insert(s, item)
        waktu.append(perf_counter() - awal)
        gc.enable()
    return s, min(waktu) / len(items)

def ukur_cari(uji, s, kunci_cari, ulang=5):
    """Rata-rata waktu satu pencarian (kunci yang dicari pasti ada)."""
    waktu = []
    for _ in range(ulang):
        gc.collect()
        gc.disable()
        awal = perf_counter()
        for kunci in kunci_cari:
            uji.cari(s, kunci)
        waktu.append(perf_counter() - awal)
        gc.enable()
    return min(waktu) / len(kunci_cari)

def ukur_hapus(uji, items, s_awal, kunci_hapus, ulang):
    """Rata-rata waktu satu penghapusan (10% data dihapus secara acak)."""
    waktu = []
    for putaran in range(ulang):
        if putaran == 0:
            s = s_awal
        else:                                      
            s = uji.baru()
            for item in items:
                uji.insert(s, item)
        gc.collect()
        gc.disable()
        awal = perf_counter()
        for kunci in kunci_hapus:
            uji.hapus(s, kunci)
        waktu.append(perf_counter() - awal)
        gc.enable()
    return min(waktu) / len(kunci_hapus)

def siapkan_data(n):
    ids = random.Random(SEED).sample(range(1, n * 10 + 1), n)
    kunci_cari = random.Random(SEED + 1).sample(ids, min(n, 1000))
    kunci_hapus = random.Random(SEED + 2).sample(ids, max(1, n // 10))
    return ids, kunci_cari, kunci_hapus

def ulang_untuk(n):
    return 7 if n <= 100 else (3 if n <= 1000 else 1)

def label(n):
    return f"{n:,}".replace(",", ".")

def cetak_tabel(judul, operasi, hasil):
    print(f"\n{judul}")
    kepala = f"{'Struktur data':<14}" + "".join(f"{label(n):>12}" for n in UKURAN_DATA)
    print(kepala + f"{'Rasio':>10}  {'Teori':<9} Perkiraan rasio teori")
    print("-" * 88)
    for uji in DAFTAR_UJI:
        nilai = [hasil[(uji.nama, operasi, n)] * 1e6 for n in UKURAN_DATA]
        rasio = nilai[-1] / nilai[0]
        teori = TEORI[(uji.nama, operasi)]
        baris = f"{uji.nama:<14}" + "".join(f"{v:>12.3f}" for v in nilai)
        print(baris + f"{rasio:>9.1f}x  {teori:<9} {PERKIRAAN_RASIO[teori]}")

def simpan_csv(hasil, hasil_skewed):
    with open("hasil_benchmark.csv", "w", newline="", encoding="utf-8") as f:
        tulis = csv.writer(f)
        tulis.writerow(["kelompok", "operasi", "struktur_data", "jumlah_data", "detik_per_operasi"])
        for (nama, operasi, n), detik in hasil.items():
            tulis.writerow(["utama", operasi, nama, n, f"{detik:.9f}"])
        for (nama, operasi, n), detik in hasil_skewed.items():
            tulis.writerow(["bst_seimbang_vs_skewed", operasi, nama, n, f"{detik:.9f}"])
    print("\nData mentah disimpan di hasil_benchmark.csv (satuan detik per operasi).")

def buat_grafik(hasil, hasil_skewed):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib belum terpasang, grafik dilewati. Pasang dengan: pip install matplotlib")
        return

    gaya = {"Array/List": "o-", "Linked List": "s-", "BST": "^-", "Hash Table": "d-"}
    fig, sumbu = plt.subplots(1, 3, figsize=(15, 4.5))
    for ax, operasi in zip(sumbu, ["Insert", "Search", "Delete"]):
        for uji in DAFTAR_UJI:
            y = [hasil[(uji.nama, operasi, n)] * 1e6 for n in UKURAN_DATA]
            ax.plot(UKURAN_DATA, y, gaya[uji.nama], label=uji.nama)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(f"{operasi}")
        ax.set_xlabel("Jumlah data (n)")
        ax.set_ylabel("Waktu rata-rata per operasi (µs)")
        ax.set_xticks(UKURAN_DATA)
        ax.set_xticklabels([label(n) for n in UKURAN_DATA])
        ax.grid(True, which="both", alpha=0.3)
    sumbu[0].legend()
    fig.suptitle("Perbandingan waktu eksekusi struktur data (skala log-log)")
    fig.tight_layout()
    fig.savefig("grafik_benchmark.png", dpi=150)
    plt.close(fig)

    fig, sumbu = plt.subplots(1, 2, figsize=(10, 4.5))
    for ax, operasi in zip(sumbu, ["Insert", "Search"]):
        for kondisi, gaya_garis in (("BST acak (seimbang)", "^-"), ("BST terurut (skewed)", "v--")):
            y = [hasil_skewed[(kondisi, operasi, n)] * 1e6 for n in UKURAN_DATA]
            ax.plot(UKURAN_DATA, y, gaya_garis, label=kondisi)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(f"BST: {operasi}")
        ax.set_xlabel("Jumlah data (n)")
        ax.set_ylabel("Waktu rata-rata per operasi (µs)")
        ax.set_xticks(UKURAN_DATA)
        ax.set_xticklabels([label(n) for n in UKURAN_DATA])
        ax.grid(True, which="both", alpha=0.3)
    sumbu[0].legend()
    fig.suptitle("BST seimbang vs skewed")
    fig.tight_layout()
    fig.savefig("grafik_bst_skewed.png", dpi=150)
    plt.close(fig)
    print("Grafik disimpan: grafik_benchmark.png dan grafik_bst_skewed.png")

def main():
    print("PENGUKURAN WAKTU EKSEKUSI STRUKTUR DATA")
    print(f"Python   : {sys.version.split()[0]}")
    print(f"Sistem   : {platform.platform()}")
    print(f"Mesin    : {platform.machine()} | jumlah CPU: {os.cpu_count()}")
    print("Satuan   : mikrodetik (µs) rata-rata per operasi")
    print("Catatan  : catat spesifikasi perangkat Anda di laporan (BAB V).")

    ids, kunci_cari_id, kunci_hapus_id = siapkan_data(300)
    for uji in DAFTAR_UJI:
        items = [uji.item(i) for i in ids]
        with tenang():
            s, _ = ukur_insert(uji, items, 3)
            ukur_cari(uji, s, [uji.kunci(i) for i in kunci_cari_id], ulang=2)
            ukur_hapus(uji, items, s, [uji.kunci(i) for i in kunci_hapus_id], 2)

    hasil = {}
    for n in UKURAN_DATA:
        print(f"\nMengukur struktur data utama, n = {label(n)} ...")
        ids, kunci_cari_id, kunci_hapus_id = siapkan_data(n)
        ulang = ulang_untuk(n)
        for uji in DAFTAR_UJI:
            items = [uji.item(i) for i in ids]
            kunci_cari = [uji.kunci(i) for i in kunci_cari_id]
            kunci_hapus = [uji.kunci(i) for i in kunci_hapus_id]
            with tenang():
                s, t_insert = ukur_insert(uji, items, ulang)
                t_cari = ukur_cari(uji, s, kunci_cari)
                t_hapus = ukur_hapus(uji, items, s, kunci_hapus, ulang)
            hasil[(uji.nama, "Insert", n)] = t_insert
            hasil[(uji.nama, "Search", n)] = t_cari
            hasil[(uji.nama, "Delete", n)] = t_hapus

    hasil_skewed = {}
    uji_bst = UjiBST()
    for n in UKURAN_DATA:
        print(f"\nMengukur BST seimbang vs skewed, n = {label(n)} ...")
        ids, kunci_cari_id, _ = siapkan_data(n)
        for kondisi, urutan in (("BST acak (seimbang)", ids), ("BST terurut (skewed)", sorted(ids))):
            items = [uji_bst.item(i) for i in urutan]
            with tenang():
                s, t_insert = ukur_insert(uji_bst, items, 1)
                t_cari = ukur_cari(uji_bst, s, kunci_cari_id, ulang=3)
            hasil_skewed[(kondisi, "Insert", n)] = t_insert
            hasil_skewed[(kondisi, "Search", n)] = t_cari

    print("\n" + "=" * 88)
    print("HASIL: rata-rata waktu per operasi (µs). Rasio = waktu n=10.000 dibagi waktu n=100.")
    print("=" * 88)
    cetak_tabel("INSERT (membangun struktur dari kosong, dirata-rata per insert)", "Insert", hasil)
    cetak_tabel("SEARCH (kunci yang dicari pasti ada, dipilih acak)", "Search", hasil)
    cetak_tabel("DELETE (10% data dihapus acak)", "Delete", hasil)

    print("\nBST SEIMBANG vs SKEWED (µs per operasi)")
    print(f"{'Kondisi':<22}{'Operasi':<9}" + "".join(f"{label(n):>12}" for n in UKURAN_DATA))
    print("-" * 70)
    for operasi in ("Insert", "Search"):
        for kondisi in ("BST acak (seimbang)", "BST terurut (skewed)"):
            nilai = [hasil_skewed[(kondisi, operasi, n)] * 1e6 for n in UKURAN_DATA]
            print(f"{kondisi:<22}{operasi:<9}" + "".join(f"{v:>12.3f}" for v in nilai))

    simpan_csv(hasil, hasil_skewed)
    buat_grafik(hasil, hasil_skewed)


if __name__ == "__main__":
    main()
