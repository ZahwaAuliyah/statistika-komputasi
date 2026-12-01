
import math  # Library untuk menghitung akar kuadrat pada rumus Pearson.

# ==========================================================
# ANALISIS KORELASI PEARSON
# Hubungan Durasi Penggunaan HP dengan Sisa Baterai
# ==========================================================

# ==========================================================
# 1. INPUT DATA
# ==========================================================
# Fungsi ini digunakan untuk memasukkan data penelitian secara manual.
# Variabel X adalah durasi penggunaan HP dalam jam.
# Variabel Y adalah persentase sisa baterai dalam persen.
def input_data():
    # Menyiapkan dua list kosong untuk menyimpan pasangan data X dan Y.
    X = []
    Y = []

    print("=== INPUT DATA PENGGUNAAN HP ===")

    # Meminta jumlah pasangan data yang akan digunakan dalam analisis.
    while True:
        try:
            n = int(input("Masukkan jumlah data: "))

            # Jumlah data minimal 2 agar hubungan X dan Y dapat dihitung.
            if n >= 2:
                break
            else:
                print("Jumlah data minimal 2!")

        except ValueError:
            print("Input harus berupa bilangan bulat!")

    # Meminta pasangan data sebanyak jumlah yang sudah ditentukan pengguna.
    for i in range(n):
        print(f"\nData ke-{i + 1}")

        # Memasukkan X, yaitu durasi penggunaan HP dalam jam. Nilainya tidak boleh negatif.
        while True:
            try:
                x = float(input("Durasi penggunaan HP (jam): "))

                if x >= 0:
                    break
                else:
                    print("Durasi tidak boleh negatif!")

            except ValueError:
                print("Input harus berupa angka!")

        # Memasukkan Y, yaitu persentase sisa baterai. Nilainya harus 0 sampai 100 persen.
        while True:
            try:
                y = float(input("Sisa baterai (%): "))

                # Persentase baterai harus berada antara 0 sampai 100
                if 0 <= y <= 100:
                    break
                else:
                    print("Persentase baterai harus 0 sampai 100!")

            except ValueError:
                print("Input harus berupa angka!")

        # Menyimpan X dan Y yang valid ke list masing-masing agar tetap berpasangan.
        X.append(x)
        Y.append(y)

    return X, Y


# ==========================================================
# 2. MENGHITUNG KORELASI PEARSON
# ==========================================================
# Fungsi ini digunakan untuk menghitung koefisien korelasi Pearson (r).
# Nilai r menunjukkan arah dan kekuatan hubungan linear antara X dan Y.
# Perhitungan menggunakan jumlah X, Y, X kuadrat, Y kuadrat, dan XY.
def hitung_pearson(X, Y):
    # Mengambil banyaknya pasangan data yang dimasukkan pengguna.
    n = len(X)

    # Menyiapkan penampung total komponen yang dibutuhkan dalam rumus Pearson.
    jumlah_x = 0
    jumlah_y = 0
    jumlah_x2 = 0
    jumlah_y2 = 0
    jumlah_xy = 0

    # Menjumlahkan X, Y, X kuadrat, Y kuadrat, serta hasil perkalian setiap pasangan X dan Y.
    for i in range(n):
        jumlah_x += X[i]          # Menambahkan nilai X ke total X.
        jumlah_y += Y[i]          # Menambahkan nilai Y ke total Y.
        jumlah_x2 += X[i] ** 2    # Menambahkan kuadrat X ke total X kuadrat.
        jumlah_y2 += Y[i] ** 2    # Menambahkan kuadrat Y ke total Y kuadrat.
        jumlah_xy += X[i] * Y[i]  # Menambahkan hasil perkalian X dan Y ke total XY.

    # Menghitung pembilang: n dikali jumlah XY dikurangi jumlah X dikali jumlah Y.
    pembilang = (n * jumlah_xy) - (jumlah_x * jumlah_y)

    # Menghitung dua bagian penyebut yang menunjukkan variasi nilai X dan variasi nilai Y.
    bagian_x = (n * jumlah_x2) - (jumlah_x ** 2)
    bagian_y = (n * jumlah_y2) - (jumlah_y ** 2)

    # Jika salah satu bagian penyebut nol atau negatif, korelasi tidak dapat dihitung.
    if bagian_x <= 0 or bagian_y <= 0:
        return None, jumlah_x, jumlah_y, jumlah_x2, jumlah_y2, jumlah_xy

    # Mengalikan kedua bagian penyebut, lalu mengambil akar kuadratnya.
    penyebut = math.sqrt(bagian_x * bagian_y)

    # Membagi pembilang dengan penyebut untuk memperoleh nilai r dalam rentang -1 sampai +1.
    r = pembilang / penyebut

    return r, jumlah_x, jumlah_y, jumlah_x2, jumlah_y2, jumlah_xy


