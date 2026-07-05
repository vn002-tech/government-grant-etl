CREATE TABLE lembaga (

    lembaga_id SERIAL PRIMARY KEY,

    nama_lembaga VARCHAR(255) NOT NULL,

    alamat TEXT,

    desa_id INT NOT NULL,

    nama_kepala VARCHAR(150),

    no_hp VARCHAR(20),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_desa
        FOREIGN KEY (desa_id)
        REFERENCES desa(desa_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);