"""Dasbor Laporan Hasil Bisnis Bibit Data (Desember 2026).

Jalankan:  streamlit run app.py
"""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

NAVY = "#14284B"
GREEN = "#17603F"
SAGE = "#85B09A"
SLATE = "#94A3B8"
RED = "#B4412F"
AMBER = "#C98A1B"

st.set_page_config(
    page_title="Bibit Data | Laporan Hasil Bisnis",
    page_icon="🌱",
    layout="wide",
)

st.markdown(
    f"""
    <style>
      h1, h2, h3 {{ color: {NAVY}; }}
      .block-container {{ padding-top: 2rem; max-width: 1200px; }}
      .callout {{
        border-left: 5px solid {GREEN}; background: #F2F6F4;
        padding: 0.9rem 1.1rem; border-radius: 4px; margin: 0.5rem 0 1rem 0;
      }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------- utilitas
def rp(nilai: float) -> str:
    """Format angka ke rupiah dengan pemisah titik: 1250000 -> Rp1.250.000."""
    teks = f"{abs(nilai):,.0f}".replace(",", ".")
    return f"-Rp{teks}" if nilai < 0 else f"Rp{teks}"


def callout(teks: str) -> None:
    st.markdown(f'<div class="callout">{teks}</div>', unsafe_allow_html=True)


def tata_grafik(fig: go.Figure, tinggi: int = 380) -> go.Figure:
    fig.update_layout(
        height=tinggi,
        margin=dict(l=10, r=10, t=50, b=10),
        font=dict(size=13),
        plot_bgcolor="white",
        legend=dict(orientation="h", y=-0.15),
    )
    fig.update_yaxes(gridcolor="#E5E7EB")
    return fig


# ------------------------------------------------------------------- data
TARIF_PILOT = 100_000
BIAYA_BULANAN = 175_000
KLIEN_2027 = [4, 5, 6, 7, 7, 8, 8, 9, 10, 10, 11, 12]
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]

BEBAN = pd.DataFrame(
    [
        ("Internet & paket data", "Komunikasi WhatsApp, riset data, dan pengiriman laporan", 100_000),
        ("Cadangan tak terduga", "Administrasi, cetak dokumen, dan kebutuhan teknis", 50_000),
        ("Transportasi", "Kunjungan lapangan ke lokasi klien dengan sepeda motor", 25_000),
    ],
    columns=["Pos", "Keterangan", "Nominal"],
)

RIWAYAT = pd.DataFrame(
    [
        ("Agustus", "Gagasan usaha penyewaan sepeda listrik di ITS",
         "Rincian usaha sudah disusun, tetapi tidak dijalankan karena dinilai tidak akan terjalankan dan butuh modal besar."),
        ("Minggu ke-9 (Oktober)", "Beralih ke konsultasi bisnis UMKM: Datawarung ITS",
         "Rincian usaha disusun ulang dari awal; dipilih karena modal kecil dan bisa dijalankan sendiri."),
        ("Minggu ke-10", "Ganti nama menjadi Bibit Data; logo dan akun TikTok dibuat",
         "Akun TikTok baru memuat 1 konten video dan belum dipakai menjangkau calon klien."),
        ("Desember 2026", "Lima klien perdana selesai ditangani",
         "Penjualan baru dimulai setelah berganti nama; seluruh klien berasal dari lingkaran teman."),
    ],
    columns=["Waktu", "Perubahan", "Keterangan"],
)

MINDSET = pd.DataFrame(
    [
        ("1. Problem-first", "Mulai dari rasa sakit, biaya, risiko, dan waktu terbuang pelanggan, bukan teknologi.",
         "🟡 Sebagian: fokus pada kebocoran HPP dan laba UMKM tanpa memaksakan perangkat lunak mahal."),
        ("2. Evidence-driven", "Keputusan dibangun dari data, observasi, dan eksperimen nyata.",
         "🟡 Terpenuhi pada layanan klien (diagnosis berbasis angka), belum pada riset pasar non-teman."),
        ("3. Speed of learning", "Kecepatan belajar (Build-Test-Learn) lebih penting daripada kecepatan membuat fitur.",
         "🟢 Layanan manual (concierge) mempercepat pembelajaran dari 5 subsegmen kuliner berbeda."),
        ("4. Resourceful", "Memanfaatkan sumber daya terbatas secara cerdas.",
         "🟢 Pendiri menjalankan 4 peran sekaligus dengan modal operasional hanya Rp175.000."),
        ("5. Ethical & resilient", "Tumbuh tanpa mengorbankan kepercayaan pelanggan.",
         "🟢 Data klien dijaga kerahasiaannya; portofolio hanya menampilkan hasil dengan izin."),
    ],
    columns=["Mindset inti", "Prinsip kerangka materi", "Realisasi & evaluasi pada Bibit Data"],
)

TAHAP = pd.DataFrame(
    [
        ("1. Problem", "10+ wawancara konsisten", "5 klien menunjukkan masalah serupa (HPP tidak diketahui, laba bocor). Baru 5 dari 10.", "🟡 Sebagian"),
        ("2. Proof", "Ada tindakan atau komitmen", "5 klien membayar dan menerima diagnosis, tetapi semuanya teman sehingga bukti belum kuat.", "🟡 Sebagian"),
        ("3. Product", "Pengguna kembali memakai layanan", "Layanan masih manual (concierge); belum ada klien yang memesan ulang.", "🔴 Belum"),
        ("4. Profit", "Ada margin dan kemauan bayar", "Biaya kecil sehingga margin tinggi, tetapi kemauan bayar non-teman belum teruji.", "🔴 Belum"),
        ("5. Scale", "Saluran tumbuh tanpa kacau", "Belum relevan: satu orang, 7 jam per klien, proses belum diulang sistematis.", "🔴 Belum"),
    ],
    columns=["Tahap", "Gerbang (syarat lanjut)", "Kondisi saat ini", "Status"],
)

KENDALA = pd.DataFrame(
    [
        ("Sulit mengumpulkan niat mencari klien", "Pencarian klien sering tertunda dan tidak rutin (pendiri menghindari aktivitas penjualan).", "Target kecil: hubungi 3 calon klien tiap minggu pada hari yang tetap."),
        ("Fokus terbagi dengan kuliah dan TA", "Waktu habis untuk tugas kuliah dan Tugas Akhir.", "Blok 2 jadwal tetap per minggu; batasi proyek saat pekan ujian atau bimbingan."),
        ("Masih minder terjun ke luar", "Klien yang didapat baru berasal dari lingkaran teman.", "Mulai dari kenalan teman, lalu tambah 1 UMKM sekitar kampus tiap bulan."),
        ("Merasa masih belajar, belum ahli", "Tarif dipasang rendah (Rp100.000) berdasar rasa percaya diri, bukan nilai bagi klien.", "Catat hasil tiap klien, minta masukan dosen, naikkan tarif setelah ada bukti."),
        ("Portofolio dan testimoni belum ada", "Calon klien belum memiliki alasan kuat untuk percaya.", "Minta testimoni dan izin studi kasus dari klien awal."),
        ("Promosi belum berjalan", "Akun TikTok @bibit.data baru memuat 1 konten video dan belum dipakai menjangkau calon klien.", "Siapkan konten sebulan sekaligus; unggah rutin 1-2 kali seminggu."),
    ],
    columns=["Kendala utama", "Dampak yang terjadi", "Langkah perbaikan konkret"],
)

KLIEN = {
    "Mama Chicken": {
        "kategori": "Nasi ayam katsu & nasi goreng; Rp12.000/porsi (modal Rp9.000)",
        "masalah": "Harga jual terlalu dekat dengan HPP (untung Rp3.000 atau 25%); pos bumbu & saus 33% modal; laba rentan harga ayam & minyak.",
        "rekomendasi": "Kalkulator HPP per porsi; uji kenaikan harga bertahap ke Rp13.000 (+33% untung/porsi, batas aman turun volume 25%); hemat bumbu Rp500; bundling.",
    },
    "Cookies PO": {
        "kategori": "Cookies pre-order, 4 rasa",
        "masalah": "Volume PO turun 59%; harga jual sama antar rasa padahal modal tiap rasa berbeda; modal belum baku.",
        "rekomendasi": "HPP baku per rasa, jadwal PO tetap, dan uji harga Rp9.000.",
    },
    "KatsuBox": {
        "kategori": "Rice bowl ayam katsu & crispy; ±25 bowl/hari (±Rp10,40 juta/bulan)",
        "masalah": "Takaran antar produksi berbeda; pre-order tanpa uang muka; margin bersih awal tipis (Rp340.000 atau 3,3%).",
        "rekomendasi": "Gramasi baku per menu dan DP wajib untuk pre-order.",
    },
    "Waroeng HG": {
        "kategori": "Dimsum & aneka camilan; ±Rp100 ribu/hari biasa, Rp200-500 ribu untuk pesanan luar jalur",
        "masalah": "Rugi bahan karena pesanan fiktif; harga antar ukuran belum mendorong pembelian paket besar.",
        "rekomendasi": "Konfirmasi pesanan sebelum produksi dan penataan tangga harga.",
    },
    "Dimsavor": {
        "kategori": "Dimsum mentai & minuman; 35 batch (478 pesanan, omzet Rp18,27 juta)",
        "masalah": "Margin kotor turun perlahan (Batch 31-35 menjadi 35,72%; anomali Batch 34 hanya 3,20%); hanya satu supplier utama.",
        "rekomendasi": "Petakan ulang biaya kemasan & saus, supplier cadangan (dual-sourcing), dan catatan harian 6 kolom.",
    },
}

FUNNEL = pd.DataFrame(
    [
        ("Acquisition", "Percakapan awal per bulan dengan pemilik UMKM", "Belum diukur (target 40/bulan)", "Distribusi: kampus, jaringan teman, TikTok @bibit.data"),
        ("Activation", "Klien yang menerima laporan & presentasi", "5 dari 5 klien (100%)", "Data: angka HPP & margin tiap klien (dengan izin)"),
        ("Retention", "Klien yang membeli lagi atau pendampingan", "0 (target 30% akhir 2027)", "Workflow: catatan harian 6 kolom masuk rutinitas klien"),
        ("Revenue", "Margin kotor per klien sesuai tarif aktual", "Dihitung tiap bulan", "Know-how: kerangka laporan dan templat baku konsultasi kuliner"),
        ("Referral", "Klien yang merekomendasikan ke orang lain", "Belum diukur", "Bukti dampak nyata (studi kasus efisiensi dan kenaikan margin)"),
    ],
    columns=["Tahap funnel", "Metrik utama", "Kondisi & target", "Aset keunggulan yang dibangun"],
)

KOMPETITOR = pd.DataFrame(
    [
        ("Konsultan / agensi bisnis", "Biaya sangat tinggi, di luar jangkauan usaha mikro.", "Tarif awal Rp100.000 dengan hasil diagnosis spesifik dan terukur."),
        ("Freelancer analisis data", "Belum tentu memahami realitas dapur, gramasi, dan HPP kuliner.", "Fokus khusus pada struktur biaya dan operasional kuliner skala kecil."),
        ("Aplikasi kasir / pembukuan", "Hanya merekam transaksi, jarang memberi saran keputusan harga.", "Mengubah catatan mentah menjadi simulasi uji harga & mitigasi risiko."),
        ("Pelatihan gratis", "Materi bersifat umum, jadwal pendampingan terbatas.", "Analisis privat 1-on-1 langsung dari angka usaha riil milik klien."),
    ],
    columns=["Alternatif di pasar", "Kelemahan bagi UMKM kecil", "Keunggulan diferensiasi Bibit Data"],
)

RISIKO = pd.DataFrame(
    [
        ("Bias validasi karena seluruh klien teman", "Tinggi", "Tinggi", "Tambah 5 wawancara dengan pemilik UMKM bukan teman dan gali perilaku masa lalu (apa yang terakhir bocor & biayanya)."),
        ("Keterbatasan waktu akibat kuliah & TA", "Tinggi", "Sedang", "Blok 2 jadwal tetap per minggu khusus Bibit Data; batasi kuota proyek saat pekan ujian atau bimbingan."),
        ("Tarif Rp100.000 terlalu rendah untuk skala", "Sedang", "Tinggi", "Gunakan tarif Rp100.000 hanya untuk pilot; naikkan bertahap setelah portofolio, testimoni, dan bukti nilai terkumpul."),
        ("Klien gagal menjalankan catatan 6 kolom", "Sedang", "Sedang", "Sederhanakan pengisian harian dan sapa ulang via WhatsApp tiap 2 minggu untuk menjaga retensi."),
    ],
    columns=["Risiko bisnis", "Dampak", "Kemungkinan", "Rencana mitigasi"],
)

ROADMAP = [
    {
        "fase": "Fase 1 - Validasi non-teman & bukti awal",
        "periode": "Minggu 1-2",
        "tindakan": [
            "Wawancarai 5+ pemilik UMKM bukan teman (gali kebocoran terakhir & biayanya)",
            "Minta testimoni dan izin studi kasus dari 5 klien awal",
        ],
        "gerbang": "Minimal 5 wawancara non-teman selesai & testimoni klien awal terkumpul.",
    },
    {
        "fase": "Fase 2 - Ritme penjualan & konten rutin",
        "periode": "Minggu 3-6",
        "tindakan": [
            "Hubungi 3 calon klien tiap minggu di hari tetap",
            "Blok 2 jadwal kerja mingguan",
            "Siapkan konten TikTok sebulan sekaligus (unggah 1-2x/minggu)",
        ],
        "gerbang": "Minimal 1-2 klien berbayar non-teman masuk & rasio konversi awal tercatat.",
    },
    {
        "fase": "Fase 3 - Uji tarif & retensi pendampingan",
        "periode": "Minggu 7-13",
        "tindakan": [
            "Sapa ulang klien lama via WhatsApp tiap 2 minggu",
            "Tawarkan pendampingan lanjutan",
            "Uji kenaikan tarif berbasis bukti penghematan",
        ],
        "gerbang": "Ada klien non-teman membayar di atas tarif pilot & retensi menuju target 30%.",
    },
]

ALOKASI_PERAN = {"Analis data": 35, "Konsultan": 30, "Pemasaran": 25, "Administrasi & keuangan": 10}


# ---------------------------------------------------------------- halaman
def halaman_ringkasan() -> None:
    st.title("Laporan Analisis dan Rekomendasi Bisnis Bibit Data")
    st.caption(
        "Evaluasi Kinerja Lima Klien Perdana melalui Kerangka Technopreneurship "
        "dan Proyeksi Tahun 2027  |  Periode laporan: Desember 2026"
    )
    st.header("1. Ringkasan Eksekutif dan Indikator Kinerja Utama")
    st.markdown(
        "**Pada periode perdana Desember 2026, Bibit Data menyelesaikan lima klien UMKM kuliner "
        "dengan margin laba bersih 65 persen, tetapi seluruh klien berasal dari lingkaran "
        "pertemanan sehingga validasi pasar di luar lingkaran tersebut belum teruji.**"
    )

    st.write(
        "Bibit Data menjawab titik buta utama pelaku UMKM kuliner yang ramai pembeli namun tidak "
        "mengetahui ke mana labanya pergi: catatan penjualan tersebar di memori pemilik atau pesan "
        "obrolan, harga ditentukan oleh kebiasaan atau ikut pesaing, serta laba bocor akibat takaran "
        "tidak baku, pesanan batal, dan ketergantungan pada pemasok tunggal. Pada periode ini, "
        "Bibit Data menerapkan tarif seragam Rp100.000 per klien."
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Portofolio perdana", "5 klien", "5 subsegmen kuliner", delta_color="off", border=True)
    k2.metric("Total omzet", rp(500_000), "Tarif seragam Rp100.000/klien", delta_color="off", border=True)
    k3.metric("Profit bersih", rp(325_000), "Setelah beban Rp175.000", delta_color="off", border=True)
    k4.metric("Margin laba bersih", "65%", "Sebelum upah pendiri & pajak", delta_color="off", border=True)

    callout(
        "<b>Inti evaluasi strategis.</b> Teknologi dan templat hanyalah alat; nilai bisnis lahir dari "
        "perubahan kondisi klien. Margin bersih 65% dan seluruh 5 klien telah menerima laporan "
        "diagnosis, tetapi semua klien masih berasal dari lingkaran teman dan belum ada pembelian "
        "ulang. Prioritas 90 hari ke depan: validasi pada pemilik UMKM non-teman lewat 5+ wawancara "
        "perilaku masa lalu sebelum menaikkan tarif atau memperluas sistem."
    )

    st.subheader("Identitas laporan")
    st.table(
        pd.DataFrame(
            [
                ("Subjek usaha", "Bibit Data - Business & Data Consulting (konsultan solo)"),
                ("Pendiri & konsultan utama", "Juan Wistara (5003231151)"),
                ("Fokus layanan", "Audit HPP, simulasi uji harga, mitigasi risiko & catatan harian 6 kolom untuk UMKM kuliner"),
                ("Portofolio klien perdana", "Mama Chicken, Cookies PO, KatsuBox, Waroeng HG, dan Dimsavor"),
                ("Sumber data & kerangka", "Laporan konsultasi klien & materi kuliah tamu Technopreneurship (Soni Trison, IPB University)"),
                ("Kontak & kanal", "bibitdata@gmail.com | WhatsApp 085927512253 | TikTok @bibit.data"),
            ],
            columns=["Keterangan", "Uraian"],
        ).set_index("Keterangan")
    )

    st.subheader("Riwayat pengembangan usaha")
    st.write(
        "Bibit Data tidak dimulai sebagai usaha konsultasi. Arah usaha berubah dua kali dalam "
        "waktu singkat sebagai hasil belajar pendiri."
    )
    st.dataframe(RIWAYAT, hide_index=True, width="stretch")
    callout(
        "<b>Penyebab klien baru terkumpul pada Desember.</b> Sejak Agustus, rincian usaha yang telah "
        "disusun tidak dapat dipakai karena arah usaha berubah, sehingga perancangan harus diulang "
        "pada Oktober untuk Datawarung ITS. Selain itu, dokumen terakhir yang diserahkan belum "
        "diperbarui dengan nama baru. Akibatnya, penjualan baru dimulai setelah usaha berganti nama "
        "menjadi Bibit Data, dan lima klien pertama baru terkumpul pada Desember 2026, bukan sejak Agustus."
    )


def halaman_kinerja() -> None:
    st.title("2. Evaluasi Kinerja dan Kerangka Technopreneurship")
    st.markdown("**Beban operasional yang rendah menghasilkan laba bersih Rp325.000, tetapi tahap Proof (pembuktian) baru terpenuhi sebagian.**")

    st.header("Laporan laba rugi periode perdana (Desember 2026)")
    omzet = 5 * TARIF_PILOT
    total_beban = int(BEBAN["Nominal"].sum())
    laba = omzet - total_beban

    kiri, kanan = st.columns([3, 2])
    with kiri:
        fig = go.Figure(
            go.Waterfall(
                x=["Pendapatan"] + list(BEBAN["Pos"]) + ["Profit bersih"],
                measure=["absolute"] + ["relative"] * len(BEBAN) + ["total"],
                y=[omzet] + [-v for v in BEBAN["Nominal"]] + [0],
                text=[rp(omzet)] + [rp(-v) for v in BEBAN["Nominal"]] + [rp(laba)],
                textposition="outside",
                increasing=dict(marker=dict(color=NAVY)),
                decreasing=dict(marker=dict(color=RED)),
                totals=dict(marker=dict(color=GREEN)),
                connector=dict(line=dict(color=SLATE)),
            )
        )
        fig.update_layout(title="Dari omzet ke profit bersih", showlegend=False)
        fig.update_yaxes(range=[0, omzet * 1.15], tickformat=",")
        st.plotly_chart(tata_grafik(fig), width="stretch")
    with kanan:
        tabel = BEBAN.copy()
        tabel["Porsi omzet"] = (tabel["Nominal"] / omzet * 100).round(0).astype(int).astype(str) + "%"
        tabel["Nominal"] = tabel["Nominal"].map(rp)
        tabel.loc[len(tabel)] = ["Total beban operasional", "Akumulasi seluruh pengeluaran", rp(total_beban), f"{total_beban / omzet:.0%}"]
        tabel.loc[len(tabel)] = ["Profit bersih", "Sebelum upah pendiri & pajak", rp(laba), f"{laba / omzet:.0%}"]
        st.dataframe(tabel[["Pos", "Nominal", "Porsi omzet"]], hide_index=True, width="stretch")
        st.caption("Struktur biaya yang ramping membuat setiap klien tambahan menyumbang Rp100.000 pada laba usaha.")

    st.header("Evaluasi 5 mindset inti technopreneur")
    st.dataframe(MINDSET, hide_index=True, width="stretch")

    st.header("Posisi tahap: Problem → Proof → Product → Profit → Scale")
    st.write(
        "Bibit Data berada pada fase transisi dari **Problem** ke **Proof**. Fokus utama bukan "
        "menambah fitur, melainkan menuntaskan validasi pada calon klien di luar lingkaran teman."
    )
    st.dataframe(TAHAP, hide_index=True, width="stretch")


def halaman_klien() -> None:
    st.title("3. Analisis Kendala Internal dan Diagnosis Lima Klien")
    st.markdown("**Enam kendala internal menahan pertumbuhan akuisisi, sementara kelima klien menunjukkan pola kebocoran laba yang serupa dengan akar penyebab berbeda.**")

    st.header("Enam kendala internal yang menghambat akuisisi")
    st.dataframe(KENDALA, hide_index=True, width="stretch")

    st.header("Sintesis diagnosis 5 klien konsultasi")
    pilih = st.radio("Pilih klien", list(KLIEN), horizontal=True)
    data = KLIEN[pilih]
    st.subheader(pilih)
    st.markdown(f"**Kategori & skala usaha:** {data['kategori']}")
    c1, c2 = st.columns(2)
    with c1:
        st.error(f"**Akar masalah utama**\n\n{data['masalah']}")
    with c2:
        st.success(f"**Rekomendasi strategis**\n\n{data['rekomendasi']}")

    if pilih == "Mama Chicken":
        st.markdown("##### Simulasi uji harga Mama Chicken")
        modal = 9_000
        harga_lama = 12_000
        s1, s2 = st.columns(2)
        harga_baru = s1.slider("Harga jual baru (Rp)", 12_000, 15_000, 13_000, step=500)
        turun = s2.slider("Penurunan volume penjualan (%)", 0, 40, 25)

        untung_lama = harga_lama - modal
        untung_baru = harga_baru - modal
        faktor = 1 - turun / 100
        total_lama = untung_lama * 100
        total_baru = untung_baru * 100 * faktor
        batas_aman = (1 - untung_lama / untung_baru) * 100 if untung_baru > 0 else 0

        m1, m2, m3 = st.columns(3)
        m1.metric("Untung per porsi", rp(untung_baru), f"{(untung_baru / untung_lama - 1):+.0%} vs Rp12.000", border=True)
        m2.metric("Batas aman turun volume", f"{batas_aman:.0f}%", border=True)
        m3.metric(
            "Laba vs harga lama (100 porsi)",
            rp(total_baru),
            f"{(total_baru - total_lama):+,.0f}".replace(",", ".") + " Rp",
            border=True,
        )
        if turun <= batas_aman:
            st.success("Dengan penurunan volume sebesar ini, laba total tetap sama atau lebih tinggi dari harga lama.")
        else:
            st.warning("Penurunan volume melewati batas aman: laba total lebih rendah dibanding harga lama.")


def halaman_strategi() -> None:
    st.title("4. Strategi, Metrik, dan Keunggulan Bersaing")
    st.markdown("**Diferensiasi layanan 1-on-1 berbasis angka riil milik klien menjadi aset utama Bibit Data dalam menghadapi pesaing.**")

    st.header("Funnel metrik pertumbuhan (AARRR)")
    st.dataframe(FUNNEL, hide_index=True, width="stretch")

    st.header("Pembandingan kompetitor")
    st.dataframe(KOMPETITOR, hide_index=True, width="stretch")

    st.header("Paket utama & pitch 30 detik")
    callout(
        "<b>Pitch:</b> “Kami membantu pemilik UMKM kuliner mengurangi kebocoran laba melalui "
        "diagnosis HPP dan uji harga, dan minggu ini kami akan membuktikannya dengan mewawancarai "
        "3 pemilik usaha baru yang bukan teman.”"
    )
    st.markdown(
        "**Pilot Audit Modal & Diagnosis**, tarif tetap **Rp100.000** sampai presentasi hasil, mencakup: "
        "pemetaan HPP, simulasi uji harga, alat pencatatan harian 6 kolom, laporan ringkas, dan sesi presentasi hasil."
    )


def halaman_proyeksi() -> None:
    st.title("5. Proyeksi Kapasitas dan Target Tahun Buku 2027")
    st.markdown("**Skenario dasar tahun 2027 memproyeksikan 97 klien dengan omzet Rp9,7 juta dan laba bersih Rp7,6 juta (margin laba bersih 78,4 persen).**")
    st.write(
        "Sebagai konsultan perorangan, Juan Wistara membagi pekerjaan ke dalam empat peran utama "
        "dengan kapasitas standar **7 jam per klien** (84 jam per bulan pada 12 klien). Jumlah klien "
        "diasumsikan tumbuh bertahap dari 4 klien pada Januari menjadi 12 klien pada Desember. Biaya "
        "tetap Rp175.000 per bulan (Rp2,1 juta per tahun); biaya tunai pemasaran dijaga Rp25.000 per "
        "bulan dengan menyapa ulang klien lama melalui WhatsApp setiap 2 minggu."
    )

    with st.sidebar:
        st.markdown("### Atur skenario 2027")
        tarif = st.slider("Tarif per klien (Rp)", 100_000, 300_000, 100_000, step=10_000)
        biaya = st.slider("Biaya tetap per bulan (Rp)", 100_000, 400_000, BIAYA_BULANAN, step=25_000)
        tambahan = st.slider("Tambahan klien per bulan", -2, 6, 0)
        jam = st.slider("Jam kerja per klien", 4, 10, 7)
        st.caption("Nilai awal = skenario dasar di laporan.")

    klien = [max(0, k + tambahan) for k in KLIEN_2027]
    df = pd.DataFrame({"Bulan": BULAN, "Klien": klien})
    df["Omzet"] = df["Klien"] * tarif
    df["Profit bersih"] = df["Omzet"] - biaya
    df["Jam kerja"] = df["Klien"] * jam

    total_klien = int(df["Klien"].sum())
    total_omzet = int(df["Omzet"].sum())
    total_profit = int(df["Profit bersih"].sum())
    margin = total_profit / total_omzet if total_omzet else 0

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total klien", total_klien, border=True)
    m2.metric("Omzet setahun", rp(total_omzet), border=True)
    m3.metric("Profit bersih", rp(total_profit), border=True)
    m4.metric("Margin bersih", f"{margin:.1%}".replace(".", ","), border=True)

    if (tarif, biaya, tambahan, jam) == (100_000, BIAYA_BULANAN, 0, 7):
        st.caption("Skenario dasar sesuai laporan: 97 klien, omzet Rp9,7 juta, profit Rp7,6 juta, margin 78,4%.")

    kiri, kanan = st.columns([3, 2])
    with kiri:
        fig = go.Figure()
        fig.add_bar(x=df["Bulan"], y=df["Omzet"] / 1000, name="Omzet (ribu Rp)", marker_color=NAVY)
        fig.add_bar(x=df["Bulan"], y=df["Profit bersih"] / 1000, name="Profit bersih (ribu Rp)", marker_color=GREEN)
        fig.update_layout(barmode="group", title="Proyeksi omzet dan profit bersih bulanan")
        fig.update_yaxes(title="Ribu rupiah")
        st.plotly_chart(tata_grafik(fig, 400), width="stretch")
    with kanan:
        fig2 = go.Figure(
            go.Pie(
                labels=list(ALOKASI_PERAN),
                values=list(ALOKASI_PERAN.values()),
                hole=0.55,
                marker=dict(colors=[NAVY, GREEN, SAGE, SLATE]),
                textinfo="label+percent",
                sort=False,
            )
        )
        fig2.update_layout(title="Alokasi waktu pendiri", showlegend=False)
        st.plotly_chart(tata_grafik(fig2, 400), width="stretch")

    puncak = int(df["Jam kerja"].max())
    st.info(f"Beban kerja puncak: **{puncak} jam per bulan** ({int(df['Klien'].max())} klien × {jam} jam).")
    with st.expander("Lihat tabel bulanan"):
        tampil = df.copy()
        tampil["Omzet"] = tampil["Omzet"].map(rp)
        tampil["Profit bersih"] = tampil["Profit bersih"].map(rp)
        st.dataframe(tampil, hide_index=True, width="stretch")
    st.caption(
        "Catatan: proyeksi baru layak dijadikan target kerja setelah gerbang validasi non-teman pada roadmap 90 hari terpenuhi."
    )


def halaman_risiko() -> None:
    st.title("6. Matriks Risiko dan Mitigasi")
    st.markdown("**Mitigasi difokuskan pada bias validasi akibat klien yang seluruhnya teman dan pada keterbatasan waktu pendiri.**")

    tampil = RISIKO.copy()
    ikon = {"Tinggi": "🔴 Tinggi", "Sedang": "🟡 Sedang", "Rendah": "🟢 Rendah"}
    tampil["Dampak"] = tampil["Dampak"].map(ikon)
    tampil["Kemungkinan"] = tampil["Kemungkinan"].map(ikon)
    st.dataframe(tampil, hide_index=True, width="stretch")

    skor = {"Rendah": 1, "Sedang": 2, "Tinggi": 3}
    fig = go.Figure()
    for _, r in RISIKO.iterrows():
        fig.add_scatter(
            x=[skor[r["Kemungkinan"]]],
            y=[skor[r["Dampak"]]],
            mode="markers+text",
            text=[r["Risiko bisnis"].split(" karena")[0].split(" untuk")[0]],
            textposition="top center",
            marker=dict(size=26, color=RED if skor[r["Dampak"]] * skor[r["Kemungkinan"]] >= 9 else AMBER),
            showlegend=False,
        )
    fig.update_xaxes(title="Kemungkinan", tickvals=[1, 2, 3], ticktext=["Rendah", "Sedang", "Tinggi"], range=[0.5, 3.5])
    fig.update_yaxes(title="Dampak", tickvals=[1, 2, 3], ticktext=["Rendah", "Sedang", "Tinggi"], range=[0.5, 3.6])
    fig.update_layout(title="Peta risiko")
    st.plotly_chart(tata_grafik(fig, 420), width="stretch")


def halaman_roadmap() -> None:
    st.title("7. Peta Jalan Implementasi 90 Hari dan Gerbang Keputusan")
    st.markdown("**Peta jalan 90 hari menetapkan tiga fase kerja, masing-masing dengan gerbang go/no-go yang berbasis bukti dari pihak non-teman.**")
    st.write("Centang tindakan yang sudah selesai. Gerbang lanjut terbuka bila seluruh tindakan fase tersebut selesai.")

    selesai = 0
    total = 0
    tabs = st.tabs([f"{f['fase'].split(' - ')[0]} ({f['periode']})" for f in ROADMAP])
    for i, (tab, fase) in enumerate(zip(tabs, ROADMAP)):
        with tab:
            st.subheader(fase["fase"])
            hasil = []
            for j, t in enumerate(fase["tindakan"]):
                hasil.append(st.checkbox(t, key=f"rm_{i}_{j}"))
            selesai += sum(hasil)
            total += len(hasil)
            if all(hasil):
                st.success(f"**Gerbang terbuka (GO).** {fase['gerbang']}")
            else:
                st.warning(f"**Gerbang lanjut (go/no-go):** {fase['gerbang']}")

    st.progress(selesai / total if total else 0.0, text=f"{selesai} dari {total} tindakan selesai")


def halaman_kesimpulan() -> None:
    st.title("8. Kesimpulan")
    callout(
        "Bibit Data telah membuktikan bahwa layanan diagnosis HPP dapat diselesaikan untuk lima "
        "subsegmen kuliner dengan margin laba bersih 65 persen. Namun, seluruh klien berasal dari "
        "lingkaran teman, belum ada pembelian ulang, dan kemauan membayar pihak non-teman belum "
        "teruji. Oleh karena itu, tarif Rp100.000 diperlakukan sebagai tarif pilot, dan proyeksi "
        "tahun 2027 baru dapat dijadikan target kerja setelah gerbang validasi pada peta jalan 90 "
        "hari terpenuhi."
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Sudah terbukti", "5 klien · margin 65%", border=True)
    c2.metric("Belum teruji", "Klien non-teman", border=True)
    c3.metric("Syarat lanjut", "5+ wawancara non-teman", border=True)


HALAMAN = {
    "1. Ringkasan Eksekutif": halaman_ringkasan,
    "2. Kinerja & Technopreneurship": halaman_kinerja,
    "3. Kendala & Diagnosis Klien": halaman_klien,
    "4. Strategi & Keunggulan": halaman_strategi,
    "5. Proyeksi 2027": halaman_proyeksi,
    "6. Risiko & Mitigasi": halaman_risiko,
    "7. Roadmap 90 Hari": halaman_roadmap,
    "8. Kesimpulan": halaman_kesimpulan,
}

with st.sidebar:
    st.markdown("## 🌱 Bibit Data")
    st.caption("Laporan Akhir | Desember 2026")
    pilihan = st.radio("Bagian laporan", list(HALAMAN), label_visibility="collapsed")
    st.divider()

HALAMAN[pilihan]()
