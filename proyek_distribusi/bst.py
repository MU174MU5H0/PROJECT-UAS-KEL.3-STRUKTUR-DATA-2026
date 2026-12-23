class NodeBST:
    def __init__(self, paket):
        self.key = paket.id_paket       
        self.paket = paket              
        self.kiri = None
        self.kanan = None


class BST:
    def __init__(self):
        self.root = None
        self.jumlah = 0
        self.langkah_terakhir = 0      

    def insert(self, paket):
        node_baru = NodeBST(paket)
        if self.root is None:
            self.root = node_baru
            self.jumlah += 1
            return True

        temp = self.root
        while True:
            if paket.id_paket == temp.key:
                return False                    
            elif paket.id_paket < temp.key:
                if temp.kiri is None:
                    temp.kiri = node_baru
                    break
                temp = temp.kiri
            else:
                if temp.kanan is None:
                    temp.kanan = node_baru
                    break
                temp = temp.kanan
        self.jumlah += 1
        return True

    def search(self, key):
        temp = self.root
        self.langkah_terakhir = 0
        while temp is not None:
            self.langkah_terakhir += 1
            if key == temp.key:
                return temp.paket
            elif key < temp.key:
                temp = temp.kiri
            else:
                temp = temp.kanan
        return None

    def delete(self, key):
        if self.search(key) is None:
            return False                        
        self.root = self._hapus(self.root, key)
        self.jumlah -= 1
        return True

    def _hapus(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.kiri = self._hapus(node.kiri, key)
        elif key > node.key:
            node.kanan = self._hapus(node.kanan, key)
        else:
            if node.kiri is None:
                return node.kanan              
            if node.kanan is None:
                return node.kiri
            pengganti = node.kanan
            while pengganti.kiri is not None:
                pengganti = pengganti.kiri
            node.key = pengganti.key
            node.paket = pengganti.paket
            node.kanan = self._hapus(node.kanan, pengganti.key)
        return node

    def preorder(self):                         
        hasil = []
        self._preorder(self.root, hasil)
        return hasil

    def _preorder(self, node, hasil):
        if node is not None:
            hasil.append(node.key)
            self._preorder(node.kiri, hasil)
            self._preorder(node.kanan, hasil)

    def inorder(self):                         
        hasil = []
        self._inorder(self.root, hasil)
        return hasil

    def _inorder(self, node, hasil):
        if node is not None:
            self._inorder(node.kiri, hasil)
            hasil.append(node.key)
            self._inorder(node.kanan, hasil)

    def postorder(self):                        
        hasil = []
        self._postorder(self.root, hasil)
        return hasil

    def _postorder(self, node, hasil):
        if node is not None:
            self._postorder(node.kiri, hasil)
            self._postorder(node.kanan, hasil)
            hasil.append(node.key)

    def tinggi(self):
        return self._tinggi(self.root)

    def _tinggi(self, node):
        if node is None:
            return 0
        return 1 + max(self._tinggi(node.kiri), self._tinggi(node.kanan))

    def tampilkan_tree(self):
        if self.root is None:
            print("Tree kosong.")
            return
        print(self.root.key)
        self._cetak_anak(self.root, "")

    def _cetak_anak(self, node, awalan):
        anak = []
        if node.kiri is not None:
            anak.append(("L", node.kiri))
        if node.kanan is not None:
            anak.append(("R", node.kanan))
        for i, (arah, child) in enumerate(anak):
            terakhir = (i == len(anak) - 1)
            cabang = "└── " if terakhir else "├── "
            print(f"{awalan}{cabang}{arah}: {child.key}")
            self._cetak_anak(child, awalan + ("    " if terakhir else "│   "))


if __name__ == "__main__":
    from entitas import Paket

    def buat(id_paket):
        return Paket(id_paket, f"Barang {id_paket}", 1.0, "Pekanbaru", "2026-11-01")
    DATA_SEIMBANG = (105, 102, 108, 101, 104, 107, 110)

    print("--- Insert (urutan masuk: 105, 102, 108, 101, 104, 107, 110) ---")
    bst = BST()
    for id_paket in DATA_SEIMBANG:
        bst.insert(buat(id_paket))
    bst.tampilkan_tree()
    print(f"Jumlah node: {bst.jumlah} | Tinggi: {bst.tinggi()}")

    print("\n--- Insert key duplikat ---")
    print(f"Insert 104 lagi: {bst.insert(buat(104))}")

    print("\n--- Search ---")
    print(f"Cari 107: {bst.search(107)} (langkah: {bst.langkah_terakhir})")
    print(f"Cari 999: {bst.search(999)} (langkah: {bst.langkah_terakhir})")

    print("\n--- Traversal ---")
    print(f"Preorder : {bst.preorder()}")
    print(f"Inorder  : {bst.inorder()}")
    print(f"Postorder: {bst.postorder()}")

    print("\n--- Delete kasus 1: daun (hapus 101) ---")
    bst.delete(101)
    bst.tampilkan_tree()

    print("\n--- Delete kasus 2: satu anak (hapus 102) ---")
    bst.delete(102)
    bst.tampilkan_tree()

    print("\n--- Delete kasus 3: dua anak (hapus 105, akar) ---")
    bst.delete(105)
    bst.tampilkan_tree()

    print("\n--- Delete key yang tidak ada ---")
    print(f"Hapus 999: {bst.delete(999)}")
    print(f"Jumlah node: {bst.jumlah}")

    print("\n--- Perbandingan: tree seimbang vs skewed (sama-sama 7 data) ---")
    seimbang = BST()
    for id_paket in DATA_SEIMBANG:
        seimbang.insert(buat(id_paket))
    skewed = BST()
    for id_paket in (101, 102, 103, 104, 105, 106, 107):   
        skewed.insert(buat(id_paket))

    print("Bentuk tree skewed:")
    skewed.tampilkan_tree()
    seimbang.search(110)
    print(f"\nSeimbang: tinggi {seimbang.tinggi()}, cari 110 -> {seimbang.langkah_terakhir} langkah")
    skewed.search(107)
    print(f"Skewed  : tinggi {skewed.tinggi()}, cari 107 -> {skewed.langkah_terakhir} langkah")
