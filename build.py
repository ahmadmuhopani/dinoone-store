import os, re
from urllib.parse import quote_plus
WA="6285167312051"
SITE="https://SITE_URL"
def wa(t): return f"https://wa.me/{WA}?text={quote_plus(t)}"
SHOPEE="https://shopee.co.id/dinoonestore"; TOKPED="https://www.tokopedia.com/dinooneshop"; COLL="https://collshp.com/dinoone"; IG="https://www.instagram.com/dinoone.store/"
SPRITE=open('/tmp/w/web/index.html').read()
SPRITE=SPRITE[SPRITE.index('<svg width="0"'):SPRITE.index('</svg>',SPRITE.index('<svg width="0"'))+6]
def ic(n): return f'<div class="ic"><svg aria-hidden="true"><use href="#i-{n}"/></svg></div>'
NAV=[("/","Beranda"),("/kaos/","Kaos"),("/topi/","Topi"),("/hoodie-jaket/","Hoodie dan jaket"),("/cetak-dtf/","Cetak DTF")]
def nav(cur,cls=""):
    a="".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'<nav class="main {cls}" aria-label="Menu utama">{a}</nav>'
def page(path,title,desc,body,crumb=None,jsonld=False):
    url=SITE+path
    ld=''
    if jsonld:
        ld=f'''<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Dino One Store","url":"{SITE}/","logo":"{SITE}/assets/images/logo.png","telephone":"+{WA}","address":{{"@type":"PostalAddress","addressLocality":"Depok","addressCountry":"ID"}},"sameAs":["{IG}","{SHOPEE}","{TOKPED}"]}}</script>'''
    cr=''
    if crumb: cr=f'<div class="crumb"><a href="/">Beranda</a> / {crumb}</div>'
    return f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#061a89">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="id_ID"><meta property="og:site_name" content="Dino One Store">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/images/og.jpg"><meta property="og:image:alt" content="Dino One Store, sablon dan bordir">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{SITE}/assets/images/og.jpg">
<link rel="icon" href="/assets/images/logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=DM+Sans:wght@400;500;700&display=swap">
<link rel="stylesheet" href="/assets/css/style.css">
{ld}
</head>
<body>
{SPRITE}
<a class="skip" href="#main">Lewati ke konten utama</a>
<div class="wrap">
 <header class="top">
  <a class="brand" href="/"><img src="/assets/images/logo.webp" alt="" width="44" height="44">Dino One Store</a>
  {nav(path,"desk")}
  <div style="display:flex;gap:10px;align-items:center">
   <a class="btn main" href="{wa('Halo Dino One Store, saya mau tanya.')}" target="_blank" rel="noopener">WhatsApp</a>
   <details class="menu"><summary>Menu</summary>{nav(path)}</details>
  </div>
 </header>
 {cr}
 <main id="main">
{body}
 </main>
 <footer>
  <div class="fgrid">
   <div><a class="brand" href="/"><img src="/assets/images/logo.webp" alt="" width="40" height="40">Dino One Store</a><p style="margin:10px 0 0;max-width:28em">Sablon DTF dan bordir untuk kaos, topi, hoodie, dan jaket. Depok. Ingat sablon, ingat Dino One.</p></div>
   <div><h4>Jelajahi</h4><ul><li><a href="/kaos/">Custom kaos</a></li><li><a href="/topi/">Topi baseball, jaring, bordir</a></li><li><a href="/hoodie-jaket/">Hoodie dan jaket zipper</a></li><li><a href="/cetak-dtf/">Cetak DTF PET film</a></li></ul></div>
   <div><h4>Kontak dan toko</h4><ul><li><a href="{wa('Halo Dino One Store, saya mau tanya.')}" target="_blank" rel="noopener">WhatsApp 0851-6731-2051</a></li><li><a href="{IG}" target="_blank" rel="noopener">Instagram @dinoone.store</a></li><li><a href="{SHOPEE}" target="_blank" rel="noopener">Shopee</a></li><li><a href="{TOKPED}" target="_blank" rel="noopener">Tokopedia</a></li><li><a href="{COLL}" target="_blank" rel="noopener">Rekomendasi produk</a></li></ul></div>
  </div>
  <div class="copy">© 2026 Dino One Store. Cetak film DTF dan bordir dikerjakan bersama mitra produksi.</div>
 </footer>
