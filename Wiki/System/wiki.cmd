@echo off
rem Double-click: starts the wiki server and opens the doc list.
rem Close the "Wiki Server" window to stop it.
rem
rem No port here on purpose. serve.py reads it from wiki.port (next to
rem index.html) and opens the browser itself once the port is actually bound.
rem This file is byte-identical across every wiki -- sync.py keeps it that way.
rem
rem Comments are ASCII on purpose. cmd.exe reads .cmd files in the OEM codepage
rem (cp949 on Korean Windows) while the repo saves UTF-8, so Korean comments
rem arrive as mojibake and cmd tries to run them as commands.
start "Wiki Server" /min cmd /c "python "%~dp0serve.py" --open || pause"
