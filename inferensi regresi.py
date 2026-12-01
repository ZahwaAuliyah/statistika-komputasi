
# PROGRAM INFERENSI STATISTIK PADA REGRESI LINIER SEDERHANA
# Studi Kasus: Hubungan Durasi Penggunaan HP dengan Sisa Baterai

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

print("=" * 65)
print("       INFERENSI STATISTIK PADA REGRESI LINIER SEDERHANA")
print("=" * 65)

# Di bagian ini kita menyiapkan dua list untuk menyimpan data.
# List X digunakan untuk menyimpan durasi penggunaan HP,
# sedangkan list Y digunakan untuk menyimpan persentase sisa baterai.
x = []
y = []

# Kita meminta jumlah pasangan data yang akan dimasukkan.
# Minimal ada 3 pasangan data karena regresi membutuhkan
# derajat kebebasan residual sebesar n - 2.
while True:
    try:
        n = int(input("\nMasukkan jumlah data: "))

        if n < 3:
            print("Jumlah data minimal 3!")
        else:
            break
    except ValueError:
        print("Masukkan jumlah data dalam bentuk bilangan bulat!")

# Proses input dilakukan satu per satu agar formatnya sama
# seperti program regresi linear sebelumnya.
for i in range(n):
    print(f"\nData ke-{i + 1}")

    while True:
        try:
            nilai_x = float(input("Durasi penggunaan HP (jam): "))

            if nilai_x < 0:
                print("Durasi penggunaan tidak boleh negatif!")
            else:
                break
        except ValueError:
            print("Masukkan angka yang benar!")

    while True:
        try:
            nilai_y = float(input("Persentase sisa baterai (%): "))

            if nilai_y < 0 or nilai_y > 100:
                print("Persentase baterai harus berada antara 0 sampai 100!")
            else:
                break
        except ValueError:
            print("Masukkan angka yang benar!")

    x.append(nilai_x)
    y.append(nilai_y)

# Data yang sudah dimasukkan diubah menjadi array NumPy
# supaya lebih mudah digunakan dalam proses perhitungan.
x = np.array(x, dtype=float)
y = np.array(y, dtype=float)

# Kita memastikan bahwa nilai X memiliki variasi.
# Jika semua durasi sama, koefisien regresi tidak dapat dihitung.
if np.all(x == x[0]):
    print("\nData durasi penggunaan HP harus memiliki variasi.")
    raise SystemExit

# Kita juga memastikan nilai Y memiliki variasi agar
# perhitungan R Square dan analisis regresi dapat dilakukan.
if np.all(y == y[0]):
    print("\nData persentase baterai harus memiliki variasi.")
    raise SystemExit

# Tingkat signifikansi yang digunakan adalah 5%.
alpha = 0.05

print("\n" + "=" * 65)
print("                    DATA PENELITIAN")
print("=" * 65)

print(f"{'No':<10}{'Durasi HP (X)':<25}{'Sisa Baterai (Y)':<20}")
for i in range(n):
    print(f"{i + 1:<10}{x[i]:<25.2f}{y[i]:<20.2f}")

# ==========================================================
# 1. MENGHITUNG KOEFISIEN REGRESI
# ==========================================================

# Pertama, kita menghitung rata-rata dari X dan Y.
x_mean = np.mean(x)
y_mean = np.mean(y)

# Sxx digunakan untuk mengukur variasi nilai X terhadap rata-ratanya.
# Sxy digunakan untuk melihat hubungan variasi X dengan Y.
Sxx = np.sum((x - x_mean) ** 2)
Sxy = np.sum((x - x_mean) * (y - y_mean))

# Koefisien b1 merupakan kemiringan garis regresi.
# Nilai ini menunjukkan perubahan rata-rata Y untuk setiap
# kenaikan satu satuan X.
b1 = Sxy / Sxx

