# ============================================================
# fitur_crud.py
# Deskripsi: Logika fitur Create, Read, Update, dan Delete
# ============================================================

from excel_handler import baca_semua_peminjaman, simpan_semua_peminjaman
from perhitungan import buat_data_peminjaman, hitung_ringkasan, renumber_peminjaman
from tampilan import (
    tampilkan_daftar_no_kode,
    tampilkan_ringkasan,
    tampilkan_tabel_peminjaman,
)


def minta_teks_wajib(pertanyaan):
    """Meminta input teks dan mengulang sampai tidak kosong."""
    while True:
        isian = input(pertanyaan).strip()
        if isian != "":
            return isian
        print("[ERROR] Input tidak boleh kosong. Silakan ulangi.")


def minta_lama_pinjam(pertanyaan):
    """Meminta lama pinjam; harus bilangan bulat >= 1, ulang jika salah."""
    while True:
        isian = input(pertanyaan).strip()
        try:
            lama_pinjam = int(isian)
        except ValueError:
            print("[ERROR] Lama Pinjam harus berupa angka bulat. Silakan ulangi.")
            continue
        if lama_pinjam < 1:
            print("[ERROR] Lama Pinjam minimal 1 hari. Silakan ulangi.")
            continue
        return lama_pinjam


def minta_konfirmasi(pertanyaan):
    """Meminta konfirmasi y/n; return True jika pengguna menjawab y."""
    while True:
        jawaban = input(pertanyaan).strip().lower()
        if jawaban in ("y", "n"):
            return jawaban == "y"
        print("[ERROR] Ketik 'y' atau 'n'.")


def pilih_data_berdasarkan_no(daftar_peminjaman):
    """Menampilkan daftar lalu meminta No; return data terpilih atau None jika batal."""
    tampilkan_daftar_no_kode(daftar_peminjaman)
    isian = input("\nPilih No data (ENTER untuk batal): ").strip()
    if isian == "":
        print("[INFO] Dibatalkan.")
        return None
    try:
        nomor_dipilih = int(isian)
    except ValueError:
        print("[ERROR] No harus berupa angka.")
        return None
    for data in daftar_peminjaman:
        if data["no"] == nomor_dipilih:
            return data
    print(f"[ERROR] Data dengan No {nomor_dipilih} tidak ditemukan.")
    return None


def tambah_peminjaman():
    """CREATE: menambah satu atau beberapa data peminjaman baru ke Excel."""
    print("\n--- TAMBAH PEMINJAMAN ---")
    print("(Ketik 'selesai' pada Kode Buku untuk berhenti)")
    daftar_peminjaman = baca_semua_peminjaman()  # data lama dimuat, tidak ditimpa
    jumlah_ditambah = 0

    while True:
        kode_buku = input("\nKode Buku    : ").strip()
        if kode_buku.lower() == "selesai":
            break
        if kode_buku == "":
            print("[ERROR] Kode Buku tidak boleh kosong.")
            continue

        judul_buku = minta_teks_wajib("Judul Buku   : ")
        peminjam = minta_teks_wajib("Peminjam     : ")
        lama_pinjam = minta_lama_pinjam("Lama Pinjam (hari): ")

        data_baru = buat_data_peminjaman(
            len(daftar_peminjaman) + 1, kode_buku, judul_buku, peminjam, lama_pinjam
        )
        daftar_peminjaman.append(data_baru)
        if simpan_semua_peminjaman(daftar_peminjaman):
            jumlah_ditambah += 1
            print(f"[SUKSES] Tercatat -> Biaya: Rp {data_baru['total_biaya']:,} | "
                  f"Status: {data_baru['status']}".replace(",", "."))
        else:
            daftar_peminjaman.pop()  # batalkan jika gagal simpan
            break

    print(f"\n[INFO] {jumlah_ditambah} data berhasil ditambahkan.")


def lihat_peminjaman():
    """READ: menampilkan seluruh data dan ringkasan di terminal."""
    print("\n--- DATA PEMINJAMAN ---")
    daftar_peminjaman = baca_semua_peminjaman()
    if len(daftar_peminjaman) == 0:
        print("[INFO] Belum ada data peminjaman. Silakan tambah data terlebih dahulu.")
        return
    tampilkan_tabel_peminjaman(daftar_peminjaman)
    tampilkan_ringkasan(hitung_ringkasan(daftar_peminjaman))


def ubah_peminjaman():
    """UPDATE: mengubah field data peminjaman terpilih (ENTER = tidak diubah)."""
    print("\n--- UBAH DATA PEMINJAMAN ---")
    daftar_peminjaman = baca_semua_peminjaman()
    if len(daftar_peminjaman) == 0:
        print("[INFO] Belum ada data peminjaman yang bisa diubah.")
        return

    data_terpilih = pilih_data_berdasarkan_no(daftar_peminjaman)
    if data_terpilih is None:
        return

    print("\n(Tekan ENTER tanpa mengetik untuk tidak mengubah field)")
    kode_baru = input(f"Kode Buku [{data_terpilih['kode_buku']}]: ").strip()
    judul_baru = input(f"Judul Buku [{data_terpilih['judul_buku']}]: ").strip()
    peminjam_baru = input(f"Peminjam [{data_terpilih['peminjam']}]: ").strip()

    lama_pinjam_baru = data_terpilih["lama_pinjam"]
    while True:
        isian_lama = input(f"Lama Pinjam [{data_terpilih['lama_pinjam']}]: ").strip()
        if isian_lama == "":
            break
        try:
            lama_pinjam_baru = int(isian_lama)
        except ValueError:
            print("[ERROR] Lama Pinjam harus berupa angka bulat. Silakan ulangi.")
            continue
        if lama_pinjam_baru < 1:
            print("[ERROR] Lama Pinjam minimal 1 hari. Silakan ulangi.")
            lama_pinjam_baru = data_terpilih["lama_pinjam"]
            continue
        break

    if not minta_konfirmasi("\nSimpan perubahan? (y/n): "):
        print("[INFO] Perubahan dibatalkan.")
        return

    # Terapkan perubahan lalu hitung ulang biaya & status lewat data baru
    indeks = daftar_peminjaman.index(data_terpilih)
    daftar_peminjaman[indeks] = buat_data_peminjaman(
        data_terpilih["no"],
        kode_baru or data_terpilih["kode_buku"],
        judul_baru or data_terpilih["judul_buku"],
        peminjam_baru or data_terpilih["peminjam"],
        lama_pinjam_baru,
    )
    if simpan_semua_peminjaman(daftar_peminjaman):
        print("[SUKSES] Data berhasil diubah.")


def hapus_peminjaman():
    """DELETE: menghapus data terpilih lalu renumber kolom No."""
    print("\n--- HAPUS DATA PEMINJAMAN ---")
    daftar_peminjaman = baca_semua_peminjaman()
    if len(daftar_peminjaman) == 0:
        print("[INFO] Belum ada data peminjaman yang bisa dihapus.")
        return

    data_terpilih = pilih_data_berdasarkan_no(daftar_peminjaman)
    if data_terpilih is None:
        return

    if not minta_konfirmasi(
        f"Yakin hapus '{data_terpilih['kode_buku']} - {data_terpilih['judul_buku']}'? (y/n): "
    ):
        print("[INFO] Penghapusan dibatalkan.")
        return

    daftar_peminjaman.remove(data_terpilih)
    renumber_peminjaman(daftar_peminjaman)  # No kembali berurutan 1, 2, 3, ...
    if simpan_semua_peminjaman(daftar_peminjaman):
        print("[SUKSES] Data berhasil dihapus dan nomor diurutkan ulang.")