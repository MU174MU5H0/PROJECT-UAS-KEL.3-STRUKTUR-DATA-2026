
class NodeAntrean:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.depan = None           
        self.belakang = None        
        self.jumlah = 0

    def enqueue(self, data):
        node_baru = NodeAntrean(data)
        if self.is_empty():
            self.depan = node_baru
            self.belakang = node_baru
        else:
            self.belakang.next = node_baru      
            self.belakang = node_baru
        self.jumlah += 1

    def dequeue(self):
        if self.is_empty():                    
            return None
        data = self.depan.data
        self.depan = self.depan.next            
        if self.depan is None:                  
            self.belakang = None
        self.jumlah -= 1
        return data

    def front(self):
        if self.is_empty():
            return None
        return self.depan.data                  

    def is_empty(self):
        return self.depan is None

    def ukuran(self):
        return self.jumlah

    def tampilkan(self):
        if self.is_empty():
            print("Antrean kosong.")
            return
        bagian = []
        temp = self.depan
        while temp is not None:
            bagian.append(str(temp.data))
            temp = temp.next
        print("Antrean (depan -> belakang): " + " | ".join(bagian))

def siapkan_kirim(paket, antrean, tanggal=None):
    """Masukkan paket ke antrean. Prasyarat: paket sudah berstatus 'Dikemas'."""
    if paket.status != "Dikemas":
        print(f"{paket} belum bisa masuk antrean (status: {paket.status}).")
        return False
    paket.ubah_status("Siap Kirim", tanggal)
    antrean.enqueue(paket)
    return True

def kirim_paket_berikutnya(antrean, tanggal=None):
    """Keluarkan paket terdepan dari antrean lalu ubah statusnya menjadi 'Dikirim'."""
    paket = antrean.dequeue()
    if paket is None:
        print("Tidak ada paket dalam antrean.")
        return None
    paket.ubah_status("Dikirim", tanggal)
    print(f"Dikirim -> {paket}")
    return paket

if __name__ == "__main__":
    from entitas import Paket
    from stack import Stack, ubah_status_dengan_catatan, batalkan_perubahan_terakhir

    p1 = Paket(101, "Laptop", 2.5, "Pekanbaru", "2026-11-01")
    p2 = Paket(102, "Buku", 1.0, "Dumai", "2026-11-01")
    p3 = Paket(103, "Sepatu", 1.5, "Siak", "2026-11-01")
    p4 = Paket(104, "Tas", 1.0, "Bengkalis", "2026-11-01")
    for p in (p1, p2, p3):
        p.ubah_status("Dikemas", "2026-11-02")
    antrean = Queue()

    print("--- Antrean kosong ---")
    print(f"is_empty: {antrean.is_empty()}")
    print(f"dequeue : {antrean.dequeue()}")

    print("\n--- Masuk antrean (enqueue) ---")
    siapkan_kirim(p4, antrean)                  
    siapkan_kirim(p1, antrean, "2026-11-03") 
    siapkan_kirim(p2, antrean, "2026-11-03")    
    siapkan_kirim(p3, antrean, "2026-11-03")  
    antrean.tampilkan()
    print(f"front : {antrean.front()}")
    print(f"ukuran: {antrean.ukuran()}")

    print("\n--- Keluar antrean (dequeue) ---")
    kirim_paket_berikutnya(antrean, "2026-11-04")
    kirim_paket_berikutnya(antrean, "2026-11-04")
    antrean.tampilkan()
    kirim_paket_berikutnya(antrean, "2026-11-04")
    kirim_paket_berikutnya(antrean, "2026-11-04")   
    antrean.tampilkan()

    print("\n--- Riwayat paket 101 ---")
    p1.riwayat_status.tampilkan()

    print("\n--- Undo setelah paket sudah dikirim ---")
    stack = Stack()
    p5 = Paket(105, "Topi", 0.5, "Pekanbaru", "2026-11-01")
    ubah_status_dengan_catatan(p5, "Dikemas", stack, "2026-11-02")   
    siapkan_kirim(p5, antrean, "2026-11-03")                         
    kirim_paket_berikutnya(antrean, "2026-11-04")                    
    batalkan_perubahan_terakhir(stack)
    p5.riwayat_status.tampilkan()
