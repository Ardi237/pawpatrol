import streamlit as st


st.set_page_config(
    page_title="Papan Kerja Tim PAW2",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded",
)


TEAM = [
    {
        "name": "Ardi Okdianto",
        "role": "Transaction engine dan integrasi",
        "branch": "feature/transaction-engine-ardi",
        "focus": [
            "Penjualan barang dan jasa.",
            "Posting stok dan keuangan dari transaksi.",
            "Pemeriksaan dan penggabungan branch anggota.",
        ],
        "result": "Transaksi konsisten serta perubahan stok dan saldo melewati satu alur yang jelas.",
        "depends": [
            "Data produk dan pemasok dari Alfon.",
            "Akun dan kategori transaksi dari Muzdalifah.",
            "Fondasi akses dan UI dari Zahra.",
        ],
        "freedom": [
            "Susunan service dan helper internal.",
            "Urutan membuat halaman transaksi.",
            "Teknik pengujian selama skenario berhasil dan gagal tercakup.",
        ],
        "tables": [
            {"Tabel": "transactions, transaction_details", "Pemakaian": "Header transaksi dan perubahan saldo akun."},
            {"Tabel": "sales, sales_detail", "Pemakaian": "Header penjualan dan item yang dijual."},
            {"Tabel": "sales_goods, sales_services", "Pemakaian": "Detail khusus barang atau varian jasa."},
            {"Tabel": "product_movements, sale_movements", "Pemakaian": "Riwayat stok barang yang berasal dari penjualan."},
        ],
        "relations": [
            "sales.transaction_id mengarah ke transactions.transaction_id.",
            "sales.user_id mengarah ke sys_user.user_id.",
            "sales_detail.sales_id mengarah ke sales.sales_id.",
            "sales_goods dan sales_services memakai sales_detail_id sebagai detail induk.",
            "sale_movements menghubungkan sales_detail dengan product_movements.",
        ],
        "minimum": [
            "Form penjualan dapat menerima barang, jasa, atau kombinasi keduanya dan hanya memakai data yang aktif.",
            "Quantity, harga, diskon, subtotal, dan total divalidasi serta dihitung kembali di server.",
            "Satu penjualan menyimpan header transaksi, detail akun, header penjualan, item, dan pergerakan stok dalam database transaction.",
            "Jika salah satu proses gagal, seluruh perubahan dibatalkan; tidak boleh ada stok atau saldo setengah terposting.",
            "Barang mengurangi stok dan membuat product_movements; jasa tidak mengubah stok.",
            "Nomor transaksi dan nomor penjualan unik serta halaman daftar dan detail dapat ditelusuri.",
        ],
        "boundaries": [
            "transactions dan transaction_details dipakai bersama Muzdalifah; sepakati kontrak posting sebelum mengubahnya.",
            "product_movements dan sale_movements dibaca Syah untuk laporan persediaan.",
            "Controller tidak mengubah stok atau saldo langsung; gunakan service dan database transaction.",
        ],
    },
    {
        "name": "Zahra Putrifara Zakiya",
        "role": "Authentication dan fondasi UI Laravel",
        "branch": "feature/auth-ui-zahra",
        "focus": [
            "Login, role, dan pembatasan akses aplikasi Laravel.",
            "Layout Blade, navigasi, tabel, form, dan pesan umum.",
            "Komponen tampilan yang dapat dipakai modul lain.",
        ],
        "result": "Akses pengguna jelas dan modul lain memiliki fondasi tampilan yang konsisten.",
        "depends": [
            "Model SysUser yang sudah tersedia.",
            "Daftar halaman utama dari seluruh pemilik modul.",
        ],
        "freedom": [
            "Gaya layout dan pemecahan partial Blade.",
            "Susunan komponen form, tabel, dan pesan.",
            "Cara menulis middleware selama batas role tetap jelas.",
        ],
        "tables": [
            {"Tabel": "sys_user", "Pemakaian": "Identitas pengguna, password, hak akses, dan status aktif."},
            {"Tabel": "personal_access_tokens", "Pemakaian": "Token API bila Sanctum memang digunakan."},
            {"Tabel": "sessions", "Pemakaian": "Session login bila aplikasi memakai session database."},
        ],
        "relations": [
            "SysUser memiliki banyak account melalui user_id.",
            "SysUser memiliki banyak sales melalui user_id.",
            "Nilai hak_akses pada schema saat ini adalah owner dan karywan.",
        ],
        "minimum": [
            "Login dan logout bekerja memakai model SysUser; pengguna tidak aktif harus ditolak.",
            "Password selalu di-hash dan diverifikasi dengan mekanisme Laravel, tidak disimpan sebagai teks biasa.",
            "Middleware membatasi halaman owner dan karywan, disertai skenario akses diterima dan ditolak.",
            "Layout bersama menyediakan navigasi, pesan sukses/gagal, error validasi, tabel, dan pola form yang dapat digunakan modul lain.",
            "Tampilan normal, data kosong, dan error validasi tetap terbaca dengan baik.",
        ],
        "boundaries": [
            "Gunakan sys_user sebagai sumber autentikasi; jangan membuat alur baru memakai tabel users.",
            "Ejaan karywan mengikuti schema saat ini; perbaikannya harus melalui migration baru dan koordinasi tim.",
            "Perubahan layout global harus dikabarkan karena dipakai semua anggota.",
        ],
    },
    {
        "name": "Alfon Naufal Lainthang",
        "role": "Produk, pemasok, dan pembelian",
        "branch": "feature/catalog-purchase-alfon",
        "focus": [
            "Produk barang, jasa, dan varian jasa.",
            "Data pemasok dan hubungan barang dengan pemasok.",
            "Form pembelian atau data pendukung pembelian.",
        ],
        "result": "Data produk dan pemasok siap dipakai modul penjualan, pembelian, dan persediaan.",
        "depends": [
            "Komponen UI bersama dari Zahra.",
            "Kesepakatan format produk yang dipakai Ardi dan Syah.",
        ],
        "freedom": [
            "Urutan pengerjaan barang, jasa, atau pemasok.",
            "Susunan controller, Form Request, dan Blade.",
            "Filter, pencarian, serta pagination yang dianggap sesuai.",
        ],
        "tables": [
            {"Tabel": "product", "Pemakaian": "Identitas, tipe, harga jual, dan status aktif produk."},
            {"Tabel": "goods", "Pemakaian": "Stok, biaya rata-rata, dan minimum stok untuk produk barang."},
            {"Tabel": "services, service_variants", "Pemakaian": "Satuan jasa dan pilihan varian harga."},
            {"Tabel": "suppliers, goods_suppliers", "Pemakaian": "Pemasok, harga beli, konversi, dan minimum pemesanan barang."},
        ],
        "relations": [
            "Product memiliki detail Good atau Service sesuai product_type.",
            "Service memiliki banyak ServiceVariant.",
            "GoodsSupplier menghubungkan Good dan Supplier; pasangan goods_id dan supplier_id harus unik.",
        ],
        "minimum": [
            "CRUD product, goods, services, service variants, suppliers, dan goods suppliers tersedia dengan validasi.",
            "Kode produk dan kode pemasok unik; harga tidak negatif; stok serta minimum stok tidak boleh negatif.",
            "Produk bertipe goods mempunyai baris goods, sedangkan produk bertipe service mempunyai baris services.",
            "Pembuatan product dan detail tipenya dilakukan dalam database transaction agar tidak menghasilkan data yatim.",
            "Data yang sudah dipakai transaksi tidak dihapus sembarangan; gunakan is_active untuk menonaktifkan.",
            "Daftar menyediakan keadaan data kosong, pencarian, dan pagination bila datanya banyak.",
        ],
        "boundaries": [
            "Schema transaksi pembelian belum tersedia; jangan membuat alur pembelian penuh sebelum migration disepakati.",
            "Format product, goods, dan service_variants dipakai Ardi pada penjualan dan Syah pada laporan.",
            "Perubahan harga beli pada goods_suppliers tidak boleh langsung mengubah riwayat transaksi lama.",
        ],
    },
    {
        "name": "Muzdalifah Rahmadaniah",
        "role": "Keuangan dan saldo",
        "branch": "feature/finance-muzdalifah",
        "focus": [
            "Akun, jenis akun, dan saldo akun.",
            "Jenis serta kategori transaksi keuangan.",
            "Pemasukan dan pengeluaran manual.",
        ],
        "result": "Pencatatan keuangan mudah ditelusuri dan siap menerima posting dari transaksi.",
        "depends": [
            "Kesepakatan kontrak posting transaksi dengan Ardi.",
            "Komponen UI bersama dari Zahra.",
        ],
        "freedom": [
            "Susunan halaman akun dan transaksi manual.",
            "Nama method internal yang tidak dipakai modul lain.",
            "Teknik perhitungan tampilan selama saldo sumber tetap konsisten.",
        ],
        "tables": [
            {"Tabel": "account_type, account", "Pemakaian": "Jenis akun dan akun yang dimiliki pengguna atau usaha."},
            {"Tabel": "account_balance", "Pemakaian": "Satu saldo berjalan untuk setiap account."},
            {"Tabel": "transaction_type, transaction_categories", "Pemakaian": "Jenis dan kategori pemasukan atau pengeluaran."},
            {"Tabel": "transactions, transaction_details", "Pemakaian": "Header transaksi dan perubahan saldo setiap akun."},
        ],
        "relations": [
            "Account belongsTo AccountType dan memiliki satu AccountBalance.",
            "TransactionCategory belongsTo TransactionType.",
            "Transaction memiliki banyak TransactionDetail; setiap detail mengarah ke Account.",
        ],
        "minimum": [
            "CRUD jenis akun, akun, jenis transaksi, dan kategori transaksi tersedia dengan validasi unik yang relevan.",
            "Setiap account mempunyai tepat satu account_balance dan saldo awal yang jelas.",
            "Pemasukan atau pengeluaran manual menulis transactions, transaction_details, dan account_balance dalam database transaction.",
            "Pada satu detail, money_in atau money_out yang terisi; balance_after harus sama dengan balance_before ditambah masuk dikurangi keluar.",
            "Kategori transaksi harus sesuai dengan jenis transaksi yang dipilih.",
            "Akun atau kategori yang sudah dipakai tidak dihapus sembarangan; gunakan is_active.",
        ],
        "boundaries": [
            "transactions dan transaction_details dipakai bersama Ardi untuk posting penjualan.",
            "Saldo tidak boleh diubah langsung dari controller modul lain; sediakan satu kontrak service.",
            "Syah hanya membaca data keuangan untuk dashboard dan laporan.",
        ],
    },
    {
        "name": "Syah Radity",
        "role": "Persediaan, dashboard, dan laporan",
        "branch": "feature/inventory-report-syah",
        "focus": [
            "Riwayat pergerakan stok.",
            "Ringkasan penjualan, stok, dan keuangan.",
            "Laporan yang membaca data tanpa mengubah transaksi.",
        ],
        "result": "Tim dapat melihat kondisi usaha dan menelusuri perubahan stok dari data yang stabil.",
        "depends": [
            "Data produk dari Alfon.",
            "Transaksi penjualan stabil dari Ardi.",
            "Data keuangan siap dibaca dari Muzdalifah.",
        ],
        "freedom": [
            "Susunan kartu dashboard dan tabel laporan.",
            "Jenis filter periode dan format ekspor.",
            "Teknik query selama tidak mengubah data transaksi.",
        ],
        "tables": [
            {"Tabel": "product_movements, sale_movements", "Pemakaian": "Kartu stok serta sumber pergerakan dari penjualan."},
            {"Tabel": "goods, product", "Pemakaian": "Stok sekarang, minimum stok, dan identitas barang."},
            {"Tabel": "sales, sales_detail", "Pemakaian": "Ringkasan jumlah dan nilai penjualan."},
            {"Tabel": "transactions, transaction_details, account_balance", "Pemakaian": "Ringkasan arus uang dan saldo."},
        ],
        "relations": [
            "ProductMovement belongsTo Good dan dapat memiliki satu SaleMovement.",
            "SaleMovement menghubungkan pergerakan stok dengan SalesDetail.",
            "Laporan penjualan membaca Sales beserta SalesDetail tanpa mengubah data sumber.",
        ],
        "minimum": [
            "Kartu stok menampilkan stock_before, stock_in, stock_out, stock_after, source_type, dan waktu secara berurutan.",
            "Daftar stok rendah memakai kondisi stock_quantity kurang dari atau sama dengan minimum_stock.",
            "Dashboard memiliki filter periode dan angka ringkas penjualan, stok, serta keuangan dengan sumber data yang jelas.",
            "Query agregasi tidak menggandakan nilai akibat join banyak tabel dan menghindari masalah N+1.",
            "Laporan mempunyai keadaan data kosong, pagination, dan ekspor bila dibutuhkan tugas.",
            "Semua halaman laporan bersifat read-only dan tidak mengubah stok, transaksi, atau saldo.",
        ],
        "boundaries": [
            "Data stok ditulis oleh service transaksi milik Ardi atau proses pembelian yang telah disepakati.",
            "Jangan memperbaiki angka laporan dengan mengubah data sumber dari controller laporan.",
            "Jika query lambat, usulkan index melalui migration baru setelah pola filter disepakati.",
        ],
    },
]

