import numpy

# 1. Membaca dimensi N dan M
n, m = map(int, input().split())

# 2. Membaca matriks N x M
# Menggunakan list comprehension untuk efisiensi
data = [list(map(int, input().split())) for _ in range(n)]
my_array = numpy.array(data)

# 3. Langkah 1: Cari nilai minimum di setiap baris (axis 1)
# Ini akan menghasilkan array berisi angka terkecil dari tiap baris
min_along_axis_1 = numpy.min(my_array, axis=1)

# 4. Langkah 2: Cari nilai maksimum dari hasil minimum tadi
result = numpy.max(min_along_axis_1)

# 5. Cetak hasil akhir
print(result)
