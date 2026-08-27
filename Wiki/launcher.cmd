@echo off
rem Launcher. The real script is System\wiki.cmd -- this only forwards to it.
rem The names differ on purpose: two files both called wiki.cmd made it unclear
rem which one to edit. Server settings live in System\wiki.cmd and wiki.port.
rem
rem Comments here are ASCII on purpose. cmd.exe reads .cmd files in the OEM
rem codepage (cp949 on Korean Windows), but the repo saves UTF-8, so Korean
rem comments arrive as mojibake and cmd tries to run them as commands.
rem
rem No .lnk shortcut either: a .lnk bakes in the absolute path from when it was
rem made, and this repo gets cloned to other machines. %~dp0 is this file's own
rem folder, so it resolves correctly wherever the clone lives.
call "%~dp0System\wiki.cmd" %*