TEAM_BY_NAME = {member["name"]: member for member in TEAM}
MEMBER_NAMES = list(TEAM_BY_NAME)
MEMBER_MENU = ["Beranda", *MEMBER_NAMES]
PAGE_CLONE = "Tarik Project Pertama Kali"
PAGE_UPDATE = "Ambil Perubahan Terbaru"
PAGE_SEND = "Kirim Perubahan Sendiri"


def show_list(title: str, items: list[str]) -> None:
    bullets = "\n".join(f"- {item}" for item in items)
    st.markdown(f"**{title}**\n\n{bullets}")


def show_numbered(items: list[str]) -> None:
    numbered = "\n".join(f"{index}. {item}" for index, item in enumerate(items, start=1))
    st.markdown(numbered)


def member_selector(key: str) -> dict:
    name = st.selectbox("Pilih anggota", MEMBER_NAMES, key=key)
    return TEAM_BY_NAME[name]


def set_page(page: str) -> None:
    st.session_state["page"] = page
    if page in MEMBER_MENU:
        st.session_state["member_menu"] = page


def sync_member_menu() -> None:
    st.session_state["page"] = st.session_state["member_menu"]


def show_home() -> None:
    st.title("Apa yang ingin kamu lakukan?")
    st.write("Pilih satu tombol sesuai kebutuhanmu.")

    clone_col, update_col, send_col = st.columns(3, gap="large")

    with clone_col:
        with st.container(border=True):
            st.subheader("Project belum ada?")
            st.write("Pilih ini untuk mengambil project dan menyiapkannya pertama kali.")
            st.button(
                "Cara tarik project",
                key="open_clone_guide",
                use_container_width=True,
                on_click=set_page,
                args=(PAGE_CLONE,),
            )

    with update_col:
        with st.container(border=True):
            st.subheader("Project sudah ada?")
            st.write("Pilih ini untuk mengambil perubahan terbaru dari GitHub.")
            st.button(
                "Cara ambil perubahan terbaru",
                key="open_update_guide",
                use_container_width=True,
                on_click=set_page,
                args=(PAGE_UPDATE,),
            )

    with send_col:
        with st.container(border=True):
            st.subheader("Pekerjaan sudah selesai?")
            st.write("Pilih ini untuk mengirim perubahan ke branch milikmu sendiri.")
            st.button(
                "Cara mengirim perubahan sendiri",
                key="open_send_guide",
                use_container_width=True,
                on_click=set_page,
                args=(PAGE_SEND,),
            )

    st.info("Untuk melihat tugas dan standar minimum, pilih nama anggota di menu kiri.")


