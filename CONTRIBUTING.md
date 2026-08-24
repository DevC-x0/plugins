# Berkontribusi Plugin ke Smara Marketplace 🧩

Panduan lengkap membuat & menerbitkan plugin Smara Desktop. Tidak perlu izin —
cukup fork → tambah entry → PR. Setelah merge, semua pengguna melihat plugin Anda
dalam ≤ 24 jam (atau klik **⟳ Refresh** di tab Katalog).

---

## Ringkasan Alur

```
1. Buat repo plugin Anda          github.com/ANDA/theme-keren
2. Fork repo registry ini         github.com/DevC-x0/plugins
3. Copy template                  templates/theme-starter/ atau sidebar-starter/
4. Edit manifest + file plugin
5. Tambah 1 entry di registry.json
6. Buka PR → CI validasi otomatis
7. Merge → live di marketplace ✅
```

---

## Langkah 1: Buat Repo Plugin

Plugin = repo GitHub publik berisi minimal `smara-plugin.json`.

**Untuk tema** (paling mudah, ~15 menit):
```bash
git clone https://github.com/DevC-x0/plugins && cd plugins
cp -r templates/theme-starter ../theme-keren && cd ../theme-keren
# Edit smara-plugin.json dan theme.css
git init && git add -A && git commit -m "feat: tema keren v1.0.0"
gh repo create theme-keren --public --source=. --push
```

**Untuk plugin sidebar/prompt**: pakai `templates/sidebar-starter/` dengan cara sama.

### Aturan manifest `smara-plugin.json`

| Field | Wajib | Aturan |
|---|---|---|
| `id` | ✅ | lowercase + angka + `.``-``_`, unik global. Konvensi: `theme.<nama>` untuk tema. |
| `name` | ✅ | Nama tampil, bebas. |
| `version` | ✅ | Semver `MAJOR.MINOR.PATCH`. Naikkan setiap rilis baru. |
| `author` | – | Nama / username GitHub Anda. |
| `description` | – | 1–2 kalimat. |
| `category` | – | Salah satu: `intelligence` `automation` `security` `developer` `integration` |
| `icon` | – | 1 emoji/glyph (mis. `❄`). |
| `permissions` | – | Dari: `process:exec` `fs:read` `fs:write` `network:fetch`. Saat ini metadata; nanti jadi gate nyata. |
| `contributions.theme` | tema | `{ "name": "...", "css": "theme.css" }` |
| `contributions.sidebar_page` | halaman | `{ "id", "title", "icon", "group" }` |
| `contributions.system_prompt` | prompt | Maks ~500 token; digabung dari semua plugin aktif. |

**Contoh manifest tema lengkap**: lihat [`templates/theme-starter/smara-plugin.json`](templates/theme-starter/smara-plugin.json).

---

## Langkah 2: Daftarkan ke Registry

Tambahkan satu entry di `registry.json`:

```json
{
  "id": "theme.keren",
  "name": "Tema Keren",
  "version": "1.0.0",
  "author": "Anda",
  "description": "Tema gelap neon untuk malam produktif.",
  "category": "integration",
  "icon": "🌌",
  "permissions": [],
  "source": {
    "type": "git",
    "url": "https://github.com/ANDA/theme-keren.git"
  },
  "tags": ["theme", "dark"]
}
```

Lalu:
```bash
gh repo fork DevC-x0/plugins --clone   # atau edit via web UI (lebih cepat)
# edit registry.json, commit, push ke fork Anda
gh pr create --fill
```

## Validasi CI (otomatis)

Setiap PR yang menyentuh `registry.json` divalidasi [.github/scripts/validate_registry.py](.github/scripts/validate_registry.py):
id unik & karakter aman, semver, kategori dikenal, url http(s), icon ≤ 1 glyph.
PR merah = lihat log Actions, perbaiki, push ulang.

---

## Update Plugin

Rilis versi baru:

1. Push commit ke repo plugin Anda, update `version` di `smara-plugin.json` (semver naik).
2. Update `version` entry di `registry.json` ini → PR baru.
3. Setelah merge, pengguna yang sudah memasang melihat badge **⬆ Update** di kartu Terpasang.

> Catatan: app membaca `version` dari registry.json, bukan dari repo plugin langsung.
> Lupa mengubah registry.json = pengguna tidak akan melihat update.

## Kriteria Merge (yang kami review)

- ✅ Tema hanya override design tokens — tidak ada aturan komponen, tidak ada `@import`/`url(`.
- ✅ Manifest valid & id masuk akal.
- ✅ Deskripsi jujur; permissions sesuai perilaku nyata plugin.
- ❌ Konten berbahaya/menyesatkan, penamaan yang mengesankan resmi Smara, duplikat fungsionalitas tanpa pembeda.
- Review biasanya < 48 jam.

## Pertanyaan?

Buka [Issue](https://github.com/DevC-x0/plugins/issues) di repo ini.
