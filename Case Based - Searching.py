import random
import math

# =============================================================================
# Parameter Konfigurasi Algoritma Genetika
# =============================================================================

# Jumlah individu dalam satu generasi agar output mudah dipantau
ukuranPopulasi = 10

# Total panjang bit (10 bit mewakili x1, 10 bit mewakili x2)
panjangKromosom = 20

# Batas maksimal pengulangan siklus evolusi
maksimalGenerasi = 20

# Peluang 80% individu untuk bertukar informasi genetik (crossover)
probabilitasCrossover = 0.8

# Peluang 10% setiap bit untuk berubah (menjaga variasi solusi)
probabilitasMutasi = 0.1

def buatKromosomBaru():
    """
    Inisialisasi Individu
    Penjelasan: Membuat daftar bit berisi angka 0 atau 1 secara acak.
    """
    # Mengembalikan list biner acak sepanjang panjangKromosom
    return [random.randint(0, 1) for _ in range(panjangKromosom)]

# =============================================================================
# Prosedur Dekode (Konversi Biner ke Angka Nyata)
# =============================================================================
def dekodeBinerKeAngkaRiil(kromosom):
    """
    Dekode Kromosom
    Penjelasan: Memecah kromosom biner menjadi nilai x1 dan x2 dalam bentuk angka riil.
    """
    # Mencari indeks tengah untuk membagi bit kromosom menjadi dua bagian
    titikTengah = len(kromosom) // 2
    
    # Mengambil setengah bagian awal untuk variabel x1
    bagianBinerX1 = kromosom[:titikTengah]
    
    # Mengambil setengah bagian akhir untuk variabel x2
    bagianBinerX2 = kromosom[titikTengah:]
    
    def konversiListBinerKeDesimal(daftarBiner, batasBawah=-5, batasAtas=5):
        """
        Mengonversi deret biner ke angka desimal dalam rentang [-5, 5].
        """
        # Variabel untuk menampung hasil konversi biner ke desimal
        nilaiDesimalMentah = 0
        
        # Melakukan iterasi pada setiap bit dalam daftar biner
        for bit in daftarBiner:
            # Operasi bitwise untuk menggeser dan menambahkan bit ke nilai desimal
            nilaiDesimalMentah = (nilaiDesimalMentah << 1) | bit
            
        # Menghitung nilai maksimum yang bisa dicapai oleh jumlah bit tersebut
        totalKombinasiBiner = (2**len(daftarBiner)) - 1
        
        # Rumus pemetaan biner ke rentang angka nyata (Normalisasi)
        return batasBawah + nilaiDesimalMentah * (batasAtas - batasBawah) / totalKombinasiBiner

    # Mendapatkan nilai riil x1 dari bagian biner pertama
    nilaiX1 = konversiListBinerKeDesimal(bagianBinerX1)
    
    # Mendapatkan nilai riil x2 dari bagian biner kedua
    nilaiX2 = konversiListBinerKeDesimal(bagianBinerX2)
    
    # Mengembalikan kedua nilai numerik tersebut
    return nilaiX1, nilaiX2

# =============================================================================
# Evaluasi Kualitas (FITNESS)
# =============================================================================
def hitungNilaiFitness(kromosom):
    """
    Perhitungan Fitness
    Penjelasan: Menghitung seberapa baik solusi ini (semakin besar semakin baik).
    """
    # Mendapatkan nilai riil x1 dan x2 melalui proses dekode
    nilaiX1, nilaiX2 = dekodeBinerKeAngkaRiil(kromosom)
    
    # Menghitung target fungsi objektif: f(x1, x2) = x1^2 + x2^2
    nilaiFungsiObjektif = (nilaiX1**2) + (nilaiX2**2)
    
    # Karena mencari minimum, gunakan pembagian agar nilai kecil menjadi fitness besar
    # Ditambahkan 0.0001 untuk menghindari error pembagian dengan angka nol
    return 1 / (nilaiFungsiObjektif + 0.0001)

# =============================================================================
# Operator Genetika (Seleksi, Crossover, Mutasi)
# =============================================================================
def seleksiOrangTua(populasi, daftarNilaiFitness):
    """
    Seleksi Roulette Wheel
    Penjelasan: Memilih individu secara acak namun proporsional dengan fitness-nya.
    """
    # Menghitung total nilai fitness dari seluruh populasi saat ini
    totalSeluruhFitness = sum(daftarNilaiFitness)
    
    # Menghasilkan angka acak antara 0 hingga total fitness
    titikPilihanAcak = random.uniform(0, totalSeluruhFitness)
    
    # Variabel pembantu untuk menjumlahkan fitness secara bertahap
    akumulasiFitnessSaatIni = 0
    
    # Iterasi untuk menentukan individu mana yang terpilih
    for indeks, fitnessIndividu in enumerate(daftarNilaiFitness):
        # Menambahkan fitness individu ke variabel akumulasi
        akumulasiFitnessSaatIni += fitnessIndividu
        
        # Jika akumulasi telah melewati angka acak, pilih individu tersebut
        if akumulasiFitnessSaatIni > titikPilihanAcak:
            # Mengembalikan kromosom individu terpilih sebagai orang tua
            return populasi[indeks]
            
    # Mengembalikan individu pertama jika terjadi anomali (fallback)
    return populasi[0]