def show_member(member: dict) -> None:
    with st.container(border=True):
        title_col, branch_col = st.columns([1.8, 1], gap="large")
        with title_col:
            st.title(member["name"])
            st.caption(member["role"])
            st.write(member["result"])
        with branch_col:
            st.markdown("**Branch kerja**")
            st.code(member["branch"], language=None)
            st.caption("Semua commit anggota dikirim ke branch ini.")

    summary_tab, minimum_tab, data_tab, integration_tab = st.tabs(
        ["Ringkasan", "Standar minimum", "Tabel dan relasi", "Integrasi"]
    )

    with summary_tab:
        focus_col, freedom_col = st.columns(2, gap="large")
        with focus_col:
            with st.container(border=True):
                show_list("Fokus pekerjaan", member["focus"])
        with freedom_col:
            with st.container(border=True):
                show_list("Bebas ditentukan pemilik modul", member["freedom"])
        st.info(
            "Urutan kerja dan struktur internal bebas. Standar minimum, hubungan tabel, dan batas integrasi "
            "tetap harus dipenuhi agar modul tidak dibuat asal jadi."
        )

    with minimum_tab:
        with st.container(border=True):
            st.markdown("**Fitur dianggap layak diserahkan jika:**")
            show_numbered(member["minimum"])

    with data_tab:
        st.markdown("**Tabel yang digunakan**")
        st.dataframe(member["tables"], hide_index=True, use_container_width=True)
        with st.container(border=True):
            show_list("Relasi utama", member["relations"])

    with integration_tab:
        dependency_col, boundary_col = st.columns(2, gap="large")
        with dependency_col:
            with st.container(border=True):
                show_list("Perlu berkoordinasi dengan", member["depends"])
        with boundary_col:
            with st.container(border=True):
                show_list("Batas yang tidak boleh dilanggar", member["boundaries"])

    st.subheader("Mulai dari branch sendiri")
    st.code(
        f"""git switch main
git pull origin main

# Pertama kali membuka branch
git switch --track origin/{member['branch']}

# Pemakaian berikutnya
git switch {member['branch']}
git pull origin {member['branch']}""",
        language="powershell",
    )
    st.caption("Integrasi perubahan antarbranch dikoordinasikan oleh Ardi. Panduan pengiriman ada pada beranda.")


