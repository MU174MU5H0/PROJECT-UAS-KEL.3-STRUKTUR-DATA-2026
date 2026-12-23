
class CatatanPerubahan:
    """Satu catatan: paket mana, status lamanya, dan status barunya."""
    def __init__(self, paket, status_lama, status_baru):
        self.paket = paket
        self.status_lama = status_lama
        self.status_baru = status_baru

    def __str__(self):
        return f"Paket {self.paket.id_paket}: {self.status_lama} -> {self.status_baru}"


class Stack:
    def __init__(self):
        self.data = []              

    def push(self, item):
        self.data.append(item) 

    def pop(self):
        if self.is_empty():         
            return None
        return self.data.pop()     

    def peek(self):
        if self.is_empty():
            return None
        return self.data[-1]        

    def is_empty(self):
        return len(self.data) == 0

    def ukuran(self):
        return len(self.data)

    def tampilkan(self):
        if self.is_empty():
            print("Stack kosong.")
            return
        print("Isi stack (puncak -> dasar):")
        for item in reversed(self.data):
            print(f"  {item}")

def ubah_status_dengan_catatan(paket, status_baru, stack, tanggal=None):
    """Ubah status paket, lalu simpan catatannya ke stack."""
    status_lama = paket.ubah_status(status_baru, tanggal)
    if status_lama is None:         
        return False
    stack.push(CatatanPerubahan(paket, status_lama, status_baru))
    return True

def batalkan_perubahan_terakhir(stack):
    """Batalkan perubahan status yang paling baru (siapa pun paketnya)."""
    catatan = stack.pop()
    if catatan is None:
        print("Tidak ada perubahan yang dapat dibatalkan.")
        return False
    if catatan.paket.status != catatan.status_baru:     
        print(f"Tidak dapat dibatalkan -> status Paket {catatan.paket.id_paket} "
              f"sekarang '{catatan.paket.status}', bukan '{catatan.status_baru}'.")
        return False
    catatan.paket.status = catatan.status_lama                  
    catatan.paket.riwayat_status.delete(catatan.status_baru)    
    print(f"Dibatalkan -> Paket {catatan.paket.id_paket} kembali dari "
          f"'{catatan.status_baru}' ke '{catatan.status_lama}'")
    return True

# ----- Uji coba dengan data simulasi -----
if __name__ == "__main__":
    from entitas import Paket

    p1 = Paket(101, "Laptop", 2.5, "Pekanbaru", "2026-11-01")
    p2 = Paket(102, "Buku", 1.0, "Dumai", "2026-11-01")
    stack = Stack()

    print("--- Stack kosong ---")
    print(f"is_empty: {stack.is_empty()}")
    print(f"pop     : {stack.pop()}")

    print("\n--- Ubah status (push ke stack) ---")
    ubah_status_dengan_catatan(p1, "Dikemas", stack, "2026-11-02")   # urutan 1
    ubah_status_dengan_catatan(p2, "Dikemas", stack, "2026-11-02")   # urutan 2
    ubah_status_dengan_catatan(p1, "Dikirim", stack, "2026-11-03")   # urutan 3
    ubah_status_dengan_catatan(p1, "Hilang", stack)                  # tidak valid
    stack.tampilkan()
    print(f"peek  : {stack.peek()}")
    print(f"ukuran: {stack.ukuran()}")

    print("\n--- Undo 3 kali (pop) ---")
    for _ in range(3):
        batalkan_perubahan_terakhir(stack)

    print("\n--- Kondisi setelah undo ---")
    p1.tampilkan_info()
    p2.tampilkan_info()
    p1.riwayat_status.tampilkan()
    p2.riwayat_status.tampilkan()

    print("\n--- Undo saat stack kosong ---")
    batalkan_perubahan_terakhir(stack)