</div>
<a class="btn main wafloat" href="{wa('Halo Dino One Store, saya mau tanya.')}" target="_blank" rel="noopener" aria-label="Chat admin lewat WhatsApp">Chat admin</a>
</body>
</html>
'''
def facts(items): return '<ul class="facts">'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'
def end(text,msg,h="Mau custom? Chat admin dulu."):
    return f'''<div class="end"><div><h2>{h}</h2><p>{text}</p></div><div class="cta"><a class="btn main" href="{wa(msg)}" target="_blank" rel="noopener">Chat WhatsApp</a><a class="btn ghost" style="color:var(--on-ink);border-color:var(--on-ink)" href="{SHOPEE}" target="_blank" rel="noopener">Buka Shopee</a></div></div>'''
def svc(icon,title,text,items,href,link,wide=False):
    return f'<article class="svc{" wide" if wide else ""}">{ic(icon)}<h3>{title}</h3><p>{text}</p>{facts(items)}<a class="more" href="{href}">{link} →</a></article>'
def write(path,html):
    d='public'+path
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(html)

# ---------- BERANDA
steps='''<ol class="steps"><li><b>Chat admin dulu</b><span>Sebutkan produk, jumlah, dan kegunaannya.</span></li><li><b>Kirim desain</b><span>Punya desain sendiri atau pakai jasa desain gratis, asal tidak rumit.</span></li><li><b>Pilih ukuran dan area</b><span>Sebut angkanya dalam cm dan posisinya, atau kirim foto referensi.</span></li><li><b>Checkout</b><span>Lanjut checkout sesuai arahan admin.</span></li></ol>'''
faq=[("Berapa lama pengerjaan?","Kaos 1 sampai 3 hari kerja sejak desain disetujui. Hoodie 1 hari jadi, maksimal 2 hari. Untuk produk lain, tanya admin."),
("Ada minimal order?","Hoodie tidak ada minimal order. Topi baseball mulai 2 pcs, bordir topi satuan mulai 2 pcs dan grosir minimal 12 pcs. Kaos bisa satuan."),
("Bagaimana menentukan ukuran logo?","Sebut angkanya dalam senti, misalnya 15x20, lalu sebut posisinya dari bawah kerah. Bisa juga kirim foto kaos referensi. Area sablon DTF kaos 10x10 sampai 28x40 cm."),
("Bagaimana memasang sablon DTF dengan setrika?","Tempel PET film dengan gambar menghadap kain. Setrika 160°C, tekan 5 sampai 10 detik tanpa digosok, lalu diamkan sampai adem dan lepas pelapisnya. Balik pelapis, tekan lagi 5 detik. Suhu dan waktu bisa berbeda tiap bahan."),
("Boleh pakai logo merek lain?","Tidak. Gunakan desain orisinal milikmu sendiri."),
("Ukuran kaos apa saja yang tersedia?","Cek ukuran ke admin dulu. Pilihan ukuran dan warna bisa berbeda tiap produk.")]
def faqhtml(): return '<div class="faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)+'</div>'
home=f'''
 <div class="hero" id="atas">
  <div>
   <p class="eyebrow">Sablon DTF dan bordir · Depok</p>
   <h1>Sablon? <em>Dino One</em> aja!</h1>
   <p class="lead">Tujuh layanan untuk kaos, topi, hoodie, dan jaket. Kirim desainmu, pilih ukuran dan area, kami cetak. Satuan pun bisa.</p>
   <div class="cta"><a class="btn main" href="#layanan">Lihat 7 layanan</a><a class="btn ghost" href="#cara-order">Cara order</a></div>
  </div>
  <div class="proof">
   <svg class="reg a" aria-hidden="true"><use href="#i-reg"/></svg><svg class="reg b" aria-hidden="true"><use href="#i-reg"/></svg><svg class="reg c" aria-hidden="true"><use href="#i-reg"/></svg><svg class="reg d" aria-hidden="true"><use href="#i-reg"/></svg>
   <img class="m" src="/assets/images/maskot.webp" alt="Karakter Dino One Store mengenakan jaket varsity dan menunjuk ke atas" width="380" height="600" fetchpriority="high">
   <div class="tag">Ingat sablon, ingat Dino One.</div>
  </div>
 </div>
 <section id="layanan"><div class="sh"><h2>7 layanan Dino One Store</h2><p>Fakta di tiap kartu mengikuti listing toko. Harga dan pilihan lengkap ada di Shopee, tanya admin kalau masih ragu.</p></div>
 <div class="grid">
  {svc("film","Cetak sablon DTF (PET film)","Hasil cetak DTF di PET film saja, untuk kamu pasang sendiri dengan setrika.",["Ukuran dari 4x9 cm sampai A3","Logo, gambar, atau tulisan","Dipasang di rumah: 160°C, tekan 5 sampai 10 detik"],"/cetak-dtf/","Lihat cara pasang")}
  {svc("tee","Custom kaos sablon DTF","Kaos satuan dengan desain sendiri. Cocok untuk komunitas, kantor, keluarga, atau kaos kembaran.",["Cotton combed 24s","Area sablon 10x10 sampai 28x40 cm","Produksi 1 sampai 3 hari kerja sejak desain disetujui","Jasa desain gratis, asal tidak rumit"],"/kaos/","Detail kaos",True)}
  {svc("cap","Custom topi baseball DTF","Topi baseball sablon DTF full warna, logo bebas.",["Mulai 2 pcs, 11 pilihan warna topi","Nama atau tulisan dikirim maksimal 6 jam setelah checkout","Jika tidak dikirim, topi dikirim polos"],"/topi/","Detail topi")}
  {svc("trucker","Custom topi jaring (trucker)","Topi trucker jaring sablon DTF, dari satuan, eceran, sampai grosir.",["Kirim gambar ke chat (PNG transparan)","Pilih warna topi ke admin","Admin konfirmasi desain sebelum dikerjakan"],"/topi/#trucker","Detail topi")}
  {svc("hood","Custom jaket hoodie","Hoodie sablon DTF satuan atau lusinan, tanpa minimal order.",["Cotton fleece 240 gsm","30 pilihan warna polos","Pengerjaan 1 hari jadi, maksimal 2 hari"],"/hoodie-jaket/","Detail hoodie")}
  {svc("zip","Custom jaket zipper","Jaket sweater zipper sablon DTF.",["Cotton fleece 240 gsm, 25 pilihan warna","Dada maksimal 10x10 cm, belakang maksimal 24x28 cm","Bisa kombinasi sampai 4 sisi"],"/hoodie-jaket/#zipper","Detail jaket")}
  {svc("stitch","Custom topi baseball bordir","Bordir logo di topi baseball, dikerjakan bersama mitra produksi kami.",["Satuan mulai 2 pcs, grosir minimal 12 pcs","11 pilihan warna topi","Desain dikirim maksimal 6 jam setelah checkout"],"/topi/#bordir","Detail bordir")}
  <article class="svc help"><h3>Belum yakin pilih yang mana?</h3><p>Ceritakan kebutuhanmu ke admin. Kami bantu pilih produk, ukuran, dan area sablon.</p><a class="btn" href="{wa('Halo Dino One Store, saya bingung pilih produk. Boleh dibantu?')}" target="_blank" rel="noopener">Chat admin dulu</a></article>
 </div></section>
 <section id="cara-order"><div class="sh"><h2>Cara order</h2><p>Empat langkah, dimulai dari chat admin.</p></div>{steps}<p class="note">Pakai desain orisinal. Jangan menjiplak logo atau merek orang lain.</p></section>
 <section id="tanya"><div class="sh"><h2>Pertanyaan umum</h2></div>{faqhtml()}</section>
 {end("Link toko juga ada di bio Instagram @dinoone.store.","Halo Dino One Store, saya mau tanya.")}
