CREATE TABLE desa (
    desa_id SERIAL PRIMARY KEY,

    kecamatan_id INT NOT NULL,

    nama_desa VARCHAR(100) NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_kecamatan
        FOREIGN KEY (kecamatan_id)
        REFERENCES kecamatan(kecamatan_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);