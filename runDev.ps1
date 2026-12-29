#!/usr/bin/env pwsh
# Starts the Dedoctive Developer Edition, as "docker compose up -d --wait" does, and says what to do if it can't

Set-Location $PSScriptRoot

if (-not (Test-Path .env)) {
    Copy-Item .env.template .env
    Write-Host "I've made a file named .env in $PSScriptRoot. Fill it in, then run this again."
    exit 1
}

docker compose up -d --wait
if ($LASTEXITCODE -ne 0) {
    Write-Host "`nThe end of its log:`n"
    docker compose logs --tail 20 --no-log-prefix
    exit 1
}

Write-Host "`nDedoctive is running:"
docker compose exec dedoctive printenv DESIGNER_URL FRONTEND_URL
Write-Host "`nStop it with 'docker compose stop', and start it again with this script."