def show_clone_guide() -> None:
    st.title("Tarik Project Pertama Kali")
    st.write("Gunakan bagian ini jika project belum ada di komputer.")

    with st.container(border=True):
        st.subheader("1. Clone ke folder Laragon")
        st.code(
            """cd C:\\laragon\\www
git clone https://github.com/Ardi237/tubes_paw.git
cd tubes_paw""",
            language="powershell",
        )

    with st.container(border=True):
        st.subheader("2. Pasang dependency")
        st.code(
            """composer install
npm install
Copy-Item .env.example .env
php artisan key:generate""",
            language="powershell",
        )

    with st.container(border=True):
        st.subheader("3. Siapkan database")
        st.write("Nyalakan MySQL dari Laragon dan buat database kosong bernama `tubes_paw`.")

    with st.container(border=True):
        st.subheader("4. Ubah konfigurasi pada file .env")
        st.write("Buka file `.env` di folder utama project, lalu sesuaikan bagian database berikut.")
        st.code(
            """DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=tubes_paw
DB_USERNAME=root
DB_PASSWORD=password_mysql_kalian""",
            language="dotenv",
        )
        st.warning(
            "Ganti `password_mysql_kalian` dengan password MySQL di komputer masing-masing. "
            "Jika akun MySQL memang tidak memakai password, biarkan menjadi `DB_PASSWORD=`."
        )

    with st.container(border=True):
        st.subheader("5. Jalankan migration")
        st.code("php artisan migrate", language="powershell")

    st.warning("Jangan kirim file `.env`, folder `vendor`, `node_modules`, atau database lokal ke GitHub.")


