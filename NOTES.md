# Cold email formula — build notes

## Winner study (bar to beat)
- yang saya tiru dari juara hazel-harbor-63: subject pertanyaan kerugian konkret ("Call-outs billed at day rate?"), adegan jam persis, bukti angka, CTA gratis satu langkah tanpa basa-basi.
- yang saya tiru dari juara ivansanvio781: format "fill slots only", tiap slot placeholder berisi instruksi + nilai contoh persis, lalu EXAMPLE terisi membuktikan portabilitas.
- yang saya tiru dari juara lufiaq: slot padat berangka persis + aturan kondisional per kasus (di sini: tak ada trigger -> buka dengan peer proof, jangan karang kejadian) + contoh terisi.

## 7 kandidat angle
1. Trigger-event + loss: opener dari kejadian bertanggal di perusahaan prospek (hire/launch/branch), lalu biaya bottleneck-nya; CTA teardown 12 menit balas 1 kata. Paling personal, portabel ke produk apa pun.
2. Peer-proof: buka dengan perusahaan sejenis + angka hasil; kuat bila tak ada trigger, tapi butuh bukti nyata dan mudah terdengar karangan.
3. Free teardown/audit: tawarkan bedah proses prospek gratis tanpa call; CTA sangat rendah gesekan, tapi tanpa opener personal terasa massal.
4. Breakup/permission: "boleh saya tutup ini?" sejak email pertama; jujur dan pendek, tapi menyia-nyiakan email pertama untuk follow-up.
5. Competitor-switch: sebut kompetitor yang dipakai prospek + celahnya; tajam, tapi butuh intel kompetitor, tidak portabel, risiko klaim palsu.
6. Cost-of-delay calculator: hitung biaya per minggu dari status quo; angka konkret, tapi butuh data prospek yang belum tentu ada dan cepat jadi statistik karangan.
7. Wrong-person/referral: minta diarahkan ke pemilik masalah; sopan, tapi CTA lemah dan bukan formula jualan yang siap kirim.

## Dibuang (2 terlemah)
- Kandidat 5 competitor-switch dibuang: tidak portabel ke produk/pasar apa pun dan mengundang klaim kompetitor yang tak terverifikasi.
- Kandidat 7 wrong-person dibuang: CTA-nya minta rujukan, bukan langkah maju; juri menilai formula yang benar-benar dikirim ke prospek, bukan surat pengantar.

## Terpilih
Hibrida kandidat 1 (inti) + 2 (fallback kondisional bila tak ada trigger) + 3 (CTA teardown) + 4 (follow-up Day 3 dengan jalan keluar 1/2). Empat subject beda angle: kerugian manual, trigger, peer proof, teardown. Placeholder instruktif berisi contoh nilai; angka contoh jelas isian slot, proof slot wajib peer + angka yang benar. Satu CTA saja: balas "send".

## Verifikasi
- Panjang entry final: 981 karakter (988 byte UTF-8) dihitung dengan python len() atas /output/entry.txt setelah `python3 -P -s main.py` — 98,1% dari cap 1000.
- Unsur prompt: 4 varian subject, opener terpersonalisasi, satu CTA, follow-up Day 3, contoh terisi.
