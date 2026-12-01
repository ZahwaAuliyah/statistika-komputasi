
# ============================================================
# PROGRAM INFERENSI STATISTIK PADA REGRESI LINIER SEDERHANA
# Studi Kasus:
# Hubungan Durasi Penggunaan HP dengan Persentase Sisa Baterai
# ============================================================

# Pada program ini, kita akan menganalisis hubungan antara
# durasi penggunaan HP dengan persentase sisa baterai.
# Tidak hanya mencari persamaan regresinya, tetapi kita juga
# melakukan inferensi statistik untuk mengetahui apakah
# hubungan tersebut signifikan secara statistik.
#
# Beberapa perhitungan yang akan dilakukan adalah:
# 1. Koefisien regresi
# 2. Standard Error
# 3. Uji t dan p-value
# 4. Confidence Interval 95%
# 5. Uji F dan tabel ANOVA
# 6. Koefisien korelasi dan determinasi

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats


# ============================================================
# 1. MEMASUKKAN DATA PENELITIAN
# ============================================================

# Di bagian ini, kita memasukkan data yang akan dianalisis.
# Variabel X merupakan durasi penggunaan HP dalam satuan jam,
# sedangkan variabel Y merupakan persentase sisa baterai.
#
# Data X dan Y harus memiliki jumlah yang sama karena setiap
# nilai durasi penggunaan HP harus memiliki pasangan data
# persentase sisa baterai.
#
# Masukkan data sesuai dengan studi kasus regresi sebelumnya.

print("=" * 65)
print(" INFERENSI STATISTIK PADA REGRESI LINIER SEDERHANA ")
print("=" * 65)

try:
    x = np.array(
        list(map(float, input(
            "\nMasukkan durasi penggunaan HP (jam): "
        ).split(",")))
    )

    y = np.array(
        list(map(float, input(
            "Masukkan persentase sisa baterai (%): "
        ).split(",")))
    )

    # Kita memeriksa apakah jumlah data X dan Y sudah sama.
    # Jika berbeda, program tidak dapat melakukan analisis
    # karena setiap data harus memiliki pasangan.

    if len(x) != len(y):
        raise ValueError("Jumlah data X dan Y harus sama!")

    # Dalam inferensi regresi, jumlah data minimal harus
    # tiga agar tersedia derajat kebebasan residual (n - 2).

    if len(x) < 3:
        raise ValueError("Data minimal harus terdiri dari 3 pasangan!")

    # Kita juga memastikan semua data berupa angka yang valid
    # dan tidak mengandung nilai tak hingga atau kosong.

    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        raise ValueError("Data harus berupa angka yang valid!")

    # Durasi penggunaan dan persentase baterai tidak boleh negatif.
    # Persentase baterai juga tidak boleh melebihi 100 persen.

    if np.any(x < 0) or np.any(y < 0) or np.any(y > 100):
        raise ValueError("Periksa kembali nilai durasi dan persentase baterai!")

    if np.sum((x - np.mean(x)) ** 2) == 0:
        raise ValueError("Data durasi penggunaan HP harus bervariasi!")

    # Jumlah data digunakan dalam beberapa perhitungan,
    # terutama untuk menentukan derajat kebebasan.

    n = len(x)

    print("\nData berhasil dimasukkan.")
    print("Jumlah pasangan data:", n)

except ValueError as e:
    print("\nTerjadi kesalahan:", e)
    raise SystemExit


# ============================================================
# 2. MENENTUKAN HIPOTESIS PENELITIAN
# ============================================================

# Sebelum melakukan pengujian, kita menentukan hipotesis.
# Hipotesis nol (H0) menyatakan bahwa tidak terdapat
# hubungan linier yang signifikan antara durasi penggunaan
# HP dengan persentase sisa baterai.
#
# Hipotesis alternatif (H1) menyatakan bahwa terdapat
# hubungan linier yang signifikan antara kedua variabel.
#
# Pengujian dilakukan menggunakan tingkat signifikansi
# sebesar 5 persen atau alpha = 0,05.

alpha = 0.05

print("\n" + "=" * 65)
print("HIPOTESIS PENELITIAN")
print("=" * 65)

print("H0 : Beta 1 = 0")
print("     Tidak terdapat hubungan linier yang signifikan.")

print("H1 : Beta 1 != 0")
print("     Terdapat hubungan linier yang signifikan.")

