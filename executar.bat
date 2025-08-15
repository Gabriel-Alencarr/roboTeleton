@echo off
echo ========================================
echo    RoboTeleton - Bot de Consulta NF-e
echo    Versao Orientada a Objetos
echo ========================================
echo.

echo Verificando se Python esta instalado...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python nao encontrado!
    echo.
    echo Por favor, instale o Python primeiro:
    echo 1. Acesse: https://www.python.org/downloads/
    echo 2. Baixe e instale a versao mais recente
    echo 3. MARQUE "Add Python to PATH" durante a instalacao
    echo 4. Reinicie este terminal
    echo.
    pause
    exit /b 1
)

echo Python encontrado! Verificando dependencias...
echo.

echo Instalando dependencias...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERRO: Falha ao instalar dependencias!
    pause
    exit /b 1
)

echo.
echo Instalando navegadores do Playwright...
python -m playwright install
if errorlevel 1 (
    echo ERRO: Falha ao instalar navegadores!
    pause
    exit /b 1
)

echo.
echo Tudo pronto! Executando o RoboTeleton...
echo.
echo ========================================
echo    Arquitetura Orientada a Objetos
echo ========================================
echo - Config: Gerenciamento de credenciais
echo - BrowserManager: Navegador e cookies
echo - HCaptchaLogin: Login automatico
echo - NFEConsulta: Consulta de NF-e
echo - RoboTeleton: Orquestracao principal
echo ========================================
echo.
python main.py

echo.
echo Pressione qualquer tecla para sair...
pause >nul
