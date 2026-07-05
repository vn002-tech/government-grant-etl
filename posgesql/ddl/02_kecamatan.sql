CREATE TABLE kecamatan (
    kecamatan_id SERIAL PRIMARY KEY,

    kabupaten_id INT NOT NULL,

    nama_kecamatan VARCHAR(100) NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_kabupaten
        FOREIGN KEY (kabupaten_id)
        REFERENCES kabupaten(kabupaten_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);