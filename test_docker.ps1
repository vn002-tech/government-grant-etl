# Validates docker deployment
docker compose up --build -d
Start-Sleep -Seconds 10
docker compose ps
docker compose logs
