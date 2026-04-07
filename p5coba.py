nama = ["Asep", "Budi", "Cacep"]

nilai = [
    [50, 70, 40, 80],
    [78, 78, 80, 65],
    [57, 88, 67, 69]
]

rata_mhs = []
for i in range(len(nilai)):
    rata = sum(nilai[i]) / len(nilai[i])
    rata_mhs.append(rata)

max_index = rata_mhs.index(max(rata_mhs))

rata_mk = []
for j in range(len(nilai[0])):
    total = 0
    for i in range(len(nilai)):
        total += nilai[i][j]
    rata = total / len(nilai)
    rata_mk.append(rata)

min_index = rata_mk.index(min(rata_mk))

print("Mahasiswa Terpintar:", nama[max_index], 
      "(Nilai:", round(rata_mhs[max_index], 2), ")")

print("Mata Kuliah Nilai Terkecil: MK", min_index+1, 
      "(Nilai:", round(rata_mk[min_index], 2), ")")