'''
write('/',page('/',"Dino One Store | Sablon DTF dan Bordir Depok","Sablon DTF dan bordir untuk kaos, topi, hoodie, dan jaket di Depok. Satuan pun bisa. Chat admin dulu lewat WhatsApp.",home,jsonld=True))

# ---------- KAOS
kaos=f'''
 <div class="page-hero"><p class="eyebrow">Layanan 02</p><h1>Custom kaos <em>sablon DTF</em></h1><p class="lead">Kaos satuan dengan desain sendiri. Cocok untuk komunitas, kantor, keluarga, atau kaos kembaran. Kirim desainnya, kami cetak.</p><div class="cta"><a class="btn main" href="{wa('Halo Dino One Store, saya mau custom kaos sablon DTF.')}" target="_blank" rel="noopener">Pesan lewat WhatsApp</a><a class="btn ghost" href="{SHOPEE}" target="_blank" rel="noopener">Lihat di Shopee</a></div></div>
 <section><div class="sh"><h2>Yang perlu kamu tahu</h2></div><div class="cols2">
  <div class="card"><h3>Bahan dan area</h3>{facts(["Cotton combed 24s","Area sablon 10x10 sampai 28x40 cm","Area kecil mulai 4x9 cm, tanya admin dulu produknya"])}</div>
  <div class="card"><h3>Pengerjaan</h3>{facts(["Produksi 1 sampai 3 hari kerja sejak desain disetujui","Jasa desain gratis, asal tidak rumit","Bisa satuan"])}</div></div></section>
 <section id="ukuran-logo"><div class="sh"><h2>Menentukan ukuran logo</h2><p>Kata "gedein dikit" tiap orang beda. Sebut angkanya supaya hasilnya sesuai bayangan.</p></div>
  <div class="cols3"><div class="card"><h3>Sebut angkanya</h3><p>Tulis ukuran dalam senti, misalnya 15x20.</p></div><div class="card"><h3>Sebut posisinya</h3><p>Hitung dari bawah kerah, misalnya 8 cm dari kerah.</p></div><div class="card"><h3>Atau kirim foto</h3><p>Foto kaos referensi dengan tanda ukuran dan posisi.</p></div></div>
  <p style="margin:18px 0 10px"><b>Pilihan area sablon DTF:</b></p><div class="chips"><span class="chip">10x10 cm</span><span class="chip">10x15 cm · A6</span><span class="chip">15x15 cm</span><span class="chip">15x20 cm · A5</span><span class="chip">21x29 cm · A4</span><span class="chip">28x40 cm · A3</span></div>
  <p class="note">Area 28x40 cm tidak muat di kaos ukuran anak. Tanya admin untuk ukuran yang cocok.</p></section>
 <section id="kembaran"><div class="sh"><h2>Kaos kembaran, ukuran beda</h2></div><div class="cols2"><div class="card"><h3>Satu desain, ukuran sesuai tiap orang</h3><p>Satu desain bisa dicetak di kaos dengan ukuran berbeda, jadi tiap orang memakai ukuran yang pas. Ada ukuran anak sampai dewasa.</p><p>Cek ukuran dan warna ke admin dulu, karena pilihan bisa berbeda tiap produk.</p></div><div class="card"><h3>Cara pesan kembaran</h3><ol style="margin:0;padding-left:1.2em"><li>Kirim desain ke admin.</li><li>Sebutkan jumlah orang dan ukuran masing-masing.</li><li>Pilih warna kaos.</li><li>Checkout sesuai arahan admin.</li></ol></div></div></section>
 <section><div class="sh"><h2>Cara order</h2></div>{steps}<p class="note">Pakai desain orisinal. Jangan menjiplak logo atau merek orang lain.</p></section>
 {end("Sebut jumlah, ukuran logo, dan posisinya. Admin bantu cek desainmu.","Halo Dino One Store, saya mau custom kaos sablon DTF.")}