print("Tingkat signifikansi (alpha):", alpha)


# ============================================================
# 3. MENGHITUNG KOEFISIEN REGRESI
# ============================================================

# Selanjutnya, kita menghitung koefisien regresi menggunakan
# metode Ordinary Least Square (OLS).
#
# Koefisien regresi terdiri dari:
# b0 atau intercept, yaitu nilai prediksi Y ketika X bernilai 0.
# b1 atau slope, yaitu perubahan nilai prediksi Y setiap
# terjadi penambahan satu satuan pada X.
#
# Persamaan regresi linier sederhana adalah:
# Y = b0 + b1X
#
# Dari persamaan ini, kita dapat melihat arah hubungan
# antara durasi penggunaan HP dan persentase baterai.

x_mean = np.mean(x)
y_mean = np.mean(y)

Sxx = np.sum((x - x_mean) ** 2)
Sxy = np.sum((x - x_mean) * (y - y_mean))

b1 = Sxy / Sxx
b0 = y_mean - (b1 * x_mean)

y_pred = b0 + b1 * x

print("\n" + "=" * 65)
print("HASIL KOEFISIEN REGRESI")
print("=" * 65)

print(f"Rata-rata X (X bar) : {x_mean:.4f}")
print(f"Rata-rata Y (Y bar) : {y_mean:.4f}")
print(f"Intercept (b0)      : {b0:.4f}")
print(f"Slope (b1)          : {b1:.4f}")

print(f"\nPersamaan regresi:")
print(f"Y = {b0:.4f} + ({b1:.4f} * X)")


# ============================================================
# 4. MENGHITUNG STANDARD ERROR
# ============================================================

# Pada bagian ini, kita menghitung Standard Error dari
# koefisien regresi, khususnya Standard Error untuk slope.
#
# Standard Error digunakan untuk mengukur tingkat
# ketidakpastian estimasi koefisien regresi.
#
# Semakin kecil nilai Standard Error, semakin presisi
# estimasi koefisien yang diperoleh dari data sampel.
#
# Sebelum menghitung Standard Error, kita menghitung SSE,
# yaitu jumlah kuadrat selisih antara nilai aktual dan
# nilai yang diprediksi oleh model regresi.

residual = y - y_pred

SSE = np.sum(residual ** 2)

# Derajat kebebasan residual pada regresi linier sederhana
# diperoleh dari jumlah data dikurangi dua karena kita
# mengestimasi dua koefisien, yaitu b0 dan b1.

df = n - 2

# MSE merupakan rata-rata kuadrat kesalahan residual.
# Nilai ini digunakan untuk menghitung simpangan baku residual.

MSE = SSE / df

# Simpangan baku residual menggambarkan seberapa jauh
# data aktual menyebar dari garis regresi.

residual_std = np.sqrt(MSE)

# Standard Error slope dihitung menggunakan simpangan baku
# residual dibagi dengan akar jumlah kuadrat penyimpangan X.

SE_b1 = np.sqrt(MSE / Sxx)

print("\n" + "=" * 65)
print("HASIL STANDARD ERROR")
print("=" * 65)

print(f"SSE                    : {SSE:.4f}")
print(f"Derajat kebebasan      : {df}")
print(f"MSE                    : {MSE:.4f}")
print(f"Simpangan baku residual: {residual_std:.4f}")
print(f"Standard Error slope   : {SE_b1:.4f}")


# ============================================================
# 5. MELAKUKAN UJI t DAN MENGHITUNG P-VALUE
# ============================================================

# Selanjutnya, kita melakukan uji t untuk mengetahui
# apakah koefisien slope berbeda secara signifikan dari nol.
#
# Nilai t diperoleh dari koefisien slope dibagi
# dengan Standard Error slope.
#
# Setelah mendapatkan nilai t, kita menghitung p-value
# menggunakan distribusi t dengan derajat kebebasan n - 2.
#
# Jika p-value lebih kecil dari 0,05, maka H0 ditolak.
# Artinya, terdapat bukti statistik yang cukup bahwa
# hubungan linier antara kedua variabel bersifat signifikan.

t_hitung = b1 / SE_b1

p_value_t = 2 * stats.t.sf(abs(t_hitung), df)

t_tabel = stats.t.ppf(1 - alpha / 2, df)

print("\n" + "=" * 65)
print("HASIL UJI t")
print("=" * 65)