def prosesPerkawinanSilang(orangTua1, orangTua2):
    """
    Crossover (Titik Tunggal)
    Penjelasan: Menggabungkan genetik dari dua orang tua untuk membuat keturunan.
    """
    # Mengecek apakah angka acak masuk ke dalam peluang probabilitas crossover
    if random.random() < probabilitasCrossover:
        # Menentukan lokasi pemotongan bit secara acak (minimal di indeks ke-1)
        titikPotong = random.randint(1, panjangKromosom - 1)
        
        # Membuat anak pertama: mengambil bagian kepala Ortu 1 dan ekor Ortu 2
        anak1 = orangTua1[:titikPotong] + orangTua2[titikPotong:]
        
        # Membuat anak kedua: mengambil bagian kepala Ortu 2 dan ekor Ortu 1
        anak2 = orangTua2[:titikPotong] + orangTua1[titikPotong:]
        
        # Mengembalikan list berisi dua anak baru
        return anak1, anak2
        
    # Jika tidak terjadi crossover, anak akan identik dengan orang tuanya
    return orangTua1[:], orangTua2[:]

def prosesMutasiGen(kromosom):
    """
    Mutasi
    Penjelasan: Melakukan perubahan bit acak pada individu untuk variasi.
    """
    # Melakukan iterasi pada setiap bit di dalam kromosom
    for indeks in range(panjangKromosom):
        # Mengecek apakah bit pada indeks ini akan mengalami mutasi
        if random.random() < probabilitasMutasi:
            # Melakukan flip bit: mengubah 0 menjadi 1, atau 1 menjadi 0
            kromosom[indeks] = 1 - kromosom[indeks]
            
    # Mengembalikan kromosom yang sudah melalui proses mutasi
    return kromosom

# =============================================================================
# Main Program
# =============================================================================
def AlgoritmaGenetika():
    """
    Main Method
    Penjelasan: Mengoordinasikan seluruh tahapan GA dari awal hingga akhir.
    """
    # Menciptakan populasi awal berisi kromosom biner acak
    populasiSaatIni = [buatKromosomBaru() for _ in range(ukuranPopulasi)]
    
    # Variabel untuk menyimpan data kromosom terbaik sepanjang masa (global best)
    kromosomTerbaikGlobal = None
    fitnessTerbaikGlobal = -1
    generasiDitemukan = 0
    individuDitemukan = 0
    
    # Memulai iterasi generasi sesuai jumlah maksimalGenerasi
    for generasiKe in range(maksimalGenerasi):
        # Mencetak informasi generasi ke layar
        print(f"\n--- GENERASI KE-{generasiKe} ---")
        
        # List kosong untuk menampung skor fitness semua individu di generasi ini
        daftarFitness = []
        
        # Iterasi untuk mengevaluasi setiap individu dalam populasi
        for i, individu in enumerate(populasiSaatIni):
            # Menghitung skor fitness individu saat ini
            skorFitness = hitungNilaiFitness(individu)
            
            # Memasukkan skor tersebut ke dalam daftar fitness
            daftarFitness.append(skorFitness)
            
            # Mendekode bit biner ke angka riil hanya untuk tampilan output
            x1, x2 = dekodeBinerKeAngkaRiil(individu)
            
            # Mencetak data lengkap setiap individu agar proses evolusi bisa diamati
            print(f"Individu {i+1}: {individu}")
            print(f"  > x1: {x1:.4f}, x2: {x2:.4f} | Fitness: {skorFitness:.4f}")
            
            # Cek apakah individu ini lebih baik dari yang pernah ditemukan sebelumnya
            if skorFitness > fitnessTerbaikGlobal:
                fitnessTerbaikGlobal = skorFitness
                kromosomTerbaikGlobal = individu[:]
                generasiDitemukan = generasiKe
                individuDitemukan = i + 1
        
        # List kosong untuk menampung populasi generasi berikutnya
        populasiBaru = []
        
        # Elitisme (Menyimpan individu terbaik dari generasi ini)
        indeksTerbaikGenerasiIni = daftarFitness.index(max(daftarFitness))
        populasiBaru.append(populasiSaatIni[indeksTerbaikGenerasiIni])
        
        # Melakukan reproduksi hingga ukuran populasi kembali penuh
        while len(populasiBaru) < ukuranPopulasi:
            ayah = seleksiOrangTua(populasiSaatIni, daftarFitness)
            ibu = seleksiOrangTua(populasiSaatIni, daftarFitness)
            anak1, anak2 = prosesPerkawinanSilang(ayah, ibu)
            
            populasiBaru.append(prosesMutasiGen(anak1))
            if len(populasiBaru) < ukuranPopulasi:
                populasiBaru.append(prosesMutasiGen(anak2))
        
        # Mengganti seluruh populasi lama dengan populasi baru
        populasiSaatIni = populasiBaru

    # Menampilkan solusi terbaik setelah seluruh generasi selesai
    finalX1, finalX2 = dekodeBinerKeAngkaRiil(kromosomTerbaikGlobal)
    
    print("" + "="*45)
    print("SOLUSI TERBAIK YANG DITEMUKAN")
    print(f"Ditemukan pada Generasi : {generasiDitemukan}")
    print(f"Ditemukan pada Individu : {individuDitemukan}")
    print(f"Kromosom                : {kromosomTerbaikGlobal}")
    print(f"Nilai x1                : {finalX1}")
    print(f"Nilai x2                : {finalX2}")
    print(f"Fitness Terakhir        : {fitnessTerbaikGlobal}")
    print("="*45)

if __name__ == "__main__":
    AlgoritmaGenetika()