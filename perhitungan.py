# ============================================================
# perhitungan.py
# Deskripsi: Fungsi perhitungan biaya, status, dan ringkasan
# ============================================================

from konfigurasi import (
    TARIF_PER_HARI,
    BATAS_HARI_PINJAM,
    STATUS_TERLAMBAT,
    STATUS_TEPAT_WAKTU,
)


def hitung_total_biaya(lama_pinjam):
    """Menghitung total biaya sewa: lama pinjam x tarif per hari."""
    return lama_pinjam * TARIF_PER_HARI


def tentukan_status(lama_pinjam):
    """Menentukan status TERLAMBAT atau TEPAT WAKTU berdasarkan lama pinjam."""
    if lama_pinjam > BATAS_HARI_PINJAM:
        return STATUS_TERLAMBAT
    return STATUS_TEPAT_WAKTU


def buat_data_peminjaman(nomor, kode_buku, judul_buku, peminjam, lama_pinjam):
    """Membuat satu data peminjaman (dictionary) lengkap dengan biaya & status."""
    return {
        "no": nomor,
        "kode_buku": kode_buku,
        "judul_buku": judul_buku,
        "peminjam": peminjam,
        "lama_pinjam": lama_pinjam,
        "total_biaya": hitung_total_biaya(lama_pinjam),
        "status": tentukan_status(lama_pinjam),
    }


def hitung_ringkasan(daftar_peminjaman):
    """Menghitung total biaya, rata-rata lama pinjam, dan jumlah terlambat."""
    jumlah_data = len(daftar_peminjaman)
    total_biaya = sum(data["total_biaya"] for data in daftar_peminjaman)
    total_lama_pinjam = sum(data["lama_pinjam"] for data in daftar_peminjaman)
    rata_rata_lama_pinjam = (
        round(total_lama_pinjam / jumlah_data, 2) if jumlah_data > 0 else 0
    )
    jumlah_terlambat = sum(
        1 for data in daftar_peminjaman if data["status"] == STATUS_TERLAMBAT
    )
    return {
        "total_biaya": total_biaya,
        "rata_rata_lama_pinjam": rata_rata_lama_pinjam,
        "jumlah_terlambat": jumlah_terlambat,
    }


def renumber_peminjaman(daftar_peminjaman):
    """Mengurutkan ulang kolom No menjadi 1, 2, 3, ... secara berurutan."""
    for urutan, data in enumerate(daftar_peminjaman, start=1):
        data["no"] = urutan