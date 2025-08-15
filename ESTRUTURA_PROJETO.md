# 🏗️ Estrutura do Projeto RoboTeleton

## 📁 Organização dos Arquivos

```
roboTeleton/
├── 📄 main.py                 # Ponto de entrada principal
├── 🏗️ robo_teleton.py        # Classe principal (orquestrador)
├── ⚙️ config.py              # Gerenciamento de configurações
├── 🌐 browser_manager.py     # Gerenciamento do navegador e cookies
├── 🔐 hcaptcha_login.py      # Automação do login no hCaptcha
├── 📋 nfe_consulta.py        # Consulta automática de NF-e
├── 📦 requirements.txt        # Dependências do projeto
├── 🚀 executar.bat           # Script de execução automática
├── 📚 README.md              # Documentação principal
├── 🔧 INSTALAR_PYTHON.md     # Guia de instalação do Python
├── 📋 ESTRUTURA_PROJETO.md   # Este arquivo
└── 📝 env_example.txt        # Exemplo de arquivo .env
```

## 🎯 Classes e Responsabilidades

### 1. **Config** (`config.py`)
**Responsabilidade**: Gerenciar todas as configurações e credenciais
- ✅ Carregar credenciais do arquivo `.env`
- ✅ Solicitar credenciais interativamente se necessário
- ✅ Validar se todas as credenciais estão preenchidas
- ✅ Gerenciar timeouts e configurações do navegador

**Métodos principais**:
- `carregar_credenciais()`: Carrega ou solicita credenciais
- `validar_credenciais()`: Valida se todas as credenciais estão presentes

### 2. **BrowserManager** (`browser_manager.py`)
**Responsabilidade**: Gerenciar o navegador e sessões
- ✅ Inicializar e configurar o Playwright
- ✅ Gerenciar cookies para sessões persistentes
- ✅ Criar novas páginas no contexto
- ✅ Verificar status de login
- ✅ Limpar recursos adequadamente

**Métodos principais**:
- `init_browser()`: Inicializa o navegador
- `carregar_cookies()`: Carrega cookies salvos
- `salvar_cookies()`: Salva cookies da sessão atual
- `verificar_login()`: Verifica se o usuário está logado

### 3. **HCaptchaLogin** (`hcaptcha_login.py`)
**Responsabilidade**: Automatizar o login no hCaptcha
- ✅ Navegar para a página de login
- ✅ Tentar usar cookies existentes primeiro
- ✅ Realizar login via Google se necessário
- ✅ Verificar sucesso do login
- ✅ Salvar cookies após login bem-sucedido

**Métodos principais**:
- `fazer_login()`: Executa o processo completo de login
- `_verificar_login_sucesso()`: Verifica se o login foi bem-sucedido
- `resolver_captcha_manual()`: Permite resolução manual se necessário

### 4. **NFEConsulta** (`nfe_consulta.py`)
**Responsabilidade**: Consultar notas fiscais eletrônicas
- ✅ Navegar para a página de consulta da Receita Federal
- ✅ Preencher chave de acesso automaticamente
- ✅ Resolver captcha automaticamente
- ✅ Aguardar e processar resultados
- ✅ Salvar resultados em HTML e JSON

**Métodos principais**:
- `consultar_nfe()`: Executa a consulta completa
- `_resolver_captcha()`: Tenta resolver captcha automaticamente
- `_salvar_resultados()`: Salva resultados da consulta
- `_extrair_informacoes_nfe()`: Extrai dados específicos da NF-e

### 5. **RoboTeleton** (`robo_teleton.py`)
**Responsabilidade**: Orquestrar todo o processo
- ✅ Inicializar todos os componentes
- ✅ Coordenar a execução das etapas
- ✅ Gerenciar tratamento de erros
- ✅ Limpar recursos adequadamente

**Métodos principais**:
- `inicializar()`: Inicializa todos os componentes
- `executar()`: Executa o processo de automação
- `executar_completo()`: Execução completa com tratamento de erros
- `limpar()`: Limpa recursos e fecha navegador

