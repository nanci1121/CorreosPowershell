# Script para configurar registro de Outlook/Exchange
# Este script debe ejecutarse en el contexto del usuario afectado.

Write-Host "Configurando claves de registro para Outlook..." -ForegroundColor Cyan

# 1. HKEY_CURRENT_USER\Software\Microsoft\Exchange -> "AlwaysUseMSOAuthForAutoDiscover" = 1
$PathExchange = "HKCU:\Software\Microsoft\Exchange"
$NameExchange = "AlwaysUseMSOAuthForAutoDiscover"
$Value = 1

if (!(Test-Path $PathExchange)) {
    New-Item -Path $PathExchange -Force | Out-Null
    Write-Host "Creada ruta: $PathExchange" -ForegroundColor Green
}

New-ItemProperty -Path $PathExchange -Name $NameExchange -Value $Value -PropertyType DWORD -Force | Out-Null
Write-Host "Valor configurado: $NameExchange = 1" -ForegroundColor Green

# 2. HKEY_CURRENT_USER\Software\Microsoft\Office\16.0\Outlook\AutoDiscover -> "ExcludeExplicitO365EndPoint" = 1
$PathOutlook = "HKCU:\Software\Microsoft\Office\16.0\Outlook\AutoDiscover"
$NameOutlook = "ExcludeExplicitO365EndPoint"

if (!(Test-Path $PathOutlook)) {
    # -Force crea las claves padres si faltan (Office\16.0\Outlook...)
    New-Item -Path $PathOutlook -Force | Out-Null
    Write-Host "Creada ruta: $PathOutlook" -ForegroundColor Green
}

New-ItemProperty -Path $PathOutlook -Name $NameOutlook -Value $Value -PropertyType DWORD -Force | Out-Null
Write-Host "Valor configurado: $NameOutlook = 1" -ForegroundColor Green

Write-Host "Proceso completado correctamente." -ForegroundColor Cyan
Write-Host "Por favor reinicie Outlook para aplicar los cambios." -ForegroundColor Yellow
