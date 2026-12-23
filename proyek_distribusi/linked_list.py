class NodeRiwayat:
    def __init__(self, status, tanggal):
        self.status = status
        self.tanggal = tanggal
        self.next = None            

class RiwayatStatus:
    def __init__(self):
        self.head = None            
        self.ukuran = 0             

    def insert_akhir(self, status, tanggal):
        node_baru = NodeRiwayat(status, tanggal)
        if self.head is None:
            self.head = node_baru
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = node_baru
        self.ukuran += 1

    def search(self, status):
        temp = self.head
        while temp is not None:
            if temp.status == status:
                return temp
            temp = temp.next
        return None

    def delete(self, status):
        temp = self.head
        sebelumnya = None

        while temp is not None and temp.status != status:
            sebelumnya = temp
            temp = temp.next

        if temp is None:
            return False                 

        if sebelumnya is None:
            self.head = temp.next           
        else:
            sebelumnya.next = temp.next     
        self.ukuran -= 1
        return True

    def tampilkan(self):
        if self.head is None:
            print("Riwayat kosong.")
            return
        bagian = []
        temp = self.head
        while temp is not None:
            bagian.append(f"{temp.status} ({temp.tanggal})")
            temp = temp.next
        print(" -> ".join(bagian) + " -> None")


# ----- Uji coba dengan data simulasi -----
if __name__ == "__main__":
    riwayat = RiwayatStatus()
    riwayat.insert_akhir("Diterima", "2026-11-01")
    riwayat.insert_akhir("Dikemas", "2026-11-02")
    riwayat.insert_akhir("Dikirim", "2026-11-03")
    riwayat.insert_akhir("Tiba", "2026-11-05")

    print("--- Traversal ---")
    riwayat.tampilkan()
    print(f"Jumlah node: {riwayat.ukuran}")

    print("\n--- Search ---")
    hasil = riwayat.search("Dikirim")
    print(f"Cari 'Dikirim': ketemu, tanggal {hasil.tanggal}")
    print(f"Cari 'Hilang' : {riwayat.search('Hilang')}")

    print("\n--- Delete (node tengah) ---")
    print(f"Hapus 'Dikirim': {riwayat.delete('Dikirim')}")
    riwayat.tampilkan()

    print("\n--- Delete (node pertama) ---")
    print(f"Hapus 'Diterima': {riwayat.delete('Diterima')}")
    riwayat.tampilkan()

    print("\n--- Delete (tidak ditemukan) ---")
    print(f"Hapus 'Hilang': {riwayat.delete('Hilang')}")
    print(f"Jumlah node: {riwayat.ukuran}")
