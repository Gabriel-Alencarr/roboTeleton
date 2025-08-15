from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from typing import Dict, List, Optional
import json
import os

class BrowserManager:
    """Classe para gerenciar o navegador e sessões"""
    
    def __init__(self, config):
        self.config = config
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.cookies_file = "cookies.json"
        
    def init_browser(self):
        """Inicializa o navegador"""
        try:
            self.playwright = sync_playwright().start()
            
            # Configurações do navegador
            browser_args = ["--start-maximized", "--disable-blink-features=AutomationControlled"]
            
            # Usar Chromium do Playwright se não houver caminho específico do Chrome
            if self.config.chrome_path and os.path.exists(self.config.chrome_path):
                self.browser = self.playwright.chromium.launch(
                    headless=False,
                    executable_path=self.config.chrome_path,
                    args=browser_args
                )
                print("✅ Navegador Chrome inicializado com sucesso!")
            else:
                # Usar Chromium padrão do Playwright
                self.browser = self.playwright.chromium.launch(
                    headless=False,
                    args=browser_args
                )
                print("✅ Navegador Chromium (Playwright) inicializado com sucesso!")
            
            self.context = self.browser.new_context(
                no_viewport=True,
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
            return True
        except Exception as e:
            print(f"❌ Erro ao inicializar navegador: {e}")
            return False
    
    def carregar_cookies(self) -> bool:
        """Carrega cookies salvos anteriormente"""
        if os.path.exists(self.cookies_file):
            try:
                with open(self.cookies_file, 'r') as f:
                    cookies = json.load(f)
                self.context.add_cookies(cookies)
                print("✅ Cookies carregados com sucesso!")
                return True
            except Exception as e:
                print(f"⚠ Erro ao carregar cookies: {e}")
        return False
    
    def salvar_cookies(self):
        """Salva cookies da sessão atual"""
        try:
            cookies = self.context.cookies()
            with open(self.cookies_file, 'w') as f:
                json.dump(cookies, f, indent=2)
            print("✅ Cookies salvos com sucesso!")
        except Exception as e:
            print(f"⚠ Erro ao salvar cookies: {e}")
    
    def nova_pagina(self) -> Page:
        """Cria uma nova página no contexto atual"""
        return self.context.new_page()
    
    def fechar(self):
        """Fecha o navegador e limpa recursos"""
        try:
            if self.browser:
                self.browser.close()
            if self.playwright:
                self.playwright.stop()
            print("✅ Navegador fechado com sucesso!")
        except Exception as e:
            print(f"⚠ Erro ao fechar navegador: {e}")
    
    def verificar_login(self, page: Page) -> bool:
        """Verifica se o usuário está logado no hCaptcha"""
        try:
            # Tentar acessar uma página que requer login
            page.goto("https://dashboard.hcaptcha.com/overview", timeout=10000)
            
            # Verificar se a URL corresponde à página de overview (usuário logado)
            if page.url.startswith("https://dashboard.hcaptcha.com/overview"):
                print("✅ Usuário já está logado!")
                return True
            else:
                print("ℹ Usuário não está logado")
                return False
        except Exception as e:
            print(f"⚠ Erro ao verificar login: {e}")
            return False
    
    def abrir_nfe_em_nova_guia(self):
        """Abre a página da NF-e em uma nova guia sem sair do hCaptcha"""
        try:
            nfe_url = "https://www.nfe.fazenda.gov.br/portal/consultaCompleta.aspx"
            nova_pagina = self.nova_pagina()
            nova_pagina.goto(nfe_url, timeout=15000)
            print("✅ Página da NF-e aberta em nova guia!")
            return nova_pagina
        except Exception as e:
            print(f"⚠ Erro ao abrir página da NF-e: {e}")
            return None
