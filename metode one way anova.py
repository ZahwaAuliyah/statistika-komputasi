
from scipy import stats  # Library ini digunakan untuk membantu mencari nilai F-tabel dan P-value dalam pengujian ANOVA.

# ==========================================
# ONE-WAY ANOVA
# Analisis Waktu Pelarutan Gula
# ==========================================

alpha = 0.05  # Di sini kita menentukan taraf signifikansi sebesar 0,05 atau 5%. Nilai ini digunakan sebagai batas untuk menentukan apakah hasil pengujian signifikan atau tidak.

# Di sini kita menentukan tiga kelompok yang akan dibandingkan,
# yaitu air dingin, air suhu ruang, dan air hangat.
nama_kelompok = [
    "Air Dingin",
    "Air Suhu Ruang",
    "Air Hangat"
]

kelompok = []  # Variabel ini digunakan untuk menampung seluruh data waktu pelarutan dari ketiga kelompok suhu.

# ==========================================
# 1. INPUT DATA
# ==========================================

print("PROGRAM ONE-WAY ANOVA")
print("Analisis Waktu Pelarutan Gula")
print("=" * 50)

# program meminta pengguna memasukkan data
# waktu pelarutan gula untuk masing-masing kelompok suhu.
for nama in nama_kelompok:
    print(f"\nMasukkan Data {nama}")

    # Program meminta jumlah pengamatan untuk setiap kelompok.
    # Jumlah pengamatan harus minimal 2 agar bisa digunakan dalam perhitungan.
    while True:
        try:
            jumlah = int(input("Jumlah pengamatan: "))

            if jumlah >= 2:
                break
            else:
                print("Jumlah pengamatan minimal 2.")

        # Jika pengguna memasukkan selain bilangan bulat,
        # program akan menampilkan pesan kesalahan.
        except ValueError:
            print("Masukkan jumlah dalam bentuk bilangan bulat.")

    data = []  # Menyiapkan tempat untuk menyimpan waktu pelarutan pada kelompok yang sedang diinput.

    # Setelah jumlah pengamatan dimasukkan,
    # program meminta waktu pelarutan gula satu per satu.
    for i in range(jumlah):
        while True:
            try:
                nilai = float(
                    input(f"Waktu pelarutan ke-{i + 1}: ")
                )

                # Waktu pelarutan harus lebih dari 0.
                # Jika benar, data akan disimpan dan program lanjut ke pengamatan berikutnya.
                if nilai > 0:
                    data.append(nilai)
                    break
                else:
                    print("Waktu harus lebih dari 0.")

            # Jika input bukan angka, program meminta pengguna memasukkan ulang.
            except ValueError:
                print("Masukkan waktu dalam bentuk angka.")

    # Setelah semua data pada satu kelompok selesai dimasukkan,
    # data tersebut disimpan ke dalam variabel kelompok.
    kelompok.append(data)


# ==========================================
# 2. MENGHITUNG RATA-RATA SETIAP KELOMPOK
# ==========================================

print("\n1. RATA-RATA SETIAP KELOMPOK")
print("=" * 50)

# program menghitung jumlah kelompok dan seluruh pengamatan.
# Jumlah kelompok ada tiga, sedangkan jumlah total mengikuti data yang dimasukkan pengguna.
jumlah_kelompok = len(kelompok)
jumlah_total = sum(len(data) for data in kelompok)

rata_rata = []  # Variabel ini digunakan untuk menyimpan hasil rata-rata setiap kelompok.

# program menghitung rata-rata waktu pelarutan
# dari masing-masing kelompok suhu.
# Caranya dengan menjumlahkan seluruh data, kemudian dibagi jumlah pengamatan.
for i in range(jumlah_kelompok):
    mean = sum(kelompok[i]) / len(kelompok[i])
    rata_rata.append(mean)

    # Hasil rata-rata dan jumlah pengamatan ditampilkan agar
    # kita bisa melihat perbandingan waktu pelarutan setiap suhu.
    print(f"{nama_kelompok[i]}:")
    print(f"  Jumlah data = {len(kelompok[i])}")
    print(f"  Rata-rata = {mean:.4f} detik")


# ==========================================
# 3. MENGHITUNG GRAND MEAN
# ==========================================

semua_data = []  # Menyiapkan variabel untuk menggabungkan data dari semua kelompok.