# ==========================================================
# 3. MENENTUKAN ARAH DAN KEKUATAN HUBUNGAN
# ==========================================================
# Fungsi ini digunakan untuk menginterpretasikan nilai korelasi Pearson.
# Tanda positif atau negatif menunjukkan arah hubungan.
# Nilai absolut r digunakan untuk menentukan tingkat kekuatan hubungan.
def interpretasi(r):
    # Tanda positif berarti searah, sedangkan tanda negatif berarti berlawanan arah.
    if r > 0:
        arah = "Positif"
    elif r < 0:
        arah = "Negatif"
    else:
        arah = "Tidak ada hubungan linear"

    # Nilai absolut digunakan agar penentuan kekuatan tidak dipengaruhi tanda negatif.
    nilai = abs(r)

    if nilai < 0.20:
        kekuatan = "Sangat Lemah"
    elif nilai < 0.40:
        kekuatan = "Lemah"
    elif nilai < 0.60:
        kekuatan = "Sedang"
    elif nilai < 0.80:
        kekuatan = "Kuat"
    else:
        kekuatan = "Sangat Kuat"

    return arah, kekuatan


# ==========================================================
# 4. MENAMPILKAN HASIL ANALISIS
# ==========================================================
# Fungsi main mengatur proses program dari input data sampai kesimpulan.
# Urutannya adalah input data, perhitungan Pearson, menampilkan tabel,
# kemudian menampilkan interpretasi dan kesimpulan.
def main():
    print("=" * 55)
    print("ANALISIS KORELASI PEARSON")
    print("HUBUNGAN DURASI PENGGUNAAN HP DENGAN SISA BATERAI")
    print("=" * 55)

    # Memanggil input_data() untuk menerima pasangan nilai X dan Y dari pengguna.
    X, Y = input_data()

    # Mengirim X dan Y ke hitung_pearson() untuk memperoleh nilai korelasi dan total perhitungan.
    hasil = hitung_pearson(X, Y)

    # Memisahkan hasil sesuai urutan nilai yang dikembalikan oleh fungsi hitung_pearson().
    r, jumlah_x, jumlah_y, jumlah_x2, jumlah_y2, jumlah_xy = hasil

    # Menampilkan X, Y, X kuadrat, Y kuadrat, dan XY agar proses perhitungan dapat diperiksa.
    print("\n========== TABEL PERHITUNGAN ==========")
    print(f"{'No':<5}{'X (Jam)':<12}{'Y (%)':<12}{'X^2':<12}{'Y^2':<12}{'XY':<12}")

    for i in range(len(X)):
        print(
            f"{i+1:<5}"
            f"{X[i]:<12.2f}"
            f"{Y[i]:<12.2f}"
            f"{X[i]**2:<12.2f}"
            f"{Y[i]**2:<12.2f}"
            f"{X[i]*Y[i]:<12.2f}"
        )

    # Menampilkan total setiap komponen yang digunakan dalam rumus Pearson.
    print("-" * 65)
    print(f"Jumlah X  : {jumlah_x:.2f}")
    print(f"Jumlah Y  : {jumlah_y:.2f}")
    print(f"Jumlah X² : {jumlah_x2:.2f}")
    print(f"Jumlah Y² : {jumlah_y2:.2f}")
    print(f"Jumlah XY : {jumlah_xy:.2f}")

    # Memeriksa apakah korelasi berhasil dihitung; jika tidak, proses main dihentikan.
    if r is None:
        print("\nKorelasi tidak dapat dihitung.")
        print("Pastikan data X dan Y memiliki variasi nilai.")
        return

    # Menampilkan koefisien korelasi Pearson dengan empat angka di belakang koma.
    print("\n========== HASIL ANALISIS ==========")
    print(f"Nilai Korelasi Pearson (r): {r:.4f}")

    # Memanggil interpretasi() untuk menentukan arah dan tingkat kekuatan hubungan.
    arah, kekuatan = interpretasi(r)

    print(f"Arah Hubungan             : {arah}")
    print(f"Kekuatan Hubungan         : {kekuatan}")

    # Menampilkan kesimpulan berdasarkan tanda nilai r: negatif, positif, atau nol.
    if r < 0:
        print("\nKesimpulan:")
        print("Terdapat hubungan negatif antara durasi penggunaan HP")
        print("dengan persentase baterai.")
        print("Semakin lama HP digunakan, sisa baterai cenderung menurun.")

    elif r > 0:
        print("\nKesimpulan:")
        print("Terdapat hubungan positif antara durasi penggunaan HP")
        print("dengan persentase baterai.")

    else:
        print("\nKesimpulan:")
        print("Tidak terdapat hubungan linear antara kedua variabel.")


# ==========================================================
# 5. EKSEKUSI PROGRAM
# ==========================================================
# Kondisi ini menjalankan main() ketika file dieksekusi langsung.
# Jika file diimpor ke program lain, main() tidak otomatis dijalankan.
if __name__ == "__main__":
    main()
