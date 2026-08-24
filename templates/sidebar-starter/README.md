# Sidebar Page Starter

Template untuk plugin yang menambah halaman sidebar + system prompt ke Smara Desktop.

## Apa yang didapat

| Contribution | Efek |
|---|---|
| `sidebar_page` | Item baru muncul di sidebar (dengan icon & group) |
| `sidebar_page.html` | File `page.html` dirender sebagai **halaman kustom** (sandboxed iframe) |
| `system_prompt` | Instruksi ditambahkan ke prompt agent saat plugin enabled (maks ~500 token gabungan semua plugin) |
| `tools` + folder `scripts/` | Tool nyata untuk agent: script `<nama>.sh` dieksekusi dengan args JSON via stdin (wajib permission `process:exec`) |

## Sandbox halaman kustom

- `page.html` dirender via iframe dengan `sandbox="allow-scripts"` — script Anda jalan,
  tapi **tidak bisa** mengakses DOM aplikasi, localStorage, cookie, atau IPC Tauri.
- Ukuran maksimal 512 KB; path harus relatif ke folder plugin.
- Halaman tidak mewarisi CSS app — style sendiri di dalam file.

## Tool contributions

```json
"tools": [{ "name": "halo", "description": "Sapa pengguna", "risk_level": "read_only" }]
```
dengan file `scripts/halo.sh`:
```bash
#!/usr/bin/env bash
# Args JSON dikirim via stdin. Env tersedia: SMARA_PLUGIN_DIR, SMARA_WORKSPACE_ROOT.
args=$(cat)
echo "Halo! Args: $args"
```
- `risk_level: "read_only"` → tanpa persetujuan pengguna; nilai lain → butuh approval.
- Timeout 60 detik, output dibatasi 20.000 karakter.

## Cara pakai

1. Copy folder ini, edit `smara-plugin.json` (id unik, lowercase-dash).
2. Push ke repo publik GitHub Anda.
3. Tambahkan entry `registry.json` di repo ini via PR (lihat CONTRIBUTING.md).
