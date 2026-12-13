# Dino One Store (situs statis)

Situs satu beranda dan empat halaman layanan untuk Dino One Store. Tanpa framework dan tanpa langkah build.
Semua file situs ada di folder `public/`. Konfigurasi Cloudflare ada di `wrangler.jsonc`.

## Isi
- `/` beranda: 7 layanan, cara order, pertanyaan umum
- `/kaos/`, `/topi/`, `/hoodie-jaket/`, `/cetak-dtf/`
- Tombol WhatsApp ke 0851-6731-2051 (pesan terisi otomatis per produk)
- Tautan toko: Shopee, Tokopedia, collshp, Instagram

## Pasang lewat GitHub dan Cloudflare
1. Buat repo baru di GitHub (misalnya `dinoone-store`), lalu unggah seluruh isi folder ini.
2. Buka dash.cloudflare.com, menu **Workers & Pages**, pilih **Create**, lalu **Import a repository**.
3. Pilih repo tadi. Nama proyek `dinoone-store` (sama dengan `name` di `wrangler.jsonc`).
4. Kolom build command dikosongkan. Deploy command: `npx wrangler deploy`.
5. Setelah selesai, alamatnya `https://dinoone-store.<nama-akun>.workers.dev`.
6. Jalankan `python3 set-domain.py https://alamat-itu` lalu commit dan push, supaya canonical, sitemap, dan gambar pratinjau memakai alamat yang benar.

Domain sendiri: di proyek Workers, buka **Settings, Domains & Routes, Add, Custom domain**.

## Mengubah isi
Halaman dibuat dari `build.py` (`python3 build.py` menulis ulang folder `public/`). File HTML juga bisa diedit langsung.
Jangan menaruh harga, diskon, atau testimoni tanpa data resmi dari listing.