def show_update_guide() -> None:
    st.title("Ambil Perubahan Terbaru")
    member = member_selector("update_member")
    branch = member["branch"]
    st.write(f"Perintah berikut sudah memakai branch milik **{member['name']}**.")

    with st.container(border=True):
        st.subheader("1. Perbarui main")
        st.code(
            """cd C:\\laragon\\www\\tubes_paw
git switch main
git pull origin main""",
            language="powershell",
        )

    with st.container(border=True):
        st.subheader("2. Masuk dan perbarui branch sendiri")
        st.code(
            f"""git switch {branch}
git pull origin {branch}""",
            language="powershell",
        )

    st.info(
        "Integrasi perubahan dari main ke branch anggota dilakukan setelah koordinasi dengan Ardi. "
        "Panduan ini sengaja tidak menjalankan merge otomatis."
    )


def show_push_guide() -> None:
    st.title("Kirim Perubahan Sendiri")
    member = member_selector("push_member")
    branch = member["branch"]
    st.write(f"Kirim pekerjaan **{member['name']}** ke `{branch}`.")

    with st.container(border=True):
        st.subheader("1. Periksa perubahan")
        st.code(
            """git status
git diff
git add <file-yang-memang-terkait>
git diff --staged""",
            language="powershell",
        )

    with st.container(border=True):
        st.subheader("2. Buat commit")
        st.code(
            'git commit -m "feat(modul): ringkasan perubahan"',
            language="powershell",
        )
        st.markdown(
            "Gunakan `feat` untuk fitur, `fix` untuk bug, `refactor` untuk perubahan struktur, "
            "`test` untuk pengujian, dan `docs` untuk dokumentasi."
        )

    with st.container(border=True):
        st.subheader("3. Push ke branch sendiri")
        st.code(
            f"""# Push pertama
git push -u origin {branch}

# Push berikutnya
git push""",
            language="powershell",
        )

    st.warning("Jangan push langsung ke `main` dan jangan memakai `git add .` sebelum memeriksa semua perubahan.")

    with st.container(border=True):
        st.subheader("4. Beri kabar kepada Ardi")
        st.markdown(
            f"""
            - **Pemilik:** {member['name']}
            - **Branch:** `{branch}`
            - Ringkasan fitur yang selesai.
            - Migration atau dependency yang ditambahkan.
            - Cara menguji fitur.
            - Screenshot halaman normal, data kosong, dan validasi bila relevan.
            """
        )

    with st.container(border=True):
        st.subheader("Periksa sebelum selesai")
        st.markdown(
            """
            - `php artisan migrate` berhasil.
            - `php artisan test` berhasil atau kegagalannya sudah dijelaskan.
            - Halaman tidak error ketika data masih kosong.
            - `git status` tidak memuat `.env`, `vendor`, `node_modules`, database, cache, atau log.
            - Pemilik fitur dapat menjelaskan route, controller, validasi, Blade, model, dan relasinya.
            """
        )

    st.info("Ardi yang meninjau dan menggabungkan branch anggota ke `main`.")


if "page" not in st.session_state:
    st.session_state["page"] = "Beranda"
if "member_menu" not in st.session_state:
    st.session_state["member_menu"] = "Beranda"

st.sidebar.title("Papan Tim PAW2")
st.sidebar.caption("Pilih nama untuk melihat detail tugas.")
st.sidebar.radio(
    "Anggota",
    MEMBER_MENU,
    key="member_menu",
    on_change=sync_member_menu,
)
if st.session_state["page"] not in MEMBER_MENU:
    st.sidebar.button(
        "Kembali ke beranda",
        use_container_width=True,
        on_click=set_page,
        args=("Beranda",),
    )
st.sidebar.divider()
st.sidebar.caption("Papan ini berdiri sendiri dan tidak menjadi bagian aplikasi Laravel.")

page = st.session_state["page"]

if page == "Beranda":
    show_home()
elif page in TEAM_BY_NAME:
    show_member(TEAM_BY_NAME[page])
elif page == PAGE_CLONE:
    show_clone_guide()
elif page == PAGE_UPDATE:
    show_update_guide()
elif page == PAGE_SEND:
    show_push_guide()
