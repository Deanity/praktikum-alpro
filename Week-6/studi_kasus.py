KKM = 70


def hitung_rata(data):
    if len(data) == 0:
        return 0
    total = 0
    for x in data:
        total += x
    return round(total / len(data), 2)

def cari_tertinggi(data):
    indeks_tertinggi = 0
    for i in range(len(data)):
        if data[i] > data[indeks_tertinggi]:
            indeks_tertinggi = i
    return (data[indeks_tertinggi], indeks_tertinggi)

def cari_nama(daftar, target):
    posisi = -1
    i = 0
    while i < len(daftar) and posisi == -1:
        if daftar[i] == target:
            posisi = i
        i += 1
    return posisi

def hitung_lulus(data):
    jumlah_lulus = 0
    jumlah_remedial = 0
    for x in data:
        if x >= KKM:
            jumlah_lulus += 1
        else:
            jumlah_remedial += 1
    return (jumlah_lulus, jumlah_remedial)

nama = []
nilai = []

jumlah_mahasiswa = int(input("Jumlah mahasiswa: "))
for i in range(jumlah_mahasiswa):
    nama_mhs = input("Nama: ")
    nilai_mhs = float(input("Nilai: "))
    nama.append(nama_mhs)
    nilai.append(nilai_mhs)

print()
if jumlah_mahasiswa == 0:
    print("Belum ada data mahasiswa.")
else:
    print("Rata-rata kelas:", hitung_rata(nilai))

    tinggi, idx = cari_tertinggi(nilai)
    print("Nilai tertinggi:", tinggi, "oleh", nama[idx])

    print("Perlu remedial (nilai < 70):")
    ada_remedial = False
    for i in range(len(nilai)):
        if nilai[i] < KKM:
            print(f"- {nama[i]} ({nilai[i]})")
            ada_remedial = True
    if not ada_remedial:
        print("- tidak ada")

    target = input("Cari nama mahasiswa: ")
    posisi = cari_nama(nama, target)
    if posisi == -1:
        print(target, "tidak terdaftar")
    else:
        print(target, "mendapat nilai", nilai[posisi])

    jumlah_lulus, jumlah_remedial = hitung_lulus(nilai)
    persen_lulus = round((jumlah_lulus / jumlah_mahasiswa) * 100, 2)
    print(f"Jumlah lulus: {jumlah_lulus}, remedial: {jumlah_remedial} (kelulusan: {persen_lulus}%)")
