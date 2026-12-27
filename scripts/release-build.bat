@echo off
rem Builds the signed release AABs for mobile and wear (BL-035, BL-093).
rem The work is done by release-build.ps1. See README.md for usage.
rem pwsh (PowerShell 7) is preferred: Windows PowerShell 5.1 may mishandle
rem the Japanese comments in the script.
rem Keep this file ASCII with CRLF line endings, or cmd.exe misreads it.
rem Example: release-build.bat
rem Example: release-build.bat -VersionCode 10 -WearVersionCode 1010 -VersionName 1.1.0
where pwsh >nul 2>nul
if %errorlevel%==0 (
    pwsh -NoProfile -ExecutionPolicy Bypass -File "%~dp0release-build.ps1" %*
) else (
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0release-build.ps1" %*
)
exit /b %errorlevel%
