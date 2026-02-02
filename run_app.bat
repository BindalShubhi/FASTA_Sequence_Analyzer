@echo off
cd /d %~dp0

echo Starting Fasta Sequence Analyzer...
echo Please wait. The app will open in your browser.

C:\Users\Dell\Python\Python312\python.exe -m streamlit run app.py

pause