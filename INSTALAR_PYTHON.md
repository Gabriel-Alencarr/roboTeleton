# Como Instalar Python no Windows

## Opção 1: Download Direto (Recomendado)

1. **Acesse:** https://www.python.org/downloads/
2. **Clique em:** "Download Python 3.11.x" (ou versão mais recente)
3. **Execute o instalador** baixado
4. **IMPORTANTE:** Marque a caixa "Add Python to PATH"
5. **Clique em:** "Install Now"

## Opção 2: Microsoft Store

1. **Abra a Microsoft Store**
2. **Pesquise por:** "Python"
3. **Instale:** "Python 3.11" ou versão mais recente

## Verificação da Instalação

Após instalar, abra um **novo** PowerShell e digite:
```bash
python --version
```

## Instalação das Dependências

Após instalar o Python, execute:
```bash
python -m pip install -r requirements.txt
python -m playwright install
```

## Execução do Projeto

```bash
python main.py
```

## Problemas Comuns

- **"python não é reconhecido"**: Reinicie o PowerShell após instalar
- **"pip não é reconhecido"**: Use `python -m pip` em vez de `pip`
- **Erro de permissão**: Execute o PowerShell como Administrador