print(f"t hitung : {t_hitung:.4f}")
print(f"t tabel  : {t_tabel:.4f}")
print(f"p-value  : {p_value_t:.6f}")

if p_value_t < alpha:
    print("Keputusan: H0 ditolak.")
    print("Kesimpulan: Hubungan linier signifikan secara statistik.")
else:
    print("Keputusan: H0 gagal ditolak.")
    print("Kesimpulan: Belum terdapat bukti hubungan linier yang signifikan.")


# ============================================================
# 6. MENGHITUNG CONFIDENCE INTERVAL 95%
# ============================================================

# Confidence Interval digunakan untuk memperkirakan rentang
# nilai koefisien slope pada tingkat kepercayaan 95 persen.
#
# Perhitungan ini menggunakan nilai slope, Standard Error,
# dan nilai kritis distribusi t.
#
# Jika interval tidak melewati angka nol, hal ini sejalan
# dengan hasil uji dua arah pada tingkat signifikansi 5 persen
# yang menunjukkan slope berbeda secara signifikan dari nol.

CI_bawah = b1 - (t_tabel * SE_b1)
CI_atas = b1 + (t_tabel * SE_b1)

print("\n" + "=" * 65)
print("CONFIDENCE INTERVAL 95%")
print("=" * 65)

print(f"Batas bawah : {CI_bawah:.4f}")
print(f"Batas atas  : {CI_atas:.4f}")

print(f"Interval kepercayaan 95%: [{CI_bawah:.4f}, {CI_atas:.4f}]")


# ============================================================
# 7. MENGHITUNG UJI F DAN TABEL ANOVA
# ============================================================

# Pada bagian ini, kita melakukan uji F untuk mengetahui
# apakah model regresi secara keseluruhan signifikan.
#
# Perhitungan ANOVA membagi variasi data menjadi tiga bagian:
#
# SST atau Total Sum of Squares, yaitu total variasi nilai Y.
# SSR atau Regression Sum of Squares, yaitu variasi yang
# dapat dijelaskan oleh model regresi.
# SSE atau Error Sum of Squares, yaitu variasi yang
# tidak dapat dijelaskan oleh model regresi.
#
# Hubungan ketiganya adalah SST = SSR + SSE.
#
# Setelah itu, kita menghitung MSR dan MSE.
# Nilai F diperoleh dari MSR dibagi MSE.
#
# Jika p-value uji F lebih kecil dari 0,05, model regresi
# secara keseluruhan dinyatakan signifikan.

SST = np.sum((y - y_mean) ** 2)
SSR = np.sum((y_pred - y_mean) ** 2)

df_regresi = 1
df_residual = n - 2
df_total = n - 1

MSR = SSR / df_regresi
MSE_anova = SSE / df_residual

F_hitung = MSR / MSE_anova

p_value_F = stats.f.sf(F_hitung, df_regresi, df_residual)

F_tabel = stats.f.ppf(1 - alpha, df_regresi, df_residual)

print("\n" + "=" * 65)
print("TABEL ANOVA REGRESI")
print("=" * 65)

print(f"{'Sumber':<15} {'SS':>12} {'df':>8} {'MS':>12} {'F':>12}")
print("-" * 65)

print(f"{'Regression':<15} {SSR:>12.4f} {df_regresi:>8} {MSR:>12.4f} {F_hitung:>12.4f}")

print(f"{'Residual':<15} {SSE:>12.4f} {df_residual:>8} {MSE_anova:>12.4f}")

print(f"{'Total':<15} {SST:>12.4f} {df_total:>8}")

print("-" * 65)
print(f"F hitung : {F_hitung:.4f}")
print(f"F tabel  : {F_tabel:.4f}")
print(f"p-value  : {p_value_F:.6f}")

if p_value_F < alpha:
    print("Keputusan: Model regresi signifikan.")
else:
    print("Keputusan: Model regresi belum signifikan.")


# ============================================================
# 8. MENGHITUNG KORELASI DAN KOEFISIEN DETERMINASI
# ============================================================

# Selanjutnya, kita menghitung koefisien korelasi Pearson
# untuk mengetahui arah dan kekuatan hubungan antara X dan Y.
#
# Nilai korelasi berada pada rentang -1 sampai +1.
# Nilai positif menunjukkan hubungan searah, sedangkan
# nilai negatif menunjukkan hubungan berlawanan arah.
#
# Kita juga menghitung R-squared atau koefisien determinasi.
# Nilai ini menunjukkan persentase variasi Y yang dapat
# dijelaskan oleh model regresi berdasarkan data sampel.

