@echo off
cd /d "%~dp0"
if exist "%~dp0texturas_pc\rt64.json" set "ROGUESQ_TEXTURE_PACK=%~dp0texturas_pc"
start "" RogueSquadron64Recomp.exe --no-vr --maximized --language es
