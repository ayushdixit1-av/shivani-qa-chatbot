@echo off
title Gaura Pant Shivani AI Chatbot
echo ===================================================
echo Starting Gaura Pant 'Shivani' AI Persona Server...
echo ===================================================
start "" http://localhost:8085
where py >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    py server.py
) else (
    python server.py
)
pause
