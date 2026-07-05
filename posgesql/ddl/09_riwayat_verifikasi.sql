CREATE TABLE riwayat_verifikasi (
    riwayat_id SERIAL PRIMARY KEY,

    proposal_id INT NOT NULL,

    status_id INT NOT NULL,

    tanggal_verifikasi TIMESTAMP,

    catatan TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (proposal_id)
        REFERENCES proposal(proposal_id),

    FOREIGN KEY (status_id)
        REFERENCES status_verifikasi(status_id)
);