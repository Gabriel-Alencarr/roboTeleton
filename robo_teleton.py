from config import Config
from browser_manager import BrowserManager
from hcaptcha_login import HCaptchaLogin
from nfe_consulta import NFEConsulta
import time

class RoboTeleton:
    """Classe principal que orquestra todo o processo de automação"""
    
    def __init__(self):
        self.config = Config()
        self.browser_manager = None
        self.hcaptcha_login = None
        self.nfe_consulta = None
        
    def inicializar(self) -> bool:
        """Inicializa todos os componentes necessários"""
        try:
            print("🚀 Inicializando RoboTeleton...")
            print("=" * 50)
            
            # Carregar configurações
            print("🔧 Carregando configurações...")
            self.config.carregar_credenciais()
            
            if not self.config.validar_credenciais():
                return False
            
            # Inicializar gerenciador de navegador
            print("🌐 Inicializando navegador...")
            self.browser_manager = BrowserManager(self.config)
            
            if not self.browser_manager.init_browser():
                return False
            
            # Carregar cookies existentes
            self.browser_manager.carregar_cookies()
            
            # Inicializar componentes
            self.hcaptcha_login = HCaptchaLogin(self.config, self.browser_manager)
            self.nfe_consulta = NFEConsulta(self.config, self.browser_manager)
            
            print("✅ Inicialização concluída com sucesso!")
            return True
            
        except Exception as e:
            print(f"❌ Erro na inicialização: {e}")
            return False
    
    def executar(self) -> bool:
        """Executa o processo completo de automação"""
        try:
            print("\n🎯 Iniciando execução do RoboTeleton...")
            print("=" * 50)
            
            # Fazer login no hCaptcha
            print("\n🔐 Etapa 1: Login no hCaptcha")
            page_login = self.browser_manager.nova_pagina()
            
            if not self.hcaptcha_login.fazer_login(page_login):
                print("❌ Falha no login. Tentando resolução manual...")
                self.hcaptcha_login.resolver_captcha_manual(page_login)
            
            page_login.close()
            
            # Consultar NF-e
            print("\n📋 Etapa 2: Consulta de NF-e")
            if not self.nfe_consulta.consultar_nfe(self.config.chave_acesso):
                print("❌ Falha na consulta de NF-e")
                return False
            
            print("\n🎉 Processo concluído com sucesso!")
            return True
            
        except Exception as e:
            print(f"❌ Erro durante execução: {e}")
            return False
    
    def limpar(self):
        """Limpa recursos e fecha o navegador"""
        try:
            if self.browser_manager:
                self.browser_manager.fechar()
            print("🧹 Limpeza concluída!")
        except Exception as e:
            print(f"⚠ Erro durante limpeza: {e}")
    
    def executar_completo(self) -> bool:
        """Executa o processo completo com tratamento de erros"""
        try:
            if not self.inicializar():
                return False
            
            sucesso = self.executar()
            
            return sucesso
            
        except Exception as e:
            print(f"❌ Erro crítico: {e}")
            return False
        finally:
            self.limpar()

def main():
    """Função principal"""
    print("🤖 RoboTeleton - Bot de Consulta NF-e")
    print("=" * 50)
    
    robo = RoboTeleton()
    
    try:
        sucesso = robo.executar_completo()
        
        if sucesso:
            print("\n✅ Processo finalizado com sucesso!")
            print("📁 Arquivos gerados:")
            print("   - resultado.html (resultado da consulta)")
            print("   - dados_nfe.json (dados extraídos)")
            print("   - cookies.json (cookies da sessão)")
        else:
            print("\n❌ Processo falhou!")
            
    except KeyboardInterrupt:
        print("\n⚠ Processo interrompido pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
    
    input("\nPressione Enter para sair...")

if __name__ == "__main__":
    main()
