from queue_antrean import Queue     

class Graph:
    def __init__(self, berarah=False, berbobot=True):
        self.berarah = berarah
        self.berbobot = berbobot
        self.lokasi = {}            
        self.adjacency = {}         

    def nama(self, id_lokasi):
        return self.lokasi[id_lokasi].nama_wilayah
    
    def tambah_simpul(self, lokasi):
        if lokasi.id_lokasi in self.lokasi:
            return False                             
        self.lokasi[lokasi.id_lokasi] = lokasi
        self.adjacency[lokasi.id_lokasi] = []
        return True

    def tambah_sisi(self, asal, tujuan, bobot=None):
        if asal not in self.lokasi or tujuan not in self.lokasi:
            print(f"Sisi {asal}-{tujuan} ditolak: simpul belum terdaftar.")
            return False
        if asal == tujuan:
            return False                                
        if any(t == tujuan for t, _ in self.adjacency[asal]):
            return False                              
        if self.berbobot and bobot is None:
            print(f"Sisi {asal}-{tujuan} ditolak: graph berbobot membutuhkan bobot.")
            return False
        if not self.berbobot:
            bobot = None                             
        self.adjacency[asal].append((tujuan, bobot))
        if not self.berarah:                            
            self.adjacency[tujuan].append((asal, bobot))
        return True

    def jumlah_sisi(self):
        total = sum(len(tetangga) for tetangga in self.adjacency.values())
        return total if self.berarah else total // 2    

    def bfs(self, awal):
        if awal not in self.lokasi:
            print(f"Simpul awal {awal} tidak ditemukan.")
            return []
        dikunjungi = {awal}
        urutan = []
        antrean = Queue()
        antrean.enqueue(awal)
        while not antrean.is_empty():
            sekarang = antrean.dequeue()
            urutan.append(sekarang)
            for tetangga, _ in self.adjacency[sekarang]:
                if tetangga not in dikunjungi:
                    dikunjungi.add(tetangga)            
                    antrean.enqueue(tetangga)
        return urutan

    def dfs(self, awal):
        if awal not in self.lokasi:
            print(f"Simpul awal {awal} tidak ditemukan.")
            return []
        urutan = []
        self._dfs(awal, set(), urutan)
        return urutan

    def _dfs(self, simpul, dikunjungi, urutan):
        dikunjungi.add(simpul)
        urutan.append(simpul)
        for tetangga, _ in self.adjacency[simpul]:
            if tetangga not in dikunjungi:
                self._dfs(tetangga, dikunjungi, urutan)

    def tampilkan(self):
        jenis = ("berarah" if self.berarah else "tidak berarah") + ", " + \
                ("berbobot" if self.berbobot else "tidak berbobot")
        print(f"Graph ({jenis}) | {len(self.lokasi)} simpul, {self.jumlah_sisi()} sisi")
        for id_lokasi, tetangga in self.adjacency.items():
            if tetangga:
                daftar = ", ".join(
                    self.nama(t) + (f" ({b} km)" if b is not None else "") for t, b in tetangga)
            else:
                daftar = "(tidak ada)"
            print(f"  {self.nama(id_lokasi)} -> {daftar}")

    def nama_urutan(self, urutan):
        return " -> ".join(self.nama(i) for i in urutan)


# ----- Uji coba dengan data simulasi -----
if __name__ == "__main__":
    from entitas import Lokasi

    g = Graph(berarah=False, berbobot=True)
    for id_lokasi, nama in ((1, "Pekanbaru"), (2, "Siak"), (3, "Kampar"),
                            (4, "Dumai"), (5, "Bengkalis"), (6, "Rokan Hilir")):
        g.tambah_simpul(Lokasi(id_lokasi, nama))

    g.tambah_sisi(1, 2, 90)     # Pekanbaru - Siak
    g.tambah_sisi(1, 3, 60)     # Pekanbaru - Kampar
    g.tambah_sisi(1, 4, 190)    # Pekanbaru - Dumai
    g.tambah_sisi(2, 5, 120)    # Siak - Bengkalis
    g.tambah_sisi(4, 5, 80)     # Dumai - Bengkalis
    g.tambah_sisi(4, 6, 150)    # Dumai - Rokan Hilir

    print("--- Graph utama (adjacency list) ---")
    g.tampilkan()

    print("\n--- Penanganan input tidak valid ---")
    print(f"Sisi ke simpul 99   : {g.tambah_sisi(1, 99, 10)}")
    print(f"Sisi tanpa bobot    : {g.tambah_sisi(3, 5)}")
    print(f"Sisi sudah ada      : {g.tambah_sisi(1, 2, 90)}")
    print(f"BFS dari simpul 99  : {g.bfs(99)}")

    print("\n--- Traversal dari simpul awal: Pekanbaru ---")
    print(f"BFS: {g.nama_urutan(g.bfs(1))}")
    print(f"DFS: {g.nama_urutan(g.dfs(1))}")

    print("\n--- Variasi jenis graph (3 simpul; sisi: Pekanbaru-Siak 90, Siak-Dumai 120) ---")
    for berarah, berbobot in ((False, True), (True, True), (False, False), (True, False)):
        v = Graph(berarah, berbobot)
        for id_lokasi, nama in ((1, "Pekanbaru"), (2, "Siak"), (4, "Dumai")):
            v.tambah_simpul(Lokasi(id_lokasi, nama))
        v.tambah_sisi(1, 2, 90)
        v.tambah_sisi(2, 4, 120)
        v.tampilkan()
        print(f"  BFS dari Dumai: {v.nama_urutan(v.bfs(4))}")
        print()
