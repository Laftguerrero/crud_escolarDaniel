@echo off
set OUTPUT="codigo_django.txt"
if exist %OUTPUT% del %OUTPUT%

echo Recopilando codigo fuente del proyecto Django...

for /R %%f in (*.py *.html *.css *.js) do (
    if /I not "%%~nxf"=="__init__.py" (
        echo %%f | findstr /i /c:"\venv" /c:"\env" /c:"\.venv" /c:"\__pycache__" /c:"\migrations" >nul
        if errorlevel 1 (
            echo ================================================================== >> %OUTPUT%
            echo Archivo: %%~nxf >> %OUTPUT%
            echo Ruta: %%f >> %OUTPUT%
            echo ================================================================== >> %OUTPUT%
            type "%%f" >> %OUTPUT%
            echo. >> %OUTPUT%
            echo. >> %OUTPUT%
        )
    )
)

echo Exportacion completa. El codigo se guardo en %OUTPUT%
pause