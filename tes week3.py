# Nama : Fikri Nakhlah Rafi
# NIM : 22615023
# Kelas : STI/A
# Tugas : weeek 3

# ==========================
Nama_lengkap = input("masukkan nama anda :")
nim_user = input("masukkan NIM anda :")
umur_user = input("masukkan umur anda :")
prodi = input("masukkan prodi anda :")
kata = input("masukkan kata favorit :")

print ("nama anda adalah :", Nama_lengkap.upper())
print ("nama anda adalah :", Nama_lengkap.lower())
print ("jumlah karakter nama anda adalah :", len(Nama_lengkap))
print ("inisial nama anda :", Nama_lengkap[0])
print ("huruf terakhir nama anda :", Nama_lengkap[-1])

print("="* 10)

print ("NIM anda adalah :", nim_user)
print ("3 angka pertama NIM anda adalah", nim_user[0:3])

print ("halo", Nama_lengkap, "NIM anda adalah :", nim_user, "umur anda :", umur_user, "tahun", "anda adalah mahasiswa prodi :", prodi)

print (kata.replace("saya","aku"))
print (kata.split())
print ("-".join(kata))

