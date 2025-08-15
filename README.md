# RoboTeleton - Bot de Consulta NF-e

Este projeto automatiza a consulta de notas fiscais eletrônicas (NF-e) usando Playwright para automação web, com arquitetura orientada a objetos e gerenciamento automático de cookies.

## 🏗️ Arquitetura

O projeto foi refatorado para usar orientação a objetos com as seguintes classes:

- **`Config`**: Gerencia configurações e credenciais
- **`BrowserManager`**: Gerencia navegador e cookies
- **`HCaptchaLogin`**: Gerencia login no hCaptcha
- **`NFEConsulta`**: Gerencia consulta de NF-e
- **`RoboTeleton`**: Classe principal que orquestra todo o processo

## ✨ Funcionalidades

- 🔐 **Login automático** no hCaptcha via Google
- 🍪 **Gerenciamento automático de cookies** para sessões persistentes
- 🤖 **Resolução automática de captcha** com fallback manual
- 📋 **Consulta automática de NF-e** na Receita Federal
- 💾 **Salvamento inteligente** de resultados em HTML e JSON
- 📸 **Screenshots automáticos** em caso de erro
- ⚙️ **Configuração flexível** via arquivo .env

## 📋 Pré-requisitos

- Python 3.7 ou superior
- Google Chrome instalado
- Conexão com internet

## 🚀 Instalação

1. **Instalar dependências Python:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Instalar navegadores do Playwright:**
   ```bash
   playwright install
   ```

## ⚙️ Configuração

### Opção 1: Arquivo .env (Recomendado)
Crie um arquivo `.env` na raiz do projeto:
```env
EMAIL=seu_email@gmail.com
SENHA=sua_senha_aqui
CHAVE_ACESSO=chave_de_acesso_da_nfe
```

### Opção 2: Configuração Interativa
Execute o programa e ele solicitará as credenciais automaticamente.

## 🎯 Execução

### Execução Principal
```bash
python main.py
```

### Execução Direta
```bash
python robo_teleton.py
```

## 📁 Arquivos Gerados

- **`resultado.html`**: Resultado completo da consulta
- **`dados_nfe.json`**: Dados extraídos da NF-e
- **`cookies.json`**: Cookies da sessão para reutilização
- **`erro_login.png`**: Screenshot em caso de erro no login
- **`captcha_manual.png`**: Screenshot quando captcha precisa ser resolvido manualmente
- **`erro_consulta.png`**: Screenshot em caso de erro na consulta

## 🔧 Configurações Avançadas

### Timeouts
Edite `config.py` para ajustar:
- `timeout_padrao`: Timeout padrão para operações (10s)
- `timeout_captcha`: Timeout para resolução de captcha (15s)

### Caminho do Chrome
Edite `config.py` para ajustar:
- `chrome_path`: Caminho para o executável do Chrome

## 🚨 Tratamento de Erros

- **Login falhou**: Tenta resolução manual
- **Captcha não resolvido**: Permite resolução manual
- **Timeout**: Screenshots automáticos para debug
- **Cookies inválidos**: Recria sessão automaticamente

## 📝 Logs e Debug

O sistema fornece logs detalhados com emojis para facilitar o acompanhamento:
- 🚀 Inicialização
- 🔧 Configuração
- 🌐 Navegador
- 🔐 Login
- 📋 Consulta
- ✅ Sucesso
- ❌ Erro
- ⚠ Aviso

## 🔒 Segurança

- Credenciais são salvas localmente no arquivo `.env`
- Cookies são salvos localmente para reutilização
- Nenhuma informação é enviada para servidores externos

## 🆘 Solução de Problemas

### "Python não é reconhecido"
- Instale o Python e marque "Add to PATH"
- Reinicie o terminal

### "pip não é reconhecido"
- Use `python -m pip` em vez de `pip`

### Erro de permissão
- Execute o terminal como Administrador

### Chrome não encontrado
- Verifique se o Chrome está instalado no caminho padrão
- Edite `config.py` para ajustar o caminho

## 📄 Licença

Este projeto é para uso educacional e de automação pessoal.