'''
write('/kaos/',page('/kaos/',"Custom Kaos Sablon DTF Satuan | Dino One Store","Custom kaos sablon DTF satuan, cotton combed 24s, area sablon 10x10 sampai 28x40 cm, produksi 1 sampai 3 hari kerja. Chat admin dulu.",kaos,"Custom kaos"))

# ---------- TOPI
topi=f'''
 <div class="page-hero"><p class="eyebrow">Layanan 03, 04, dan 07</p><h1>Custom topi, <em>sablon dan bordir</em></h1><p class="lead">Topi baseball sablon DTF, topi jaring (trucker), dan topi baseball bordir. Pilih tekniknya, kirim logomu.</p><div class="cta"><a class="btn main" href="{wa('Halo Dino One Store, saya mau custom topi.')}" target="_blank" rel="noopener">Pesan lewat WhatsApp</a><a class="btn ghost" href="#bandingkan">Bandingkan</a></div></div>
 <section id="baseball"><div class="sh"><h2>Topi baseball sablon DTF</h2></div><div class="card"><p>Topi baseball sablon DTF full warna, logo bebas.</p>{facts(["Mulai 2 pcs, 11 pilihan warna topi","Nama atau tulisan dikirim maksimal 6 jam setelah checkout","Jika tidak dikirim, topi dikirim polos"])}<p style="margin-top:14px"><a class="btn main" href="{wa('Halo Dino One Store, saya mau custom topi baseball sablon DTF.')}" target="_blank" rel="noopener">Pesan topi baseball</a></p></div></section>
 <section id="trucker"><div class="sh"><h2>Topi jaring (trucker) sablon DTF</h2></div><div class="card"><p>Topi trucker jaring sablon DTF, dari satuan, eceran, sampai grosir. Banyak pilihan warna topi.</p><ol style="margin:0 0 14px;padding-left:1.2em"><li>Kirim gambar ke chat (PNG transparan).</li><li>Chat admin untuk memilih warna topi.</li><li>Admin konfirmasi desain.</li><li>Checkout sesuai arahan admin.</li></ol><a class="btn main" href="{wa('Halo Dino One Store, saya mau custom topi jaring (trucker).')}" target="_blank" rel="noopener">Pesan topi trucker</a></div></section>
 <section id="bordir"><div class="sh"><h2>Topi baseball bordir</h2><p>Dikerjakan bersama mitra produksi kami.</p></div><div class="card"><p>Bordir logo custom di topi baseball.</p>{facts(["Satuan mulai 2 pcs, grosir minimal 12 pcs","11 pilihan warna topi","Desain dikirim maksimal 6 jam setelah checkout"])}<p style="margin-top:14px"><a class="btn main" href="{wa('Halo Dino One Store, saya mau custom topi baseball bordir.')}" target="_blank" rel="noopener">Pesan topi bordir</a></p></div></section>
 <section id="bandingkan"><div class="sh"><h2>Bandingkan</h2><p>Ringkasan dari listing toko. Detail lain tanya admin.</p></div><div class="tbl"><table><thead><tr><th>Jenis</th><th>Teknik</th><th>Jumlah</th><th>Warna topi</th><th>Catatan</th></tr></thead><tbody>
  <tr><td>Topi baseball</td><td>Sablon DTF full warna</td><td>Mulai 2 pcs</td><td>11 pilihan</td><td>Nama dikirim maksimal 6 jam setelah checkout</td></tr>
  <tr><td>Topi jaring (trucker)</td><td>Sablon DTF</td><td>Satuan, eceran, grosir</td><td>Banyak pilihan</td><td>Kirim gambar PNG transparan</td></tr>
  <tr><td>Topi baseball bordir</td><td>Bordir</td><td>Satuan mulai 2 pcs, grosir minimal 12 pcs</td><td>11 pilihan</td><td>Dikerjakan bersama mitra, desain maksimal 6 jam setelah checkout</td></tr></tbody></table></div></section>
 {end("Sebut jenis topi, jumlah, dan logomu.","Halo Dino One Store, saya mau custom topi.")}
