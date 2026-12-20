# ============================================================
# tampilan.py
# Deskripsi: Fungsi tampilan terminal (menu, tabel, daftar pilihan)
# ============================================================

from konfigurasi import HEADER_KOLOM


def format_rupiah(angka):
    """Mengubah angka menjadi teks Rupiah, contoh: Rp 14.000."""
    return "Rp " + f"{angka:,}".replace(",", ".")


def tampilkan_menu_utama():
    """Menampilkan menu utama aplikasi."""
    print("\n" + "=" * 44)
    print("   APLIKASI PEMINJAMAN BUKU PERPUSTAKAAN")
    print("=" * 44)
    print("  1. Tambah Peminjaman (Create)")
    print("  2. Lihat Data Peminjaman (Read)")
    print("  3. Ubah Data Peminjaman (Update)")
    print("  4. Hapus Data Peminjaman (Delete)")
    print("  5. Keluar")
    print("=" * 44)


def tampilkan_tabel_peminjaman(daftar_peminjaman):
    """Mencetak seluruh data dalam tabel berborder +, -, |."""
    baris_tabel = [
        [
            str(data["no"]),
            data["kode_buku"],
            data["judul_buku"],
            data["peminjam"],
            str(data["lama_pinjam"]),
            format_rupiah(data["total_biaya"]),
            data["status"],
        ]
        for data in daftar_peminjaman
    ]

    # Lebar tiap kolom = teks terpanjang (header atau isi)
    lebar_kolom = [len(judul) for judul in HEADER_KOLOM]
    for baris in baris_tabel:
        for indeks, isi in enumerate(baris):
            lebar_kolom[indeks] = max(lebar_kolom[indeks], len(isi))

    garis = "+" + "+".join("-" * (lebar + 2) for lebar in lebar_kolom) + "+"

    def cetak_baris(isi_baris):
        sel_terformat = [f" {isi.ljust(lebar)} " for isi, lebar in zip(isi_baris, lebar_kolom)]
        print("|" + "|".join(sel_terformat) + "|")

    print(garis)
    cetak_baris(HEADER_KOLOM)
    print(garis)
    for baris in baris_tabel:
        cetak_baris(baris)
    print(garis)


def tampilkan_ringkasan(ringkasan):
    """Mencetak tiga baris ringkasan di bawah tabel."""
    print(f"Total Biaya Peminjaman       : {format_rupiah(ringkasan['total_biaya'])}")
    print(f"Rata-rata Lama Pinjam        : {ringkasan['rata_rata_lama_pinjam']:.2f} hari")
    print(f"Jumlah Peminjaman Terlambat  : {ringkasan['jumlah_terlambat']}")


def tampilkan_daftar_no_kode(daftar_peminjaman):
    """Mencetak daftar No dan Kode Buku sebagai bahan memilih data."""
    print("\nDaftar Data:")
    for data in daftar_peminjaman:
        print(f"  {data['no']}. {data['kode_buku']} - {data['judul_buku']}")