# Konstanta b0 merupakan nilai prediksi Y ketika X bernilai nol.
b0 = y_mean - b1 * x_mean

# Persamaan regresi digunakan untuk memperkirakan nilai Y.
y_pred = b0 + b1 * x

print("\n" + "=" * 65)
print("                 KOEFISIEN REGRESI")
print("=" * 65)

print(f"Rata-rata X       : {x_mean:.4f}")
print(f"Rata-rata Y       : {y_mean:.4f}")
print(f"Konstanta (b0)    : {b0:.4f}")
print(f"Koefisien (b1)    : {b1:.4f}")
print(f"Persamaan regresi : Y = {b0:.4f} + ({b1:.4f})X")

# ==========================================================
# 2. MENGHITUNG RESIDUAL DAN SUM OF SQUARE ERROR
# ==========================================================

# Residual merupakan selisih antara nilai Y sebenarnya
# dengan nilai Y yang diperkirakan oleh persamaan regresi.
residual = y - y_pred

# SSE merupakan jumlah kuadrat seluruh residual.
# Nilai ini menggambarkan kesalahan prediksi model regresi.
SSE = np.sum(residual ** 2)

# SST merupakan jumlah kuadrat penyimpangan Y dari rata-ratanya.
SST = np.sum((y - y_mean) ** 2)

# SSR merupakan jumlah kuadrat variasi Y yang dapat
# dijelaskan oleh model regresi.
SSR = np.sum((y_pred - y_mean) ** 2)

print("\n" + "=" * 65)
print("               PERHITUNGAN RESIDUAL")
print("=" * 65)

print(f"{'No':<10}{'Y Aktual':<15}{'Y Prediksi':<15}{'Residual':<15}")
for i in range(n):
    print(f"{i + 1:<10}{y[i]:<15.4f}{y_pred[i]:<15.4f}{residual[i]:<15.4f}")

print(f"\nSSE : {SSE:.4f}")
print(f"SSR : {SSR:.4f}")
print(f"SST : {SST:.4f}")

# ==========================================================
# 3. MENGHITUNG STANDARD ERROR
# ==========================================================

# Derajat kebebasan residual dalam regresi linear sederhana
# dihitung menggunakan n - 2.
df_residual = n - 2

# MSE merupakan rata-rata kuadrat kesalahan residual.
MSE = SSE / df_residual

# Residual Standard Error menunjukkan ukuran kesalahan
# prediksi model dalam satuan variabel Y.
residual_std = np.sqrt(MSE)

# Standard Error b1 digunakan untuk mengukur ketidakpastian
# dari estimasi koefisien kemiringan regresi.
SE_b1 = np.sqrt(MSE / Sxx)

print("\n" + "=" * 65)
print("                  STANDARD ERROR")
print("=" * 65)

print(f"Derajat kebebasan residual : {df_residual}")
print(f"MSE                        : {MSE:.4f}")
print(f"Residual Standard Error    : {residual_std:.4f}")
print(f"Standard Error b1          : {SE_b1:.4f}")

# ==========================================================
# 4. UJI T UNTUK KOEFISIEN REGRESI
# ==========================================================

# H0 menyatakan bahwa koefisien slope populasi sama dengan nol.
# H1 menyatakan bahwa koefisien slope populasi tidak sama dengan nol.
print("\n" + "=" * 65)
print("              UJI T KOEFISIEN REGRESI")
print("=" * 65)

print("H0 : Beta1 = 0 (tidak terdapat hubungan linear yang signifikan)")
print("H1 : Beta1 != 0 (terdapat hubungan linear yang signifikan)")

# Statistik t diperoleh dengan membagi koefisien regresi
# dengan Standard Error dari koefisien tersebut.
if SE_b1 == 0:
    t_hitung = np.inf
    p_value_t = 0.0
    t_kritis = stats.t.ppf(1 - alpha / 2, df_residual)
