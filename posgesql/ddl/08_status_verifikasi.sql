CREATE TABLE status_verifikasi (
    status_id SERIAL PRIMARY KEY,
    nama_status VARCHAR(50) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);