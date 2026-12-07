# Papan Kerja Tim PAW2

Project Streamlit mandiri untuk menampilkan pembagian kerja seluruh anggota tim. Project ini tidak terhubung ke kode Laravel, tidak memakai database, dan tidak membutuhkan login.

Beranda menyediakan tiga tombol panduan:

- cara menarik project pertama kali;
- cara mengambil perubahan terbaru; dan
- cara mengirim perubahan ke branch sendiri.

Menu kiri berisi nama anggota. Setiap halaman anggota menjelaskan fokus pekerjaan, standar minimum, tabel dan relasi, serta batas integrasi. Checklist pemberitahuan kepada Ardi tersedia pada akhir panduan pengiriman perubahan.

## Menjalankan papan

```powershell
git clone https://github.com/Ardi237/pawpatrol.git
cd pawpatrol
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Buka alamat yang muncul di terminal, biasanya `http://localhost:8501`.

Folder ini boleh dipindahkan atau dibuat sebagai repository terpisah. Jangan menaruhnya di dalam repository Laravel `tubes_paw`.