# program menggabungkan seluruh data air dingin,
# air suhu ruang, dan air hangat ke dalam satu daftar.
for data in kelompok:
    semua_data.extend(data)

# Setelah semua data digabungkan, program menghitung rata-rata keseluruhan.
# Hasil ini disebut Grand Mean, yaitu rata-rata dari seluruh pengamatan.
grand_mean = sum(semua_data) / jumlah_total

print("\n2. RATA-RATA KESELURUHAN (GRAND MEAN)")
print("=" * 50)

# Menampilkan jumlah seluruh pengamatan dan hasil Grand Mean.
print(f"Jumlah seluruh data = {jumlah_total}")
print(f"Grand Mean = {grand_mean:.4f} detik")


# ==========================================
# 4. MENGHITUNG SSB
# ==========================================

print("\n3. SUM OF SQUARES BETWEEN (SSB)")
print("=" * 50)

# menghitung SSB atau Sum of Squares Between.
# SSB digunakan untuk melihat seberapa besar perbedaan rata-rata antar kelompok.
# Caranya dengan membandingkan rata-rata setiap kelompok dengan Grand Mean.
#
# Rumus:
# SSB = jumlah dari n setiap kelompok dikali selisih rata-rata kelompok
# dengan Grand Mean yang dikuadratkan.

print("Rumus: SSB = Σ nᵢ (X̄ᵢ - X̄)²")

SSB = 0  # Variabel ini digunakan untuk menampung total hasil perhitungan SSB.

# Perhitungan dilakukan satu per satu untuk setiap kelompok suhu.
for i in range(jumlah_kelompok):
    n = len(kelompok[i])  # Mengambil jumlah pengamatan pada kelompok tersebut.
    selisih = rata_rata[i] - grand_mean  # Menghitung selisih rata-rata kelompok dengan Grand Mean.
    hasil = n * (selisih ** 2)  # Mengalikan jumlah pengamatan dengan selisih yang sudah dikuadratkan.

    SSB += hasil  # Hasil dari setiap kelompok dijumlahkan untuk mendapatkan SSB keseluruhan.

    # program menampilkan proses perhitungan agar
    # kita bisa melihat dari mana nilai SSB diperoleh.
    print(f"\n{nama_kelompok[i]}:")
    print(
        f"  = {n} × ({rata_rata[i]:.4f} - "
        f"{grand_mean:.4f})²"
    )
    print(f"  = {hasil:.4f}")

print(f"\nSSB = {SSB:.4f}")  # Menampilkan hasil akhir SSB dari ketiga kelompok.


# ==========================================
# 5. MENGHITUNG SSW
# ==========================================

print("\n4. SUM OF SQUARES WITHIN (SSW)")
print("=" * 50)

# menghitung SSW atau Sum of Squares Within.
# Berbeda dengan SSB, SSW digunakan untuk melihat perbedaan
# data di dalam masing-masing kelompok.
#
# Caranya dengan mengurangi setiap nilai pengamatan dengan
# rata-rata kelompoknya, kemudian hasilnya dikuadratkan.
#
# Rumus:
# SSW = jumlah seluruh selisih data dengan rata-rata kelompok
# yang masing-masing dikuadratkan.

print("Rumus: SSW = Σ Σ (Xᵢⱼ - X̄ᵢ)²")

SSW = 0  # Variabel ini digunakan untuk menampung total hasil perhitungan SSW.

# Perhitungan dilakukan untuk setiap kelompok suhu.
for i in range(jumlah_kelompok):
    jumlah_ssw = 0  # Menyimpan total SSW dari kelompok yang sedang dihitung.

    # Program mengambil setiap nilai pengamatan,
    # kemudian mengurangi nilai tersebut dengan rata-rata kelompoknya.
    for nilai in kelompok[i]:
        jumlah_ssw += (nilai - rata_rata[i]) ** 2

    SSW += jumlah_ssw  # Menambahkan hasil setiap kelompok ke total SSW.

    # Menampilkan perhitungan satu per satu agar prosesnya bisa diperiksa.
    print(f"\n{nama_kelompok[i]}:")
    print("  Perhitungan:")
    
    for nilai in kelompok[i]:
        print(
            f"  ({nilai:g} - {rata_rata[i]:.4f})² "
            f"= {(nilai - rata_rata[i]) ** 2:.4f}"
        )

    # Menampilkan jumlah SSW dari kelompok yang sedang dihitung.
    print(f"  Jumlah SSW kelompok = {jumlah_ssw:.4f}")

