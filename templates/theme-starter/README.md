# Theme Starter

Template minimal untuk membuat tema Smara Desktop.

## Cara pakai

1. Fork repo ini, copy folder `templates/theme-starter/` menjadi folder baru.
2. Edit `smara-plugin.json` — ganti `id`, `name`, `author`, `description`.
3. Edit `theme.css` — ganti nilai token warna (lihat komentar di file).
4. Buat **repo publik baru** di GitHub Anda (mis. `theme-nama-anda`) dan push ke sana.
5. Tambahkan entry di `registry.json` repo ini (lihat CONTRIBUTING.md), buka PR.

## Preview cepat tanpa publish

- Buka Smara Desktop → Plugins → Pasang dari Sumber → "Local Folder Path" → arahkan ke folder template Anda → Install.
- Tema muncul di Settings → Theme dropdown setelah plugin diaktifkan.

## Tips desain

- Pakai [oklch.com](https://oklch.com) untuk memilih warna — konsisten dengan sistem app.
- Kontras minimum: teks utama vs canvas ≥ 7:1 (WCAG AA).
- Test terang & gelap: pastikan `--accent-text` terbaca di atas `--accent`.
