# Mapping Document

## Project

Grant Proposal ETL Pipeline

---

## Source Data

| Item | Value |
|------|-------|
| Source | Grant Proposal ETL Pipeline |
| Source | Microsoft Excel |
| Source File | USULAN_PROPOSAL_HIBAH_PERUBAHAN_2025_FINAL_5M.xlsx |
| Database | PostgreSQL |
| ETL Tool | Python (Pandas + SQLAlchemy) |
| Author | Wahid Ivan Saputra |
| Version | 1.0 |
| Last Update | 2026-07-03 |
---

## Mapping Data

| No | Source Sheet | Source Column | Sample Data | Target Table | Target Column | PostgreSQL Type | Nullable | Transformation | Business Rule | Notes |
|----|--------------|---------------|-------------|--------------|---------------|-----------------|----------|----------------|---------------|-------|
|1|LP KEAGAMAAN / MASJID|NAMA LEMBAGA|PONDOK PESANTREN...|lembaga|nama_lembaga|VARCHAR(255)|NO|Trim()|Tidak boleh kosong|Master Lembaga|
|2|LP KEAGAMAAN / MASJID|ALAMAT LEMBAGA|DERSONO RT 04...|lembaga|alamat|TEXT|YES|Trim()|-|Alamat lengkap|
|3|LP KEAGAMAAN / MASJID|DESA|GONDANG RAWE|lembaga|desa_id|INTEGER|NO|Lookup FK Desa|Harus ada pada master desa|Foreign Key|
|4|LP KEAGAMAAN / MASJID|KECAMATAN|ANDONG|lembaga|kecamatan_id|INTEGER|NO|Lookup FK Kecamatan|Harus ada pada master kecamatan|Foreign Key|
|5|LP KEAGAMAAN / MASJID|KABUPATEN|BOYOLALI|lembaga|kabupaten_id|INTEGER|NO|Lookup FK Kabupaten|Harus ada pada master kabupaten|Foreign Key|
|6|LP KEAGAMAAN / MASJID|NAMA KEPALA LEMBAGA / PENGASUH|Masykuri Asyroful Anam|lembaga|nama_kepala|VARCHAR(255)|YES|Trim()|-|-|
|7|LP KEAGAMAAN / MASJID|NO HP KEPALA|081329948135|lembaga|no_hp|VARCHAR(20)|YES|Trim(), Remove Space|-|Nomor HP|
|8|LP KEAGAMAAN / MASJID|TANGGAL PROPOSAL|2025-04-24|proposal|tanggal_proposal|DATE|NO|Parse Date|Format YYYY-MM-DD|Proposal|
|9|LP KEAGAMAAN / MASJID|KEGUNAAN|Pembangunan Ruang Kelas|proposal|kegunaan|TEXT|YES|Trim()|-|-|
|10|LP KEAGAMAAN / MASJID|RAB|150000000|proposal|rab|NUMERIC(15,2)|YES|Numeric|-|Nilai RAB|
|11|LP KEAGAMAAN / MASJID|USULAN|50000000|proposal|usulan|NUMERIC(15,2)|YES|Numeric|>=0|Nilai Usulan|
|12|LP KEAGAMAAN / MASJID|REKOMENDASI KEMENAG|ADA|dokumen|rekomendasi_kemenag|BOOLEAN|YES|ADA→TRUE, TIDAK ADA→FALSE|-|Dokumen|
|13|LP KEAGAMAAN / MASJID|PROFIL|ADA|dokumen|profil|BOOLEAN|YES|ADA→TRUE, TIDAK ADA→FALSE|-|Dokumen|
|14|LP KEAGAMAAN / MASJID|SUSUNAN PENGURUS|ADA|dokumen|susunan_pengurus|BOOLEAN|YES|ADA→TRUE, TIDAK ADA→FALSE|-|Dokumen|
|15|LP KEAGAMAAN / MASJID|SURAT DOMISILI|ADA|dokumen|surat_domisili|BOOLEAN|YES|ADA→TRUE, TIDAK ADA→FALSE|-|Dokumen|
|16|LP KEAGAMAAN|IJIN OPERASIONAL / SIMAS|ADA|dokumen|ijin_operasional|BOOLEAN|YES|ADA→TRUE, TIDAK ADA→FALSE|-|Khusus LP Keagamaan|
|17|LP KEAGAMAAN|NO IJIN OPERASIONAL|024190 Tahun 2022|dokumen|nomor_ijin|VARCHAR(100)|YES|Trim()|-|-|
|18|LP KEAGAMAAN|TGL IJIN OPERASIONAL|11 Maret 2022|dokumen|tanggal_ijin|DATE|YES|Parse Date|-|-|
|19|MASJID|SIMAS|ADA|dokumen|simas|BOOLEAN|YES|ADA→TRUE, TIDAK ADA→FALSE|-|Khusus Masjid|
|20|MASJID|NOMOR SIMAS/SEJENISNYA|01.4.14.24.12.000029|dokumen|nomor_simas|VARCHAR(100)|YES|Trim()|-|-|
|21|LP KEAGAMAAN / MASJID|KET|ZAM|proposal|keterangan|VARCHAR(100)|YES|Uppercase()|-|Keterangan|