## 🔄 Fluxo de Execução

```
1. 🚀 INICIALIZAÇÃO
   ├── Config.carregar_credenciais()
   ├── BrowserManager.init_browser()
   ├── BrowserManager.carregar_cookies()
   └── Inicializar componentes (HCaptchaLogin, NFEConsulta)

2. 🔐 LOGIN NO HCAPTCHA
   ├── Verificar se já está logado (usando cookies)
   ├── Se não estiver logado: fazer login via Google
   └── Salvar cookies da nova sessão

3. 📋 CONSULTA DE NF-E
   ├── Navegar para página de consulta
   ├── Preencher chave de acesso
   ├── Resolver captcha (automático ou manual)
   └── Salvar resultados

4. 🧹 LIMPEZA
   ├── Fechar páginas
   ├── Fechar navegador
   └── Limpar recursos do Playwright
```

## 🍪 Sistema de Cookies

### **Persistência de Sessão**
- Cookies são salvos automaticamente após login bem-sucedido
- Na próxima execução, o sistema tenta usar cookies existentes
- Se cookies estiverem inválidos, faz novo login automaticamente

### **Arquivo de Cookies**
- Localização: `cookies.json`
- Formato: JSON com todos os cookies da sessão
- Segurança: Apenas cookies locais, sem envio para servidores externos

## ⚙️ Configurações

### **Arquivo .env**
```env
EMAIL=seu_email@gmail.com
SENHA=sua_senha_aqui
CHAVE_ACESSO=chave_de_acesso_da_nfe
```

### **Configurações Avançadas** (`config.py`)
```python
self.timeout_padrao: int = 10000      # 10 segundos
self.timeout_captcha: int = 15000     # 15 segundos
self.chrome_path: str = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
```

## 🚨 Tratamento de Erros

### **Estratégias de Fallback**
1. **Login falhou**: Tenta resolução manual
2. **Captcha não resolvido**: Permite resolução manual
3. **Timeout**: Screenshots automáticos para debug
4. **Cookies inválidos**: Recria sessão automaticamente

### **Logs e Debug**
- Logs detalhados com emojis para facilitar acompanhamento
- Screenshots automáticos em caso de erro
- Tratamento de exceções em cada etapa

## 🔧 Extensibilidade

### **Adicionar Novas Funcionalidades**
1. Crie uma nova classe para a funcionalidade
2. Implemente a interface necessária
3. Adicione a classe ao RoboTeleton
4. Atualize o fluxo de execução

### **Modificar Comportamento**
- Edite as classes específicas sem afetar outras
- Use herança para estender funcionalidades
- Implemente interfaces para comportamentos padrão

## 📊 Vantagens da Arquitetura

### **✅ Benefícios**
- **Modularidade**: Cada classe tem responsabilidade específica
- **Manutenibilidade**: Fácil de modificar e estender
- **Reutilização**: Classes podem ser reutilizadas em outros projetos
- **Testabilidade**: Cada componente pode ser testado isoladamente
- **Escalabilidade**: Fácil adicionar novas funcionalidades

### **🔄 Padrões Utilizados**
- **Single Responsibility**: Cada classe tem uma responsabilidade
- **Dependency Injection**: Componentes recebem dependências via construtor
- **Template Method**: Fluxo de execução definido na classe principal
- **Strategy**: Diferentes estratégias para resolução de captcha

## 🚀 Como Executar

### **Execução Principal**
```bash
python main.py
```

### **Execução Direta**
```bash
python robo_teleton.py
```

### **Execução Automática (Windows)**
```bash
executar.bat
```

## 🔍 Debug e Desenvolvimento

### **Logs Detalhados**
- Cada etapa é logada com emojis
- Timeouts e erros são claramente identificados
- Screenshots automáticos para análise

### **Modo Desenvolvimento**
- Navegador em modo visível (não headless)
- Timeouts configuráveis
- Tratamento de erros detalhado