# Setelah semua kelompok selesai dihitung, hasilnya ditampilkan.
print(f"\nSSW = {SSW:.4f}")


# ==========================================
# 6. MENGHITUNG SST
# ==========================================

print("\n5. SUM OF SQUARES TOTAL (SST)")
print("=" * 50)

# Selanjutnya kita menghitung SST atau Sum of Squares Total.
# SST merupakan jumlah keseluruhan variasi data.
# Nilainya didapat dari penjumlahan SSB dan SSW.
# Jadi, variasi antar kelompok ditambah variasi dalam kelompok.

print("Rumus: SST = SSB + SSW")

SST = SSB + SSW  # Menjumlahkan SSB dan SSW untuk mendapatkan SST.

# Menampilkan proses penjumlahan dan hasil akhirnya.
print(f"SST = {SSB:.4f} + {SSW:.4f}")
print(f"SST = {SST:.4f}")


# ==========================================
# 7. MENGHITUNG DERAJAT KEBEBASAN
# ==========================================

print("\n6. DERAJAT KEBEBASAN (DEGREE OF FREEDOM)")
print("=" * 50)

# Setelah mendapatkan nilai variasi, selanjutnya kita menghitung
# derajat kebebasan atau Degree of Freedom.
# Dalam ANOVA, derajat kebebasan dibagi menjadi tiga,
# yaitu antar kelompok, dalam kelompok, dan total.

# Derajat kebebasan antar kelompok diperoleh dari jumlah kelompok dikurangi 1.
df_antara = jumlah_kelompok - 1

# Derajat kebebasan dalam kelompok diperoleh dari jumlah seluruh data dikurangi jumlah kelompok.
df_dalam = jumlah_total - jumlah_kelompok

# Derajat kebebasan total diperoleh dari jumlah seluruh data dikurangi 1.
df_total = jumlah_total - 1

# Menampilkan rumus dan hasil perhitungan setiap derajat kebebasan.
print("df antar kelompok = k - 1")
print(f"                   = {jumlah_kelompok} - 1")
print(f"                   = {df_antara}")

print("\ndf dalam kelompok = N - k")
print(f"                   = {jumlah_total} - {jumlah_kelompok}")
print(f"                   = {df_dalam}")

print("\ndf total = N - 1")
print(f"          = {jumlah_total} - 1")
print(f"          = {df_total}")


# ==========================================
# 8. MENGHITUNG MEAN SQUARE
# ==========================================

print("\n7. MEAN SQUARE")
print("=" * 50)

# Berikutnya kita menghitung Mean Square.
# Mean Square merupakan nilai rata-rata variasi setelah
# dibagi dengan derajat kebebasannya.
#
# MSB diperoleh dari SSB dibagi derajat kebebasan antar kelompok.
MSB = SSB / df_antara

# Sedangkan MSW diperoleh dari SSW dibagi derajat kebebasan dalam kelompok.
MSW = SSW / df_dalam

# Menampilkan proses perhitungan MSB.
print("MSB = SSB / df antar kelompok")
print(f"    = {SSB:.4f} / {df_antara}")
print(f"    = {MSB:.4f}")

# Menampilkan proses perhitungan MSW.
print("\nMSW = SSW / df dalam kelompok")
print(f"    = {SSW:.4f} / {df_dalam}")
print(f"    = {MSW:.4f}")


# ==========================================
# 9. MENGHITUNG F-HITUNG DAN F-TABEL
# ==========================================

print("\n8. PENGUJIAN F")
print("=" * 50)

# Di bagian ini kita mulai melakukan pengujian F.
# F-hitung digunakan untuk membandingkan variasi antar kelompok
# dengan variasi di dalam kelompok.
#
# Caranya adalah dengan membagi MSB dengan MSW.
F_hitung = MSB / MSW

# Selanjutnya program mencari nilai F-tabel menggunakan SciPy.
# stats.f.ppf digunakan untuk mendapatkan nilai batas distribusi F.
# Nilai yang digunakan berasal dari taraf signifikansi dan
# derajat kebebasan antar serta dalam kelompok.
F_tabel = stats.f.ppf(
    1 - alpha,
    df_antara,
    df_dalam
)

