# ==========================================================
# ANALISIS HUBUNGAN DURASI PENGGUNAAN HP DENGAN
# PERSENTASE SISA BATERAI
# METODE REGRESI LINEAR SEDERHANA
# ==========================================================


# 1. FUNGSI INPUT DATA
# Di bagian ini kita membuat fungsi untuk memasukkan data penelitian.
# Data yang dimasukkan ada dua, yaitu durasi penggunaan HP sebagai X
# dan persentase sisa baterai sebagai Y.
def input_data():
    print("\n========== INPUT DATA ==========")

    # Program meminta jumlah data yang akan digunakan dalam penelitian.
    while True:
        try:
            n = int(input("Masukkan jumlah data: "))

            # Jumlah data minimal 2 agar hubungan antara X dan Y bisa dihitung.
            if n >= 2:
                break
            else:
                print("Jumlah data minimal 2!")

        # Jika input bukan bilangan bulat, program meminta pengguna mengulanginya.
        except ValueError:
            print("Masukkan bilangan bulat!")

    # X digunakan untuk menyimpan durasi penggunaan HP.
    # Y digunakan untuk menyimpan persentase sisa baterai.
    X = []
    Y = []

    # Program meminta pasangan data X dan Y sebanyak jumlah data yang dimasukkan.
    for i in range(n):
        print(f"\nData ke-{i + 1}")

        # Pertama, pengguna memasukkan durasi penggunaan HP dalam jam.
        while True:
            try:
                x = float(input("Durasi penggunaan HP (jam): "))

                # Durasi tidak boleh negatif, tetapi boleh bernilai 0.
                if x >= 0:
                    break
                else:
                    print("Durasi tidak boleh negatif!")

            # Jika durasi bukan angka, program meminta input ulang.
            except ValueError:
                print("Masukkan angka yang benar!")

        # Setelah durasi dimasukkan, pengguna memasukkan sisa baterai dalam persen.
        while True:
            try:
                y = float(input("Persentase sisa baterai (%): "))

                # Persentase baterai harus berada di antara 0 sampai 100 persen.
                if 0 <= y <= 100:
                    break
                else:
                    print("Baterai harus antara 0 sampai 100!")

            # Jika input bukan angka, program meminta input ulang.
            except ValueError:
                print("Masukkan angka yang benar!")

        # Setelah kedua nilai valid, masing-masing dimasukkan ke daftar X dan Y.
        X.append(x)
        Y.append(y)

    # Fungsi mengembalikan kedua daftar agar bisa dipakai oleh fungsi lain.
    return X, Y


# 2. FUNGSI MENGHITUNG REGRESI LINEAR
# Fungsi ini digunakan untuk menghitung persamaan regresi linear sederhana.
# Tujuannya adalah melihat hubungan durasi penggunaan HP dengan sisa baterai.
def hitung_regresi(X, Y):
    n = len(X)  # Mengambil jumlah pasangan data yang dimasukkan.

    # Di sini program menjumlahkan seluruh nilai X dan seluruh nilai Y.
    sum_x = sum(X)
    sum_y = sum(Y)

    # Menghitung jumlah nilai X yang masing-masing dikuadratkan.
    # Hasil ini digunakan dalam rumus untuk mencari koefisien regresi.
    sum_x2 = sum(x ** 2 for x in X)

    # Menghitung jumlah hasil perkalian setiap pasangan X dengan Y.
    # Contohnya, X data pertama dikalikan dengan Y data pertama, begitu seterusnya.
    sum_xy = sum(X[i] * Y[i] for i in range(n))

    # Menghitung bagian penyebut pada rumus koefisien regresi.
    penyebut = n * sum_x2 - sum_x ** 2

    # Jika semua nilai X sama, regresi tidak bisa dihitung karena
    # tidak ada variasi durasi penggunaan HP yang dapat dibandingkan.
    if penyebut == 0:
        print("\nRegresi tidak dapat dihitung karena semua nilai X sama.")
        return None

    # Menghitung koefisien regresi atau b.
    # Nilai b menunjukkan arah perubahan sisa baterai ketika durasi penggunaan
    # HP bertambah satu jam.
    b = (n * sum_xy - sum_x * sum_y) / penyebut

    # Menghitung konstanta atau a, yaitu nilai perkiraan Y ketika X bernilai 0.
    a = (sum_y - b * sum_x) / n

    # Selanjutnya program menghitung nilai Y prediksi untuk setiap data X.
    # Nilai prediksi diperoleh dengan memasukkan X ke persamaan Y = a + bX.
    Y_prediksi = []

    for x in X:
        y_prediksi = a + b * x
        Y_prediksi.append(y_prediksi)

    # Menghitung rata-rata seluruh nilai Y.
    rata_y = sum_y / n

    # Menghitung jumlah kuadrat total, yaitu variasi nilai Y terhadap rata-ratanya.
    ss_total = sum((y - rata_y) ** 2 for y in Y)

    # Menghitung jumlah kuadrat kesalahan dengan membandingkan
    # nilai Y sebenarnya dengan nilai Y hasil prediksi.
    ss_error = sum(
        (Y[i] - Y_prediksi[i]) ** 2 for i in range(n)
    )

    # R Square digunakan untuk melihat seberapa besar variasi Y
    # yang dapat dijelaskan oleh model regresi berdasarkan X.
    if ss_total == 0:
        # Jika semua nilai Y sama, R Square tidak dapat dihitung dengan rumus ini.
        r_square = None
    else:
        # R Square dihitung dari 1 dikurangi perbandingan kesalahan dengan variasi total.
        r_square = 1 - (ss_error / ss_total)

    # Mengembalikan hasil perhitungan agar bisa ditampilkan dan digunakan untuk prediksi.
    return a, b, r_square, sum_x, sum_y, sum_x2, sum_xy, Y_prediksi


