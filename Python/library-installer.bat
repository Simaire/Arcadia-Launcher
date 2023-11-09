::library-installer by Simaire v-1.0.0

@echo off
title library-istaller
cls

cd python-3.11.3
python pip.pyz -V
python pip.pyz install fastapi
python pip.pyz install pycryptodome
pause