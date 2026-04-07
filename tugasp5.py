def input_angka(pesan):
    while True:
        try:
            nilai = int(input(pesan))
            return nilai
        except:
            print("Input harus berupa angka!")

def input_matrix(baris, kolom, nama):
    print(f"\nMasukkan elemen matrix {nama}:")
    matrix = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            while True:
                try:
                    nilai = int(input(f"[{i}][{j}] = "))
                    row.append(nilai)
                    break
                except:
                    print("Harus angka, coba lagi!")
        matrix.append(row)
    return matrix

def tampilkan_matrix(matrix):
    for row in matrix:
        print(row)

def penjumlahan(A, B):
    hasil = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        hasil.append(row)
    return hasil

def pengurangan(A, B):
    hasil = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] - B[i][j])
        hasil.append(row)
    return hasil

def perkalian(A, B):
    hasil = []
    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            total = 0
            for k in range(len(B)):
                total += A[i][k] * B[k][j]
            row.append(total)
        hasil.append(row)
    return hasil


while True:
    print("\n=== MENU MATRIX ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("0. Exit")

    pilihan = input_angka("Pilih menu: ")

    if pilihan == 0:
        print("Program selesai.")
        break

    if pilihan not in [1, 2, 3]:
        print("Menu tidak valid! Kembali ke awal.")
        continue

    baris = input_angka("Masukkan jumlah baris: ")
    kolom = input_angka("Masukkan jumlah kolom: ")

    A = input_matrix(baris, kolom, "A")
    B = input_matrix(baris, kolom, "B")

    print("\nMatrix A:")
    tampilkan_matrix(A)

    print("\nMatrix B:")
    tampilkan_matrix(B)

    if pilihan == 1:
        print("\nHasil Penjumlahan:")
        hasil = penjumlahan(A, B)
        tampilkan_matrix(hasil)

    elif pilihan == 2:
        print("\nHasil Pengurangan:")
        hasil = pengurangan(A, B)
        tampilkan_matrix(hasil)

    elif pilihan == 3:
        if kolom != baris:
            print("Perkalian tidak bisa! (kolom A harus = baris B)")
        else:
            print("\nHasil Perkalian:")
            hasil = perkalian(A, B)
            tampilkan_matrix(hasil)