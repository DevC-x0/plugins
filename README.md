# Smara Plugins Registry

Registry statis katalog plugin **Smara Desktop** (`DevC-x0/plugins`). Aplikasi mengambil file ini via
`raw.githubusercontent.com` (cache 24 jam, fallback bundled saat offline).

**Ingin menerbitkan plugin?** → Baca [CONTRIBUTING.md](CONTRIBUTING.md) — mulai dari
[templates/theme-starter](templates/theme-starter/) (tema, ~15 menit) atau
[templates/sidebar-starter](templates/sidebar-starter/) (halaman sidebar + system prompt).
CI memvalidasi setiap PR otomatis.

## Skema registry.json

```json
{
  "schema_version": 1,
  "updated_at": "<ISO8601>",
  "plugins": [
    {
      "id": "theme.nord-frost",
      "name": "Nord Frost",
      "version": "1.0.0",
      "author": "...",
      "description": "...",
      "category": "integration",   // intelligence | automation | security | developer | integration
      "icon": "❄",                 // emoji / 1 karakter
      "permissions": [],           // process:exec | fs:read | fs:write | network:fetch
      "source": { "type": "git", "url": "https://github.com/...git" },
      "tags": ["theme"]
    }
  ]
}
```

Aturan:
- `id`: lowercase + angka + titik/dash/underscore, unik antar entry.
- `version`: semver `MAJOR.MINOR.PATCH`.
- Entry **tidak** memuat field runtime (`enabled`, `is_builtin`, `created_at_ms`) — itu milik aplikasi.
- Saat ini hanya `source.type: "git"` yang didukung.

## Publish plugin

1. Buat repo plugin berisi minimal `smara-plugin.json` (+ `theme.css` untuk tema):

   ```json
   {
     "id": "theme.contoh",
     "name": "Contoh Theme",
     "version": "1.0.0",
     "author": "Kamu",
     "description": "...",
     "category": "integration",
     "icon": "★",
     "permissions": [],
     "contributions": {
       "theme": { "name": "Contoh Theme", "css": "theme.css" }
     }
   }
   ```

2. Fork repo ini, tambahkan entry ke `registry.json`.
3. Buka PR — CI memvalidasi schema & id unik (TODO: GitHub Actions).
4. Setelah merge, pengguna mendapat update dalam ≤ 24 jam (atau klik refresh di tab Katalog).
