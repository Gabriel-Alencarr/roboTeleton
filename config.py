import os
from typing import Optional
from dotenv import load_dotenv

class Config:
    """Classe para gerenciar configurações do projeto"""
    
    def __init__(self):
        self.email: Optional[str] = None
        self.senha: Optional[str] = None
        self.chave_acesso: Optional[str] = None
        # Usar Chromium do Playwright em vez do Chrome instalado
        self.chrome_path: str = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        self.timeout_padrao: int = 10000
        self.timeout_captcha: int = 15000
        
        # Carregar variáveis de ambiente
        load_dotenv()
        
    def carregar_credenciais(self):
        """Carrega credenciais do arquivo .env ou solicita ao usuário"""
        # Tentar carregar do arquivo .env
        if os.path.exists('.env'):
            self._carregar_env()
        else:
            self._solicitar_credenciais()
    
    def _carregar_env(self):
        """Carrega credenciais do arquivo .env"""
        try:
            self.email = os.getenv('EMAIL')
            self.senha = os.getenv('SENHA')
            self.chave_acesso = os.getenv('CHAVE_ACESSO')
            
            if all([self.email, self.senha, self.chave_acesso]):
                print("✅ Credenciais carregadas do arquivo .env")
            else:
                print("⚠ Algumas credenciais estão faltando no .env")
                self._solicitar_credenciais()
                
        except Exception as e:
            print(f"⚠ Erro ao carregar .env: {e}")
            self._solicitar_credenciais()
    
    def _solicitar_credenciais(self):
        """Solicita credenciais ao usuário"""
        print("🔐 Configuração de Credenciais")
        print("=" * 40)
        
        self.email = input("📧 Digite seu e-mail do Google: ").strip()
        self.senha = input("🔑 Digite sua senha do Google: ").strip()
        self.chave_acesso = input("🔑 Digite a chave de acesso da NF-e: ").strip()
        
        # Salvar no arquivo .env
        self._salvar_env()
    
    def _salvar_env(self):
        """Salva credenciais no arquivo .env"""
        try:
            with open('.env', 'w', encoding='utf-8') as f:
                f.write(f"EMAIL={self.email}\n")
                f.write(f"SENHA={self.senha}\n")
                f.write(f"CHAVE_ACESSO={self.chave_acesso}\n")
            print("✅ Credenciais salvas no arquivo .env")
        except Exception as e:
            print(f"⚠ Erro ao salvar .env: {e}")
    
    def validar_credenciais(self) -> bool:
        """Valida se todas as credenciais estão preenchidas"""
        if not all([self.email, self.senha, self.chave_acesso]):
            print("❌ Credenciais incompletas!")
            return False
        return True
