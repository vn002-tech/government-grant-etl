CREATE TABLE provinsi (
    provinsi_id SERIAL PRIMARY KEY,
    kode_provinsi VARCHAR(10) UNIQUE,
    nama_provinsi VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);