r = np.corrcoef(x, y)[0, 1]

R_squared = SSR / SST

print("\n" + "=" * 65)
print("KORELASI DAN KOEFISIEN DETERMINASI")
print("=" * 65)

print(f"Koefisien korelasi (r) : {r:.4f}")
print(f"Koefisien determinasi  : {R_squared:.4f}")
print(f"Persentase penjelasan  : {R_squared * 100:.2f}%")


# ============================================================
# 9. PREDIKSI PERSENTASE SISA BATERAI
# ============================================================

# Setelah mendapatkan persamaan regresi, kita dapat
# menggunakannya untuk memperkirakan persentase sisa baterai.
#
# Pengguna memasukkan durasi penggunaan HP yang ingin
# diprediksi. Program kemudian memasukkan nilai tersebut
# ke dalam persamaan regresi yang telah diperoleh.
#
# Prediksi ini merupakan perkiraan berdasarkan pola data
# yang dianalisis, bukan nilai baterai yang pasti.

print("\n" + "=" * 65)
print("PREDIKSI SISA BATERAI")
print("=" * 65)

try:
    durasi = float(input("Masukkan durasi penggunaan HP (jam): "))

    if not np.isfinite(durasi) or durasi < 0:
        raise ValueError("Durasi harus berupa angka yang valid dan tidak negatif.")

    prediksi = b0 + (b1 * durasi)

    print(f"Durasi penggunaan HP : {durasi:.2f} jam")
    print(f"Prediksi sisa baterai: {prediksi:.2f}%")

except ValueError as e:
    print("Input tidak valid:", e)


# ============================================================
# 10. KESIMPULAN ANALISIS
# ============================================================

# Di bagian terakhir, kita menyusun kesimpulan berdasarkan
# hasil perhitungan yang sudah dilakukan.
#
# Kesimpulan memperhatikan hasil uji t dan arah koefisien slope.
# Jika slope bernilai negatif dan hasil uji t signifikan,
# maka terdapat hubungan linier negatif yang signifikan.
#
# Namun, hubungan statistik ini tidak secara otomatis
# membuktikan bahwa durasi penggunaan HP menjadi satu-satunya
# penyebab berkurangnya persentase baterai.

print("\n" + "=" * 65)
print("KESIMPULAN AKHIR")
print("=" * 65)

if p_value_t < alpha:
    if b1 < 0:
        print("Terdapat hubungan linier negatif yang signifikan.")
        print("Semakin lama durasi penggunaan HP, persentase")
        print("sisa baterai cenderung semakin berkurang.")
    else:
        print("Terdapat hubungan linier positif yang signifikan.")
        print("Semakin lama durasi penggunaan HP, persentase")
        print("sisa baterai cenderung meningkat berdasarkan data.")
else:
    print("Belum terdapat bukti statistik yang cukup untuk")
    print("menyatakan adanya hubungan linier yang signifikan.")

print(f"\nPersamaan regresi: Y = {b0:.4f} + ({b1:.4f} * X)")
print(f"Nilai korelasi   : {r:.4f}")
print(f"Nilai R-squared  : {R_squared:.4f}")
print(f"Nilai p-value    : {p_value_t:.6f}")


# ============================================================
# 11. MENAMPILKAN GRAFIK REGRESI
# ============================================================

# Terakhir, kita menampilkan scatter plot untuk melihat
# penyebaran data durasi penggunaan HP dan sisa baterai.
#
# Titik-titik pada grafik merupakan data hasil pengamatan,
# sedangkan garis menunjukkan hasil estimasi regresi linier.
#
# Grafik ini membantu kita melihat pola hubungan antara
# kedua variabel secara visual.

plt.scatter(x, y, color="blue", label="Data Pengamatan")

plt.plot(
    x,
    y_pred,
    color="red",
    label="Garis Regresi"
)

plt.title("Durasi Penggunaan HP vs Sisa Baterai")
plt.xlabel("Durasi Penggunaan HP (Jam)")
plt.ylabel("Persentase Sisa Baterai (%)")

plt.legend()
plt.grid(True)
plt.show()