# 3. FUNGSI MENAMPILKAN HASIL REGRESI
# Fungsi ini menampilkan data, proses perhitungan, persamaan regresi,
# nilai R Square, dan kesimpulan dari arah hubungan kedua variabel.
def tampilkan_hasil(X, Y, hasil):
    # Jika perhitungan regresi gagal, fungsi langsung dihentikan.
    if hasil is None:
        return

    # Mengambil kembali hasil perhitungan yang dikembalikan oleh fungsi hitung_regresi.
    a, b, r_square, sum_x, sum_y, sum_x2, sum_xy, Y_prediksi = hasil

    print("\n========== TABEL PERHITUNGAN ==========")
    print("No |   X   |   Y   |   X^2   |   XY")
    print("---------------------------------------")

    # Menampilkan setiap data beserta nilai X kuadrat dan hasil perkalian X dengan Y.
    # Tabel ini membantu memperlihatkan angka-angka yang digunakan dalam rumus regresi.
    for i in range(len(X)):
        print(
            f"{i+1:2} | {X[i]:5.2f} | {Y[i]:5.2f} | "
            f"{X[i]**2:7.2f} | {X[i]*Y[i]:7.2f}"
        )

    print("---------------------------------------")

    # Menampilkan jumlah dari setiap kolom yang digunakan dalam perhitungan regresi.
    print(f"Jumlah X   : {sum_x:.2f}")
    print(f"Jumlah Y   : {sum_y:.2f}")
    print(f"Jumlah X^2 : {sum_x2:.2f}")
    print(f"Jumlah XY  : {sum_xy:.2f}")

    # Setelah tabel ditampilkan, program menunjukkan nilai konstanta a dan koefisien b.
    print("\n========== HASIL REGRESI ==========")
    print(f"Konstanta (a)       : {a:.4f}")
    print(f"Koefisien regresi (b): {b:.4f}")

    # Persamaan regresi yang digunakan adalah Y = a + bX.
    # Persamaan ini nantinya bisa digunakan untuk memperkirakan sisa baterai
    # berdasarkan durasi penggunaan HP.
    print(f"\nPersamaan Regresi: Y = {a:.4f} + ({b:.4f})X")

    # Bagian ini menjelaskan arah hubungan berdasarkan tanda koefisien b.
    print("\nInterpretasi Koefisien:")

    # Jika b negatif, semakin lama durasi penggunaan HP,
    # nilai prediksi persentase sisa baterai cenderung semakin turun.
    if b < 0:
        print(
            f"Setiap kenaikan durasi penggunaan HP 1 jam "
            f"dihubungkan dengan penurunan prediksi baterai "
            f"sebesar {abs(b):.4f}%."
        )
    # Jika b positif, nilai prediksi sisa baterai justru cenderung naik
    # ketika durasi penggunaan HP bertambah.
    elif b > 0:
        print(
            f"Setiap kenaikan durasi penggunaan HP 1 jam "
            f"dihubungkan dengan kenaikan prediksi baterai "
            f"sebesar {b:.4f}%."
        )
    # Jika b sama dengan 0, garis regresinya datar.
    else:
        print("Durasi penggunaan tidak mengubah nilai prediksi baterai.")

    # Menampilkan R Square jika nilainya berhasil dihitung.
    if r_square is not None:
        print(f"\nNilai R Square : {r_square:.4f}")
        print(f"Persentase     : {r_square * 100:.2f}%")
    else:
        # Kondisi ini terjadi jika seluruh nilai Y sama.
        print("\nR Square tidak dapat dihitung karena nilai Y sama semua.")

    # Di bagian ini program memberikan kesimpulan berdasarkan arah koefisien b.
    print("\n========== KESIMPULAN ==========")

    # Kesimpulan arah negatif: semakin lama penggunaan HP,
    # prediksi persentase sisa baterai semakin turun.
    if b < 0:
        print(
            "Hubungan pada model regresi menunjukkan arah negatif. "
            "Semakin lama penggunaan HP, prediksi sisa baterai semakin turun."
        )
    # Kesimpulan arah positif: semakin lama penggunaan HP,
    # prediksi persentase sisa baterai semakin naik.
    elif b > 0:
        print(
            "Hubungan pada model regresi menunjukkan arah positif. "
            "Semakin lama penggunaan HP, prediksi sisa baterai semakin naik."
        )
    # Jika b sama dengan 0, model menghasilkan garis datar.
    else:
        print("Model regresi menunjukkan garis datar.")


