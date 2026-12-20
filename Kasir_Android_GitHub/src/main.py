"""Aplikasi Kasir Sederhana (versi aplikasi HP) - Kelompok 3.

Dibuat dengan Flet. Aturan hitung ada di logic.py.
"""

import flet as ft

import logic
from logic import Item, rupiah

ANGGOTA = [
    "Ahmad Khusnul Alfiansyah (262355201007)",
    "Aura Aulia (262355201013)",
    "Kevin Aprilliano Darmawan (262355201016)",
]

MERAH = ft.Colors.RED_700
HIJAU = ft.Colors.GREEN_700


class KasirApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.items: list[Item] = []
        self.promo_aktif = False

        # --- kolom input barang
        self.in_nama = ft.TextField(label="Nama barang", dense=True)
        self.in_harga = ft.TextField(
            label="Harga satuan", prefix="Rp ", dense=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            input_filter=ft.NumbersOnlyInputFilter())
        self.in_jumlah = ft.TextField(
            label="Jumlah beli", value="1", dense=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            input_filter=ft.NumbersOnlyInputFilter())
        self.pesan_barang = ft.Text("", color=MERAH, size=13)

        # --- keranjang
        self.daftar = ft.Column(spacing=0)

        # --- promo + ringkasan
        self.in_promo = ft.TextField(
            label="Kode promo (opsional)", dense=True, expand=True,
            capitalization=ft.TextCapitalization.CHARACTERS)
        self.pesan_promo = ft.Text("", size=13)
        self.t_total = ft.Text("Rp0")
        self.t_diskon = ft.Text("Rp0")
        self.t_promo = ft.Text("Rp0")
        self.t_bayar = ft.Text("Rp0", size=24, weight=ft.FontWeight.BOLD,
                               color=ft.Colors.PRIMARY)
        self.label_diskon = ft.Text("Diskon (0%)")

        # --- pembayaran
        self.in_uang = ft.TextField(
            label="Uang pembayaran", prefix="Rp ", dense=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            input_filter=ft.NumbersOnlyInputFilter())
        self.pesan_bayar = ft.Text("", size=13)

        self.bangun()
        self.segarkan()

    # ------------------------------------------------------------------ UI
    def kartu(self, judul: str, isi: list) -> ft.Card:
        return ft.Card(
            content=ft.Container(
                padding=ft.Padding.all(16),
                content=ft.Column(
                    spacing=10,
                    controls=[ft.Text(judul, size=16, weight=ft.FontWeight.BOLD),
                              *isi])))

    def baris_nilai(self, label, nilai) -> ft.Row:
        if isinstance(label, str):
            label = ft.Text(label)
        return ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                      controls=[label, nilai])

    def bangun(self):
        p = self.page
        p.title = "Kasir Sederhana"
        p.theme_mode = ft.ThemeMode.LIGHT
        p.theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)
        p.padding = ft.Padding.all(0)
        p.scroll = ft.ScrollMode.AUTO

        header = ft.Container(
            bgcolor=ft.Colors.INDIGO_700,
            padding=ft.Padding.symmetric(horizontal=20, vertical=28),
            content=ft.Row(spacing=14, controls=[
                ft.Icon(ft.Icons.POINT_OF_SALE, color=ft.Colors.WHITE, size=40),
                ft.Column(spacing=2, controls=[
                    ft.Text("Kasir Sederhana", size=26, weight=ft.FontWeight.BOLD,
                            color=ft.Colors.WHITE),
                    ft.Text("Proyek 3 - Logika dan Algoritma", size=13,
                            color=ft.Colors.WHITE_70)])]))

        kartu_barang = self.kartu("Tambah barang", [
            self.in_nama,
            ft.Row(spacing=10, controls=[
                ft.Container(self.in_harga, expand=2),
                ft.Container(self.in_jumlah, expand=1)]),
            self.pesan_barang,
            ft.Button(content="Tambah ke keranjang",
                      icon=ft.Icons.ADD_SHOPPING_CART, on_click=self.tambah),
        ])

        kartu_keranjang = self.kartu("Keranjang", [self.daftar])

        kartu_ringkasan = self.kartu("Ringkasan", [
            ft.Row(spacing=8, controls=[
                self.in_promo,
                ft.OutlinedButton(content="Pakai", on_click=self.pakai_promo)]),
            self.pesan_promo,
            ft.Divider(height=8),
            self.baris_nilai("Total belanja", self.t_total),
            self.baris_nilai(self.label_diskon, self.t_diskon),
            self.baris_nilai(f"Promo {logic.KODE_PROMO}", self.t_promo),
            ft.Divider(height=8),
            self.baris_nilai(ft.Text("TOTAL BAYAR", weight=ft.FontWeight.BOLD),
                             self.t_bayar),
        ])

        kartu_bayar = self.kartu("Pembayaran", [
            self.in_uang,
            self.pesan_bayar,
            ft.FilledButton(content="Bayar", icon=ft.Icons.PAYMENTS,
                            on_click=self.bayar),
        ])

        footer = ft.Container(
            padding=ft.Padding.symmetric(horizontal=20, vertical=16),
            content=ft.Column(spacing=2, controls=[
                ft.Text("Kelompok 3 - Semester 1", size=12,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.ON_SURFACE_VARIANT),
                *[ft.Text(n, size=12, color=ft.Colors.ON_SURFACE_VARIANT)
                  for n in ANGGOTA]]))

        p.add(
            header,
            ft.Container(
                padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                content=ft.Column(spacing=4, controls=[
                    kartu_barang, kartu_keranjang, kartu_ringkasan, kartu_bayar]),
            ),
            footer,
        )

    # ------------------------------------------------------------- refresh
    def segarkan(self):
        """Gambar ulang keranjang dan ringkasan sesuai data terbaru."""
        self.daftar.controls.clear()
        if not self.items:
            self.daftar.controls.append(
                ft.Text("Keranjang masih kosong.",
                        color=ft.Colors.ON_SURFACE_VARIANT))
        for i, item in enumerate(self.items):
            self.daftar.controls.append(ft.ListTile(
                dense=True, content_padding=ft.Padding.all(0),
                title=ft.Text(item.nama, weight=ft.FontWeight.W_600),
                subtitle=ft.Text(f"{item.jumlah} x {rupiah(item.harga)}"),
                trailing=ft.Row(tight=True, spacing=0, controls=[
                    ft.Text(rupiah(item.subtotal), weight=ft.FontWeight.W_600),
                    ft.IconButton(icon=ft.Icons.DELETE_OUTLINE,
                                  icon_color=MERAH, tooltip="Hapus",
                                  on_click=lambda e, idx=i: self.hapus(idx))])))

        r = logic.hitung(self.items, self.promo_aktif)
        persen = logic.PERSEN_DISKON if r.diskon > 0 else 0
        self.label_diskon.value = f"Diskon ({persen}%)"
        self.t_total.value = rupiah(r.total)
        self.t_diskon.value = "-" + rupiah(r.diskon) if r.diskon else rupiah(0)
        self.t_promo.value = ("-" + rupiah(r.diskon_promo)
                              if r.diskon_promo else rupiah(0))
        self.t_bayar.value = rupiah(r.total_bayar)
        self.page.update()

    # ------------------------------------------------------------ handler
    def tambah(self, e=None):
        nama = (self.in_nama.value or "").strip()
        harga = logic.parse_angka(self.in_harga.value)
        jumlah = logic.parse_angka(self.in_jumlah.value)
        if not nama:
            self.pesan_barang.value = "Nama barang tidak boleh kosong."
        elif harga is None:
            self.pesan_barang.value = "Harga harus angka bulat lebih dari 0."
        elif jumlah is None:
            self.pesan_barang.value = "Jumlah harus angka bulat lebih dari 0."
        else:
            self.items.append(Item(nama, harga, jumlah))
            self.pesan_barang.value = ""
            self.in_nama.value = ""
            self.in_harga.value = ""
            self.in_jumlah.value = "1"
            self.segarkan()
            return
        self.page.update()

    def hapus(self, indeks: int):
        if 0 <= indeks < len(self.items):
            del self.items[indeks]
        self.segarkan()

    def pakai_promo(self, e=None):
        kode = (self.in_promo.value or "").strip()
        if not kode:
            self.promo_aktif = False
            self.pesan_promo.value = "Masukkan kode promo dulu."
            self.pesan_promo.color = MERAH
        elif logic.kode_promo_valid(kode):
            self.promo_aktif = True
            self.pesan_promo.value = (
                f"Kode promo diterima! Tambahan diskon {logic.PERSEN_PROMO}%.")
            self.pesan_promo.color = HIJAU
        else:
            self.promo_aktif = False
            self.pesan_promo.value = "Kode promo tidak valid."
            self.pesan_promo.color = MERAH
        self.segarkan()

    def bayar(self, e=None):
        if not self.items:
            self.pesan_bayar.value = "Keranjang masih kosong."
            self.pesan_bayar.color = MERAH
            self.page.update()
            return
        r = logic.hitung(self.items, self.promo_aktif)
        uang = logic.parse_angka(self.in_uang.value)
        if uang is None:
            self.pesan_bayar.value = "Uang harus angka bulat lebih dari 0."
            self.pesan_bayar.color = MERAH
        elif uang < r.total_bayar:
            self.pesan_bayar.value = (
                f"Uang kurang {rupiah(r.total_bayar - uang)}. "
                "Masukkan uang pembayaran lagi.")
            self.pesan_bayar.color = MERAH
        else:
            self.pesan_bayar.value = ""
            self.tampilkan_struk(r, uang)
            return
        self.page.update()

    def tampilkan_struk(self, ringkasan, uang):
        struk = logic.buat_struk(self.items, ringkasan, uang, self.promo_aktif)
        self.dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Pembayaran berhasil"),
            content=ft.Text(struk, font_family="monospace", size=12,
                            selectable=True),
            actions=[ft.FilledButton(content="Transaksi baru",
                                     on_click=self.transaksi_baru)])
        self.page.show_dialog(self.dialog)

    def transaksi_baru(self, e=None):
        self.page.pop_dialog()
        self.items.clear()
        self.promo_aktif = False
        self.in_promo.value = ""
        self.pesan_promo.value = ""
        self.in_uang.value = ""
        self.pesan_bayar.value = ""
        self.segarkan()


def main(page: ft.Page):
    KasirApp(page)


if __name__ == "__main__":
    ft.run(main)