'''
write('/topi/',page('/topi/',"Custom Topi Baseball, Trucker, dan Bordir | Dino One Store","Custom topi baseball sablon DTF mulai 2 pcs, topi jaring trucker, dan topi baseball bordir. 11 pilihan warna. Chat admin dulu.",topi,"Custom topi"))

# ---------- HOODIE & JAKET
hj=f'''
 <div class="page-hero"><p class="eyebrow">Layanan 05 dan 06</p><h1>Hoodie dan <em>jaket zipper</em></h1><p class="lead">Jaket hoodie dan jaket sweater zipper sablon DTF. Bahan cotton fleece 240 gsm.</p><div class="cta"><a class="btn main" href="{wa('Halo Dino One Store, saya mau custom jaket.')}" target="_blank" rel="noopener">Pesan lewat WhatsApp</a><a class="btn ghost" href="#bandingkan">Bandingkan</a></div></div>
 <section id="hoodie"><div class="sh"><h2>Custom jaket hoodie</h2></div><div class="card"><p>Hoodie sablon DTF satuan atau lusinan, tanpa minimal order.</p>{facts(["Cotton fleece 240 gsm","30 pilihan warna polos","Pengerjaan 1 hari jadi, maksimal 2 hari"])}<p style="margin-top:14px"><a class="btn main" href="{wa('Halo Dino One Store, saya mau custom jaket hoodie.')}" target="_blank" rel="noopener">Pesan hoodie</a></p></div></section>
 <section id="zipper"><div class="sh"><h2>Custom jaket zipper</h2></div><div class="card"><p>Jaket sweater zipper sablon DTF.</p>{facts(["Cotton fleece 240 gsm","25 pilihan warna","Area dada maksimal 10x10 cm, belakang maksimal 24x28 cm","Bisa kombinasi sampai 4 sisi"])}<p style="margin-top:14px"><a class="btn main" href="{wa('Halo Dino One Store, saya mau custom jaket zipper.')}" target="_blank" rel="noopener">Pesan jaket zipper</a></p></div></section>
 <section id="bandingkan"><div class="sh"><h2>Bandingkan</h2></div><div class="tbl"><table><thead><tr><th>Jenis</th><th>Bahan</th><th>Warna</th><th>Area sablon</th><th>Catatan</th></tr></thead><tbody>
  <tr><td>Hoodie</td><td>Cotton fleece 240 gsm</td><td>30 pilihan</td><td>Tanya admin</td><td>Tanpa minimal order, 1 hari jadi, maksimal 2 hari</td></tr>
  <tr><td>Jaket zipper</td><td>Cotton fleece 240 gsm</td><td>25 pilihan</td><td>Dada maksimal 10x10 cm, belakang maksimal 24x28 cm</td><td>Kombinasi sampai 4 sisi</td></tr></tbody></table></div></section>
 {end("Sebut jenis jaket, jumlah, warna, dan sisi yang mau disablon.","Halo Dino One Store, saya mau custom jaket.")}