else:
    t_hitung = b1 / SE_b1
    p_value_t = 2 * stats.t.sf(abs(t_hitung), df_residual)
    t_kritis = stats.t.ppf(1 - alpha / 2, df_residual)

print(f"\nT hitung       : {t_hitung:.4f}")
print(f"T tabel        : {t_kritis:.4f}")
print(f"P-value        : {p_value_t:.6f}")
print(f"Derajat bebas  : {df_residual}")
print(f"Alpha          : {alpha}")

if p_value_t < alpha:
    print("\nKeputusan: H0 ditolak.")
    print("Kesimpulan: Koefisien regresi signifikan secara statistik.")
else:
    print("\nKeputusan: H0 tidak dapat ditolak.")
    print("Kesimpulan: Belum terdapat bukti yang cukup bahwa koefisien regresi signifikan.")

# ==========================================================
# 5. CONFIDENCE INTERVAL 95%
# ==========================================================

# Confidence Interval digunakan untuk memperkirakan rentang
# nilai koefisien slope populasi berdasarkan data sampel.
# Rumusnya adalah b1 ditambah atau dikurangi t kritis
# dikalikan Standard Error b1.
batas_bawah = b1 - (t_kritis * SE_b1)
batas_atas = b1 + (t_kritis * SE_b1)

print("\n" + "=" * 65)
print("              CONFIDENCE INTERVAL 95%")
print("=" * 65)

print(f"Nilai t kritis  : {t_kritis:.4f}")
print(f"Standard Error  : {SE_b1:.4f}")
print(f"Batas bawah     : {batas_bawah:.4f}")
print(f"Batas atas      : {batas_atas:.4f}")
print(f"Confidence Interval: [{batas_bawah:.4f}, {batas_atas:.4f}]")

if batas_bawah > 0 or batas_atas < 0:
    print("Interpretasi: Interval tidak memuat angka nol.")
else:
    print("Interpretasi: Interval memuat angka nol.")

# ==========================================================
# 6. UJI F DAN TABEL ANOVA
# ==========================================================

# Uji F digunakan untuk menguji apakah model regresi
# secara keseluruhan signifikan secara statistik.
#
# Pada regresi linear sederhana, derajat kebebasan regresi
# adalah 1 dan derajat kebebasan residual adalah n - 2.
df_regresi = 1
df_total = n - 1

# MSR merupakan SSR dibagi derajat kebebasan regresi.
MSR = SSR / df_regresi

# MSE merupakan SSE dibagi derajat kebebasan residual.
MSE_anova = SSE / df_residual

# F hitung diperoleh dari perbandingan MSR dengan MSE.
if MSE_anova == 0:
    F_hitung = np.inf
    p_value_f = 0.0
else:
    F_hitung = MSR / MSE_anova
    p_value_f = stats.f.sf(F_hitung, df_regresi, df_residual)

# Nilai F tabel diperoleh dari distribusi F.
F_tabel = stats.f.ppf(1 - alpha, df_regresi, df_residual)

print("\n" + "=" * 65)
print("                  UJI F REGRESI")
print("=" * 65)

print(f"F hitung  : {F_hitung:.4f}")
print(f"F tabel   : {F_tabel:.4f}")
print(f"P-value   : {p_value_f:.6f}")

if p_value_f < alpha:
    print("\nKeputusan: H0 ditolak.")
    print("Kesimpulan: Model regresi signifikan secara statistik.")
else:
    print("\nKeputusan: H0 tidak dapat ditolak.")
    print("Kesimpulan: Belum terdapat bukti yang cukup bahwa model regresi signifikan.")

# Tabel ANOVA menampilkan pembagian variasi data
# menjadi variasi yang dijelaskan model dan variasi residual.
print("\n" + "=" * 65)
print("                    TABEL ANOVA")
print("=" * 65)

