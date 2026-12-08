#!/usr/bin/env sh
# Salin receipts.md (sumber utama) ke dalam skill inti, supaya skill
# tetap lengkap waktu terpasang sendirian lewat `npx skills add`.
# Jalankan setiap habis mengedit receipts.md.
set -e
cd "$(dirname "$0")/.."
mkdir -p skills/receipts/references
cp receipts.md skills/receipts/references/rules.md
echo "ok: skills/receipts/references/rules.md disamakan dengan receipts.md"
