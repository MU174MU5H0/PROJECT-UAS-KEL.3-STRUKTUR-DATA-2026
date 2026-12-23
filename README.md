# Sistem Manajemen Distribusi dan Pengiriman Barang

Proyek akhir mata kuliah Struktur Data berupa aplikasi CLI berbasis Python
untuk mengelola paket, pelanggan, kurir, antrean pengiriman, dan jaringan
antarwilayah. Seluruh data adalah data simulasi.

## Struktur Data yang Digunakan
| Struktur data | Digunakan untuk |
|---|---|
| Array/List | Daftar paket sesuai urutan input |
| Linked List | Riwayat status paket |
| Stack | Undo perubahan status |
| Queue | Antrean pengiriman |
| Binary Search Tree | Pencarian paket berdasarkan ID |
| Hash Table (chaining) | Pencarian pelanggan berdasarkan ID |
| Graph (BFS, DFS) | Jaringan antarwilayah |

## Struktur File
- `main.py`: menu utama dan integrasi
- `entitas.py`: kelas Paket, Pelanggan, Kurir, Pengiriman, Lokasi
- `linked_list.py`, `stack.py`, `queue_antrean.py`
- `bst.py`, `hash_table.py`, `graph.py`
- `benchmark.py`: pengukuran waktu eksekusi

## Cara Menjalankan
Butuh Python 3.8 atau lebih baru.

```
python main.py
python benchmark.py
```

Grafik benchmark memerlukan matplotlib: `pip install matplotlib`

## Alur Status Paket
Diterima → Dikemas → Siap Kirim → Dikirim → Tiba
(paket berstatus Diterima atau Dikemas dapat dibatalkan)

## Anggota Kelompok 3 (Kelas 3F)
- Muhammad Naji Mustafa Holik (12550112304)
- Reski Yasin Fernando (12550112312)
