# Desain Komunikasi Visual (DKV) — Kelas XI · Semester 1

Situs materi statis (vanilla TypeScript + Vite) untuk Desain Komunikasi Visual (DKV) kelas XI semester ganjil,
shell yang sama dengan situs mapel lain (akuntansi/mtk/mandarin), nuansa **hijau emerald**.

## Isi
- **6 bab** diurut sesuai naskah: **Fotografi** (Pengenalan Fotografi · Teknik & Komposisi Fotografi) · **Figma** (pengenalan, shortcut, tools, design panel, ikon, studi kasus, praktikum — digabung dalam satu bab) · **Motion Grafis** · **Desain Kemasan (Packaging)** · **Komik** (jenis komik, elemen komik, camera angle, frame size, komposisi, tools & shortcut Photoshop) sesuai kisi-kisi 13 indikator kompetensi
- 52 topik: 7 topik Fotografi, 21 topik Figma (semua materi Figma digabung dalam 1 bab, termasuk materi UI/UX: Design Thinking, User Persona & Empathy Map, Wireframe/Mockup/Prototype, Usability Testing, Auto Layout), 7 topik Motion Grafis, 6 topik Desain Kemasan, 9 topik Komik — tiap topik berisi penjelasan utuh bersubjudul (bukan sekadar poin), inti cepat, tabel, kotak jebakan soal, dan contoh penerapan
- 60 gambar asli (bukan AI): 26 cuplikan antarmuka & tools Figma (screenshot dokumentasi Figma & tutorial) di bab Figma, 6 gambar fotografi (segitiga eksposur, sudut pandang, shot size, komposisi, pencahayaan, bagian DSLR), 6 gambar Motion Grafis (timeline, keyframe, Graph Editor, kinetic typography, storyboard, rasio aspek), 5 gambar Packaging (dieline, tingkat kemasan, mockup 3D, label nilai gizi, klepon), 18 gambar Komik (12 materi komik dari pengguna + 6 diagram referensi); ilustrasi AI hanya untuk hero & cover bab
- **75 soal latihan berpembahasan** (PG, PGK pilih-semua, dan Benar/Salah): 15 Fotografi + 25 Figma (termasuk 10 soal materi UI/UX) + 5 Motion Grafis + 5 Packaging + 25 Komik (15 PG + 10 latihan identifikasi gambar), plus soal esai dan studi kasus dengan contoh jawaban tersembunyi (tombol "Lihat jawaban")
- **Asesmen Figma 25 soal**: Bagian I Latihan PG verbatim naskah materi (1–10, kunci 1B 2C 3A 4B 5C 6A 7B 8C 9B 10A), Bagian II Pemahaman Tools & Shortcut (11–20), Bagian III Studi Kasus Penerapan (21–25) — urutan soal tetap sesuai naskah, direset penuh setelah dinilai
- **Latihan UAS 65 soal** dari bank soal bab 1–6, urutan tetap
- Kuis campuran 12 soal acak dari semua bab, latihan per bab, pencarian materi (Ctrl+K), tema terang/gelap, progress tersimpan di localStorage

## Perintah
- `npm install`
- `npm run dev` — pengembangan
- `npm run build` — typecheck + build ke `dist/`

## Struktur
- `src/content.ts` — seluruh konten (bab, topik, soal latihan) sebagai satu objek `Course`
- `src/asesmen.ts` — 25 soal Asesmen Figma (Bagian I verbatim naskah, Bagian II–III disusun dari materi)
- `src/data.ts` — identitas bab (judul pendek, ikon, tone) + urutan 65 soal Latihan UAS bab 1–6
- `src/app.ts` — router halaman hash + beranda + peta bab + pencarian
- `src/reader.ts` — halaman materi; `src/quiz.ts` — kuis & sesi; `src/ui.ts` / `src/lib.ts` — pranata UI
- `public/assets/` — ilustrasi hero & cover bab 1–11 (jpg), 26 cuplikan antarmuka Figma asli, 17 gambar materi Fotografi/Motion Grafis/Packaging asli, 18 gambar materi Komik asli (webp), favicon; `public/licenses/` — lisensi font OFL
- `assets-src/` — sumber gambar asli (png) sebelum dikonversi ke webp/jpg

Sumber materi: naskah "MATERI FOTOGRAFI DKV Kelas XI" (Fotografi), naskah "Materi Pembelajaran Desain Komunikasi Visual (DKV) — Figma, Kelas XI Semester 1" (Figma, 6 bab), plus kisi-kisi resmi "Desain Motion Grafis dan Desain Kemasan (Packaging)" (13 indikator: 8 Motion Grafis + 5 Packaging).

Sumber materi tambahan: materi Komik (jenis komik, elemen komik, camera angle, frame size, komposisi simetris/asimetris, 17 tools Photoshop & shortcut, contoh penerapan, rangkuman, 15 soal PG + 10 latihan identifikasi gambar) dengan gambar-gambar materi komik yang diberikan pengguna.
