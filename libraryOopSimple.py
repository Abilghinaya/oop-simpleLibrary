class Book: #Mom class
    def __init__(self, judul, penulis, status="Tersedia"):
        self.__judul = judul
        self.__penulis = penulis
        self.__status = status #Parameter nya default dengan diinialisasikan dahulu

# Pembuatan get untuk menampilkan encapsulasi
    @property
    def judul(self):
        return self.__judul

    @property
    def penulis(self):
        return self.__penulis
    
    @property
    def status(self):
        return self.__status
    
# Setter buat mengubah nilai status yang default
    @status.setter
    def status(self, value):
        self.__status = value
    

class novel(Book): #Subclass
    def __init__(self, judul, penulis, genre, status= "Tersedia"):
        super().__init__(judul, penulis, status)
        self.__genre = genre

    @property
    def genre(self):
        return self.__genre

# Method
    def pinjam(self):
        print(f"Sedang diproses peminjaman buku 📚 {self.judul} dengan genre {self.genre} karya 👥 {self.penulis}...")

        if self.status == "Tersedia":
            self.status = "Dipinjam"
            print(f"✅ Selamat! Buku {self.judul} berhasil {self.status}...")
        else:
            print(f"❌ Maaf Buku yang anda cari sedang {self.status}...")

class majalah(Book): #Subclass
    def __init__(self, judul, penulis, edisi, status= "Tersedia"):
        super().__init__(judul, penulis, status)
        self.__edisi = edisi

    @property
    def edisi(self):
        return self.__edisi

# Method
    def pinjam(self):
        print(f"Sedang mencari majalah 📚 {self.judul} yang anda cari...")

        if self.status == "Tersedia":
            self.status = "Dipinjam"
            print(f"✅ Selamat! peminjaman majalah {self.judul} dengan edisi 🌈 {self.edisi} karya {self.penulis} berhasil...")
        else:
            print(f"❌ Maaf majalah yang anda cari sedang {self.status}")

read1 = novel("Bumi", "Tereliye", "Fantasy")        
read2 = novel("Rumah", "Js.khairin", "Self Improvement")
read3 = majalah("Bobo", "Kompas gramedia", "Anak sholeh")

# Eksekusi code
read1.pinjam()
read2.pinjam()
read3.pinjam()

# Pembuatan list memudahkan dalam penampilan
gabungan = [read1, read2, read3]

# Bagian penampilan
def menampilkan(daftar):
    print("\n" + "=" * 50)
    print(f"{'DAFTAR KOLEKSI BUKU DI PERPUSTAKAAN NGAWI':^50}")
    print("\n" + "=" * 50)
    print(f"{'No':<4} | {'judul':<15} | {'penulis':<15} | {'status':<10}")
    print("-" * 50)

    for i, buku in enumerate(daftar, 1): 
        print(f"{i:<4} | {buku.judul:<15} | {buku.penulis:<15} | {buku.status:<10}")

    print("-" * 50)

menampilkan(gabungan)
    
