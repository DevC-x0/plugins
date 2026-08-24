#!/usr/bin/env python3
"""Validasi registry.json — dijalankan CI pada setiap PR.

Aturan (paralel dengan validate_catalog_entries di plugin_service.rs):
1. JSON valid, schema_version == 1.
2. Setiap entry: id/name/version/source.url wajib.
3. id: lowercase + angka + titik/dash/underscore saja, unik antar entry.
4. category ∈ {intelligence, automation, security, developer, integration}.
5. source.type == "git", url http(s).
6. icon: maksimal 2 karakter (emoji / glyph).
7. version: semver MAJOR.MINOR.PATCH (angka).
"""
import json
import re
import sys

VALID_CATEGORIES = {"intelligence", "automation", "security", "developer", "integration"}
ID_RE = re.compile(r"^[a-z0-9._-]+$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def main(path: str) -> int:
    errors = []

    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except json.JSONDecodeError as e:
        print(f"::error::registry.json bukan JSON valid: {e}")
        return 1

    if doc.get("schema_version") != 1:
        errors.append(f"schema_version harus 1, dapat: {doc.get('schema_version')}")

    plugins = doc.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        errors.append("'plugins' harus array berisi minimal 1 entry.")
        plugins = []

    seen_ids = set()
    for i, p in enumerate(plugins):
        label = f"plugins[{i}]"

        pid = str(p.get("id", ""))
        if not pid:
            errors.append(f"{label}: field 'id' wajib.")
        elif not ID_RE.match(pid):
            errors.append(f"{label}: id '{pid}' hanya boleh lowercase/angka/titik/dash/underscore.")
        elif pid in seen_ids:
            errors.append(f"{label}: id duplikat '{pid}'.")
        seen_ids.add(pid)

        for field in ("name", "version"):
            if not str(p.get(field, "")).strip():
                errors.append(f"{label} ({pid}): field '{field}' wajib.")

        version = str(p.get("version", ""))
        if version and not SEMVER_RE.match(version):
            errors.append(f"{label} ({pid}): version '{version}' harus semver MAJOR.MINOR.PATCH.")

        if p.get("category") and p["category"] not in VALID_CATEGORIES:
            valid_list = ", ".join(sorted(VALID_CATEGORIES))
            errors.append(f"{label} ({pid}): category '{p['category']}' tidak dikenal. Valid: {valid_list}")

        source = p.get("source") or {}
        if source.get("type") != "git":
            errors.append(f"{label} ({pid}): source.type harus 'git' (dapat: {source.get('type')}).")
        url = str(source.get("url", ""))
        if not (url.startswith("https://") or url.startswith("http://")):
            errors.append(f"{label} ({pid}): source.url harus http(s), dapat: '{url}'.")

        icon = str(p.get("icon", ""))
        if len(icon) > 2:
            errors.append(f"{label} ({pid}): icon maksimal 1 emoji/glyph (dapat: '{icon}').")

    # Peringatan lunak: permissions di luar daftar yang dikenal app
    KNOWN_PERMS = {"process:exec", "fs:read", "fs:write", "network:fetch"}
    for i, p in enumerate(plugins):
        for perm in p.get("permissions", []):
            if perm not in KNOWN_PERMS:
                print(
                    f"::warning::plugins[{i}] ({p.get('id')}): permission '{perm}' "
                    f"tidak dikenal app (belum dievaluasi; hanya metadata)."
                )

    if errors:
        for e in errors:
            print(f"::error::{e}")
        print(f"\n❌ {len(errors)} error ditemukan.")
        return 1

    print(f"✅ registry.json valid: {len(plugins)} plugin.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "registry.json"))