# Program juga menghitung P-value.
# P-value digunakan untuk melihat seberapa kuat hasil pengujian
# terhadap hipotesis nol.
# stats.f.sf menghitung peluang pada bagian kanan distribusi F.
p_value = stats.f.sf(
    F_hitung,
    df_antara,
    df_dalam
)

# Setelah semua nilai didapatkan, program menampilkan hasil pengujian.
print("F-hitung = MSB / MSW")
print(f"         = {MSB:.4f} / {MSW:.4f}")
print(f"         = {F_hitung:.4f}")

print(f"\nF-tabel = {F_tabel:.4f}")
print(f"P-value = {p_value:.8e}")
print(f"Taraf signifikansi = {alpha}")


# ==========================================
# 10. TABEL ANOVA
# ==========================================

print("\n9. TABEL ANOVA")
print("=" * 75)

# Di sini program menyusun hasil perhitungan sebelumnya
# ke dalam bentuk tabel ANOVA agar lebih mudah dibaca.
#
# Kolom tabel berisi sumber variasi, SS, derajat kebebasan,
# Mean Square, dan F-hitung.

print(
    f"{'Sumber Variasi':<22}"
    f"{'SS':>12}"
    f"{'df':>8}"
    f"{'MS':>12}"
    f"{'F-hitung':>12}"
)

print("-" * 75)

# Baris pertama menunjukkan hasil perhitungan antar kelompok.
print(
    f"{'Antar Kelompok':<22}"
    f"{SSB:>12.4f}"
    f"{df_antara:>8}"
    f"{MSB:>12.4f}"
    f"{F_hitung:>12.4f}"
)

# Baris kedua menunjukkan hasil perhitungan dalam kelompok.
print(
    f"{'Dalam Kelompok':<22}"
    f"{SSW:>12.4f}"
    f"{df_dalam:>8}"
    f"{MSW:>12.4f}"
    f"{'-':>12}"
)

# Baris terakhir menunjukkan jumlah variasi keseluruhan.
print(
    f"{'Total':<22}"
    f"{SST:>12.4f}"
    f"{df_total:>8}"
)

print("-" * 75)


# ==========================================
# 11. KEPUTUSAN HIPOTESIS
# ==========================================

print("\n10. KEPUTUSAN HIPOTESIS")
print("=" * 50)

# Pada bagian terakhir ini, program menentukan hasil pengujian.
# Sebelumnya kita menggunakan dua hipotesis:
# H0 berarti rata-rata waktu pelarutan dari ketiga kelompok sama.
# H1 berarti minimal ada satu kelompok yang memiliki rata-rata berbeda.

print("H0: Ketiga kelompok memiliki rata-rata yang sama.")
print("H1: Minimal terdapat satu rata-rata yang berbeda.")

# Aturan pengambilan keputusan adalah dengan membandingkan F-hitung
# dengan F-tabel.
# Jika F-hitung lebih besar, maka H0 ditolak.
# Jika F-hitung lebih kecil atau sama, maka H0 tidak ditolak.
print("\nKriteria pengujian:")
print("Jika F-hitung > F-tabel, maka H0 ditolak.")
print("Jika F-hitung <= F-tabel, maka H0 tidak ditolak.")

# Program membandingkan kedua nilai tersebut untuk menentukan keputusan.
if F_hitung > F_tabel:
    print("\nKEPUTUSAN: H0 DITOLAK")
    print("Terdapat perbedaan rata-rata waktu pelarutan")
    print("gula yang signifikan pada ketiga suhu air.")
else:
    print("\nKEPUTUSAN: H0 TIDAK DITOLAK")
    print("Belum terdapat bukti yang cukup untuk")
    print("menyatakan adanya perbedaan rata-rata.")

# Terakhir, program juga memeriksa hasil menggunakan P-value.
# Jika P-value lebih kecil dari 0,05, hasilnya signifikan.
# Jika P-value sama dengan atau lebih besar dari 0,05,
# hasilnya tidak signifikan.
print(f"\nP-value = {p_value:.8e}")

if p_value < alpha:
    print("P-value < 0.05, hasil pengujian signifikan.")
else:
    print("P-value >= 0.05, hasil pengujian tidak signifikan.")

# Program selesai setelah seluruh perhitungan dan keputusan ditampilkan.
print("\nPERHITUNGAN ONE-WAY ANOVA SELESAI")
