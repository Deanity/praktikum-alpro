# =============================================================
#  DETEKTIF DATA: KASUS HILANGNYA SOAL UAS
#  Data kasus (jangan diubah). Salin seluruh isi file ini ke
#  editor atau compiler online, lalu tulis fungsi kalian di bawah.
# =============================================================

# Log CCTV gedung hari Senin: (nama, ruang, jam)
LOG = [
    ("Andi", "Lab Komputer", 8),
    ("Bayu", "Ruang Dosen", 9),
    ("Citra", "Perpustakaan", 10),
    ("Dewi", "Kantin", 11),
    ("Eko", "Ruang Dosen", 13),
    ("Fajar", "Lab Komputer", 13),
    ("Gita", "Ruang Dosen", 14),
    ("Bayu", "Kantin", 14),
    ("Hana", "Ruang Dosen", 14),
    ("Citra", "Ruang Dosen", 15),
    ("Dewi", "Perpustakaan", 15),
    ("Eko", "Ruang Dosen", 16),
    ("Hana", "Kantin", 16),
]

# Peserta rapat daring jam 13-16 (kamera menyala terus = punya alibi)
RAPAT = ["Andi", "Gita", "Fajar", "Dewi"]

# Rekaman tempel kartu di pintu Ruang Dosen, berurutan
AKSES = ["Gita", "Bayu", "Eko", "Gita", "Hana", "Citra", "Gita", "Eko",
         "Citra", "Gita", "Hana", "Citra", "Gita", "Citra", "Eko"]

def tiga_terakhir(log):
    hasil = []
    for entri in log[-3:]:
        hasil.append(entri[0])
    return hasil


def pengunjung_ruang(log, ruang):
    hasil = []
    for nama, r, jam in log:
        if r == ruang and nama not in hasil:
            hasil.append(nama)
    return hasil


def ada_di_rapat(rapat, nama):
    i = 0
    ketemu = False
    while i < len(rapat) and not ketemu:
        if rapat[i] == nama:
            ketemu = True
        i += 1
    return ketemu


def paling_sering(akses):
    nama_terbaik = "-"
    jumlah_terbaik = 0
    for nama in akses:
        jumlah = 0
        for x in akses:
            if x == nama:
                jumlah += 1
        if jumlah > jumlah_terbaik:
            jumlah_terbaik = jumlah
            nama_terbaik = nama
    return (nama_terbaik, jumlah_terbaik)

def hitung_akses(akses, nama):
    jumlah = 0
    for x in akses:
        if x == nama:
            jumlah += 1
    return jumlah

def kesimpulan(log, rapat, akses):
    kandidat = []
    for nama, ruang, jam in log:
        if ruang == "Ruang Dosen" and 13 <= jam <= 16:
            if nama not in kandidat and not ada_di_rapat(rapat, nama):
                kandidat.append(nama)

    nama_terbaik = "-"
    jumlah_terbaik = 0
    for k in kandidat:
        jumlah = hitung_akses(akses, k)
        if jumlah > jumlah_terbaik: 
            jumlah_terbaik = jumlah
            nama_terbaik = k

    return (nama_terbaik, jumlah_terbaik)

print(tiga_terakhir(LOG))          
tersangka = pengunjung_ruang(LOG, "Ruang Dosen")
print(tersangka)                   
for t in tersangka:
    print(t, ada_di_rapat(RAPAT, t))      
print(paling_sering(AKSES))               
print(kesimpulan(LOG, RAPAT, AKSES))   

# contoh soal
log = [('Eko', 'Ruang Dosen', 13), ('Hana', 'Ruang Dosen', 16)]
rapat = []
akses = ['Hana', 'Eko']
print(kesimpulan(log, rapat, akses))        # ('Eko', 1)  -> seri, Eko lebih dulu di log

# data kasus
print(kesimpulan(LOG, RAPAT, AKSES))        # ('Citra', 4)

# edge case
print(kesimpulan([], [], []))                                        # ('-', 0)
print(kesimpulan([('Eko', 'Ruang Dosen', 13)], [], []))              # ('-', 0)  kandidat ada, akses nol
print(kesimpulan([('Eko', 'Ruang Dosen', 13)], ['Eko'], ['Eko']))    # ('-', 0)  punya alibi
print(kesimpulan([('Eko', 'Ruang Dosen', 12)], [], ['Eko']))         # ('-', 0)  jam di luar 13-16