@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0herramientas\crear_texturas_pc.ps1" -Origen "%~1"
pause
