CREATE TABLE dokumen (

    dokumen_id SERIAL PRIMARY KEY,

    proposal_id INT NOT NULL,

    rekomendasi_kemenag BOOLEAN,

    profil BOOLEAN,

    susunan_pengurus BOOLEAN,

    surat_domisili BOOLEAN,

    izin_operasional BOOLEAN,

    no_izin_operasional VARCHAR(100),

    tanggal_izin DATE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_proposal
        FOREIGN KEY (proposal_id)
        REFERENCES proposal(proposal_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);