print(f"{'Sumber':<15}{'SS':<15}{'df':<10}{'MS':<15}{'F':<15}")
print("-" * 65)
print(f"{'Regression':<15}{SSR:<15.4f}{df_regresi:<10}{MSR:<15.4f}{F_hitung:<15.4f}")
print(f"{'Residual':<15}{SSE:<15.4f}{df_residual:<10}{MSE_anova:<15.4f}{'-':<15}")
print(f"{'Total':<15}{SST:<15.4f}{df_total:<10}{'-':<15}{'-':<15}")

# ==========================================================
# 7. MENGHITUNG KORELASI DAN R SQUARE
# ==========================================================

# Koefisien korelasi Pearson menunjukkan arah dan kekuatan
# hubungan linear antara durasi penggunaan HP dengan sisa baterai.
r = np.corrcoef(x, y)[0, 1]

# R Square menunjukkan proporsi variasi Y yang dapat
# dijelaskan oleh model regresi.
R_square = SSR / SST
persentase = R_square * 100

print("\n" + "=" * 65)
print("             KORELASI DAN R SQUARE")
print("=" * 65)

print(f"Koefisien korelasi (r) : {r:.4f}")
print(f"R Square              : {R_square:.4f}")
print(f"Persentase penjelasan : {persentase:.2f}%")
print(f"Variasi yang tersisa  : {100 - persentase:.2f}%")

# ==========================================================
# 8. PREDIKSI SISA BATERAI
# ==========================================================

# Pada bagian ini kita dapat memasukkan durasi penggunaan HP
# tertentu untuk memperkirakan persentase sisa baterainya.
print("\n" + "=" * 65)
print("               PREDIKSI SISA BATERAI")
print("=" * 65)

while True:
    try:
        durasi = float(input("Masukkan durasi penggunaan HP (jam): "))

        if durasi < 0:
            print("Durasi tidak boleh negatif!")
        else:
            break
    except ValueError:
        print("Masukkan angka yang benar!")

hasil_prediksi = b0 + (b1 * durasi)

print(f"\nDurasi penggunaan HP : {durasi:.2f} jam")
print(f"Prediksi sisa baterai: {hasil_prediksi:.2f}%")

# ==========================================================
# 9. KESIMPULAN AKHIR
# ==========================================================

print("\n" + "=" * 65)
print("                  KESIMPULAN AKHIR")
print("=" * 65)

if p_value_t < alpha:
    print("Terdapat hubungan linear yang signifikan secara statistik")
    print("antara durasi penggunaan HP dengan persentase sisa baterai.")
else:
    print("Belum terdapat bukti yang cukup untuk menyatakan adanya")
    print("hubungan linear yang signifikan secara statistik.")

if b1 < 0:
    print("Koefisien regresi bernilai negatif.")
    print("Artinya, semakin lama durasi penggunaan HP, sisa baterai")
    print("cenderung semakin rendah.")
else:
    print("Koefisien regresi bernilai positif.")
    print("Artinya, semakin lama durasi penggunaan HP, sisa baterai")
    print("cenderung semakin tinggi.")

print(f"\nModel regresi: Y = {b0:.4f} + ({b1:.4f})X")
print(f"Nilai R Square: {R_square:.4f}")
print(f"Uji t p-value : {p_value_t:.6f}")
print(f"Uji F p-value : {p_value_f:.6f}")

# ==========================================================
# 10. GRAFIK REGRESI LINEAR
# ==========================================================

# Grafik menampilkan data asli dalam bentuk titik-titik
# dan garis regresi sebagai hasil estimasi model.
urutan = np.argsort(x)

plt.figure(figsize=(9, 6))
plt.scatter(x, y, label="Data Aktual")
plt.plot(x[urutan], y_pred[urutan], color="red", label="Garis Regresi")

plt.title("Inferensi Regresi Linear: Durasi Penggunaan HP dan Sisa Baterai")
plt.xlabel("Durasi Penggunaan HP (Jam)")
plt.ylabel("Persentase Sisa Baterai (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
