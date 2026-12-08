#!/usr/bin/env python3
"""Pemeriksa struktur Receipts, Please. Hanya pustaka standar Python.

Jalankan dari mana saja:  python3 scripts/check.py
Keluar dengan kode 1 kalau ada ERROR. WARN tidak menggagalkan.
Hanya membaca; tidak mengubah file apa pun.
"""
import glob
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
os.chdir(ROOT)
errors, warns = [], []


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


# 1. Skill: frontmatter, nama = folder, deskripsi <= 1024, <= 500 baris
for p in sorted(glob.glob("skills/*/SKILL.md")):
    t = read(p)
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    if not m:
        errors.append(f"{p}: frontmatter tidak ada")
        continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r'^description:\s*"(.*)"\s*$', fm, re.M)
    folder = p.split("/")[1]
    if not name or name.group(1).strip() != folder:
        errors.append(f"{p}: name tidak sama dengan nama folder ({folder})")
    if not desc:
        errors.append(f"{p}: description tidak ada atau tidak diapit tanda kutip")
    elif len(desc.group(1)) > 1024:
        errors.append(f"{p}: description {len(desc.group(1))} karakter, batas 1024")
    if t.count("\n") > 500:
        warns.append(f"{p}: lebih dari 500 baris, pecah ke references/")

# 2. Link relatif tidak boleh putus
for p in glob.glob("**/*.md", recursive=True):
    for link in re.findall(r"\]\(([^)#\s]+)\)", read(p)):
        if link.startswith(("http://", "https://", "mailto:")):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), link))):
            errors.append(f"{p}: link putus -> {link}")

# 3. Salinan aturan di dalam skill harus sama persis dengan receipts.md
bundled = "skills/receipts/references/rules.md"
if not os.path.exists(bundled):
    errors.append(f"{bundled} tidak ada (jalankan scripts/sync-rules.sh)")
elif read(bundled) != read("receipts.md"):
    errors.append(f"{bundled} beda dari receipts.md (jalankan scripts/sync-rules.sh)")

# 4. Aturan RP-xx: terdefinisi sekali, terpakai di skill, tercakup di AGENTS.md
headings = re.findall(r"^#### (RP-\d\d)", read("receipts.md"), re.M)
rules = set(headings)
n = len(rules)
if n == 0:
    errors.append("receipts.md: tidak ada aturan RP-xx ditemukan")
if len(headings) != n:
    errors.append("receipts.md: ada heading aturan duplikat")
skill_text = "".join(read(p) for p in glob.glob("skills/**/SKILL.md", recursive=True))
for r in sorted(rules):
    if r not in skill_text:
        warns.append(f"{r} tidak disebut di SKILL.md mana pun")
    if r not in read("AGENTS.md"):
        warns.append(f"{r} tidak ada di AGENTS.md (jalur copy manual jadi lebih longgar)")
for p in glob.glob("**/*.md", recursive=True):
    unknown = set(re.findall(r"RP-\d\d", read(p))) - rules
    if unknown and not p.startswith("docs/"):
        errors.append(f"{p}: menyebut aturan yang tidak ada {sorted(unknown)}")

# 5. Angka jumlah aturan di dokumentasi harus cocok dengan jumlah aturan
for p in ["README.md", "README.en.md", "GUIDE.md", "receipts.md",
          "skills/receipts/SKILL.md"]:
    for num in re.findall(r"\b(\d+)\s+(?:aturan|rules)\b", read(p)):
        if int(num) != n:
            errors.append(f"{p}: menyebut {num} aturan, padahal ada {n}")

# 6. VERSION
if not re.fullmatch(r"\d+\.\d+\.\d+", read("VERSION").strip()):
    errors.append("VERSION: format harus MAJOR.MINOR.PATCH")

for w in warns:
    print("WARN ", w)
for e in errors:
    print("ERROR", e)
print(f"\n{len(rules)} aturan, {len(glob.glob('skills/*/SKILL.md'))} skill, "
      f"{len(errors)} error, {len(warns)} warn")
sys.exit(1 if errors else 0)