# 4. FUNGSI PREDIKSI BATERAI
# Fungsi ini digunakan untuk memperkirakan persentase sisa baterai
# berdasarkan durasi penggunaan HP yang baru dimasukkan pengguna.
def prediksi_baterai(hasil):
    # Jika regresi sebelumnya gagal dihitung, prediksi tidak bisa dilakukan.
    if hasil is None:
        return

    # Mengambil nilai konstanta a dan koefisien b dari hasil regresi.
    a, b = hasil[0], hasil[1]

    print("\n========== PREDIKSI BATERAI ==========")

    # Meminta pengguna memasukkan durasi penggunaan HP yang ingin diprediksi.
    while True:
        try:
            jam = float(input("Masukkan durasi penggunaan HP (jam): "))

            # Durasi tidak boleh negatif.
            if jam < 0:
                print("Durasi tidak boleh negatif!")
                continue

            break

        # Jika input bukan angka, program meminta pengguna memasukkan ulang.
        except ValueError:
            print("Masukkan angka yang benar!")

    # Menghitung perkiraan sisa baterai dengan memasukkan durasi ke persamaan Y = a + bX.
    prediksi = a + b * jam

    # Menampilkan hasil perkiraan persentase sisa baterai.
    print(f"Prediksi sisa baterai: {prediksi:.2f}%")

    # Jika hasil prediksi di bawah 0% atau di atas 100%,
    # program memberikan peringatan karena berada di luar rentang baterai.
    if prediksi < 0 or prediksi > 100:
        print("Perhatian: hasil prediksi berada di luar rentang 0-100%.")


# 5. FUNGSI UTAMA PROGRAM
# Fungsi main menjadi bagian utama yang mengatur jalannya program.
# Fungsi-fungsi sebelumnya dipanggil dari sini secara berurutan.
def main():
    print("================================================")
    print(" ANALISIS HUBUNGAN DURASI PENGGUNAAN HP")
    print(" DENGAN PERSENTASE SISA BATERAI")
    print(" METODE REGRESI LINEAR SEDERHANA")
    print("================================================")

    # Pertama, program memanggil input_data untuk menerima data X dan Y dari pengguna.
    X, Y = input_data()

    # Setelah data masuk, program menghitung konstanta, koefisien,
    # R Square, dan nilai-nilai lain yang diperlukan.
    hasil = hitung_regresi(X, Y)

    # Hasil perhitungan kemudian ditampilkan dalam bentuk tabel dan penjelasan.
    tampilkan_hasil(X, Y, hasil)

    # Terakhir, program meminta durasi penggunaan HP untuk memperkirakan sisa baterai.
    prediksi_baterai(hasil)


# Bagian ini memastikan fungsi main dijalankan ketika file program dijalankan langsung.
if __name__ == "__main__":
    main()
