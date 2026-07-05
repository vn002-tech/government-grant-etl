ALTER TABLE lembaga
ADD COLUMN jenis_id INT;

ALTER TABLE lembaga
ADD CONSTRAINT fk_jenis_lembaga
FOREIGN KEY (jenis_id)
REFERENCES jenis_lembaga(jenis_id);