# Sidebar Page Starter

Template untuk plugin yang menambah halaman sidebar + system prompt ke Smara Desktop.

## Apa yang didapat

| Contribution | Efek |
|---|---|
| `sidebar_page` | Item baru muncul di sidebar (dengan icon & group) |
| `system_prompt` | Instruksi ditambahkan ke prompt agent saat plugin enabled (maks ~500 token gabungan semua plugin) |

## Batasan saat ini (jujur)

- Halaman sidebar menampilkan **deskripsi plugin** (placeholder) — render HTML kustom belum didukung; sedang di roadmap Fase 4.3.
- `contributions.tools` masih metadata — eksekusi tool kustom menyusul di Fase 4.2.
- Yang sudah berfungsi penuh: **theme contribution** dan **system_prompt injection**.

## Cara pakai

1. Copy folder ini, edit `smara-plugin.json` (id unik, lowercase-dash).
2. Push ke repo publik GitHub Anda.
3. Tambahkan entry `registry.json` di repo ini via PR (lihat CONTRIBUTING.md).