'''
write('/hoodie-jaket/',page('/hoodie-jaket/',"Custom Hoodie dan Jaket Zipper Sablon DTF | Dino One Store","Custom jaket hoodie tanpa minimal order dan jaket zipper sablon DTF, cotton fleece 240 gsm. Chat admin dulu.",hj,"Hoodie dan jaket"))

# ---------- CETAK DTF
dtf=f'''
 <div class="page-hero"><p class="eyebrow">Layanan 01</p><h1>Cetak sablon DTF <em>PET film</em></h1><p class="lead">Hasil cetak DTF di PET film saja, untuk kamu pasang sendiri dengan setrika. Bisa logo, gambar, atau tulisan.</p><div class="cta"><a class="btn main" href="{wa('Halo Dino One Store, saya mau pesan cetak DTF PET film.')}" target="_blank" rel="noopener">Pesan lewat WhatsApp</a><a class="btn ghost" href="#cara-pasang">Cara pasang</a></div></div>
 <section><div class="sh"><h2>Yang perlu kamu tahu</h2></div><div class="card">{facts(["Ukuran dari 4x9 cm sampai A3","Logo, gambar, atau tulisan","Dipasang sendiri dengan setrika","Tanya admin untuk produk dan ukuran yang cocok"])}</div></section>
 <section id="cara-pasang"><div class="sh"><h2>Cara pasang dengan setrika</h2><p>Suhu dan waktu bisa berbeda tiap bahan.</p></div>
  <ol class="steps"><li><b>Tempel</b><span>Letakkan PET film di kain, gambar menghadap kain.</span></li><li><b>Setrika</b><span>160°C, tekan 5 sampai 10 detik. Jangan digosok.</span></li><li><b>Diamkan</b><span>Tunggu sampai adem.</span></li><li><b>Lepas pelapis</b><span>Lepas pelapis PET film pelan-pelan.</span></li><li><b>Balik pelapis</b><span>Taruh pelapis di atas gambar, tekan lagi 5 detik.</span></li></ol></section>
 {end("Sebut ukuran dan jumlah yang kamu butuh.","Halo Dino One Store, saya mau pesan cetak DTF PET film.")}
'''
write('/cetak-dtf/',page('/cetak-dtf/',"Cetak Sablon DTF PET Film dan Cara Pasang | Dino One Store","Cetak sablon DTF PET film ukuran 4x9 cm sampai A3 untuk dipasang sendiri dengan setrika. Cara pasang 160°C, tekan 5 sampai 10 detik.",dtf,"Cetak DTF PET film"))

# ---------- 404, robots, sitemap
open('public/404.html','w').write(page('/404.html',"Halaman tidak ditemukan | Dino One Store","Halaman yang kamu cari tidak ada.",'<div class="page-hero"><h1>Halaman <em>tidak ada</em></h1><p class="lead">Coba kembali ke beranda atau chat admin.</p><div class="cta"><a class="btn main" href="/">Ke beranda</a></div></div>'))
open('public/robots.txt','w').write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
urls=['/','/kaos/','/topi/','/hoodie-jaket/','/cetak-dtf/']
open('public/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in urls)+'</urlset>\n')
print('built')
