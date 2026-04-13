# ══════════════════════════════════════════════════════
# SOAL 1: Kelas Buku
# ══════════════════════════════════════════════════════
class Buku:
    def __init__(self, judul, penulis, harga):
        self.judul   = judul
        self.penulis = penulis
        self.harga   = harga

    def info(self):
        print("=" * 24)
        print(f"Judul  : {self.judul}")
        print(f"Penulis: {self.penulis}")
        print(f"Harga  : Rp {self.harga:,}")
        print("=" * 24)

    def diskon(self, persen):
        harga_baru = self.harga * (1 - persen / 100)
        print(f"Diskon {persen}% → Harga baru: Rp {int(harga_baru):,}")


# ══════════════════════════════════════════════════════
# SOAL 2: Kelas Rekening Bank
# ══════════════════════════════════════════════════════
class RekeningBank:
    def __init__(self, pemilik, no_rekening, saldo=0):
        self.pemilik     = pemilik
        self.no_rekening = no_rekening
        self.saldo       = saldo

    def setor(self, jumlah):
        self.saldo += jumlah
        print(f"✅ Setor Rp {jumlah:,} → Saldo: Rp {self.saldo:,}")

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            print(f"❌ Saldo tidak cukup! Saldo Anda: Rp {self.saldo:,}")
        else:
            self.saldo -= jumlah
            print(f"✅ Tarik Rp {jumlah:,} → Saldo: Rp {self.saldo:,}")

    def cek_saldo(self):
        nama_depan = self.pemilik.split()[0]
        print(f"💰 Rekening [{self.no_rekening}] atas nama {nama_depan} → Saldo: Rp {self.saldo:,}")


# ══════════════════════════════════════════════════════
# SOAL 3: Kelas Nilai Mahasiswa
# ══════════════════════════════════════════════════════
class NilaiMahasiswa:
    def __init__(self, nama, nilai_tugas, nilai_uts, nilai_uas):
        self.nama        = nama
        self.nilai_tugas = float(nilai_tugas)
        self.nilai_uts   = float(nilai_uts)
        self.nilai_uas   = float(nilai_uas)

    def hitung_nilai_akhir(self):
        return (self.nilai_tugas * 0.30 +
                self.nilai_uts   * 0.30 +
                self.nilai_uas   * 0.40)

    def get_grade(self):
        na = self.hitung_nilai_akhir()
        if   na >= 85: return "A"
        elif na >= 75: return "B"
        elif na >= 65: return "C"
        elif na >= 55: return "D"
        else:          return "E"

    def tampilkan_rapor(self):
        na = self.hitung_nilai_akhir()
        print("=" * 40)
        print("RAPOR MAHASISWA")
        print(f"Nama    : {self.nama}")
        print(f"Tugas   : {self.nilai_tugas}")
        print(f"UTS     : {self.nilai_uts}")
        print(f"UAS     : {self.nilai_uas}")
        print("-" * 40)
        print(f"Nilai Akhir : {na:.1f}")
        print(f"Grade       : {self.get_grade()}")
        print("=" * 40)