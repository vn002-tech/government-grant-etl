CREATE TABLE proposal (

    proposal_id SERIAL PRIMARY KEY,

    lembaga_id INT NOT NULL,

    tanggal_proposal DATE,

    kegunaan TEXT,

    rab NUMERIC(18,2),

    usulan NUMERIC(18,2),

    keterangan TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_lembaga
        FOREIGN KEY (lembaga_id)
        REFERENCES lembaga(lembaga_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);