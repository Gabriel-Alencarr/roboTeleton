from playwright.sync_api import Page
import time

class HCaptchaLogin:
    """Classe para gerenciar login no hCaptcha"""
    
    def __init__(self, config, browser_manager):
        self.config = config
        self.browser_manager = browser_manager
        
    def fazer_login(self, page: Page) -> bool:
        """Realiza o processo de login no hCaptcha"""
        try:
            print("🔹 Acessando página de login do hCaptcha...")
            page.goto("https://dashboard.hcaptcha.com/login", timeout=self.config.timeout_padrao)
            
            # Tentar usar cookies existentes primeiro
            if self.browser_manager.verificar_login(page):
                return True
            
            print("🔹 Iniciando processo de login...")
            
            # PRIMEIRO CLICK: Selecionar login com Google usando XPath
            print("🔹 Selecionando login com Google...")
            page.click('//*[@id="root"]/div/div[1]/div/div[2]/div[3]/div/div[1]/div[1]', timeout=10000)
            
            # Aguardar redirecionamento para Google
            time.sleep(3)
            
            # SEGUNDO CLICK: Preencher e-mail do Google usando XPath
            print("🔹 Inserindo e-mail do Google...")
            page.wait_for_selector('//*[@id="identifierId"]', timeout=15000)
            page.fill('//*[@id="identifierId"]', self.config.email)
            
            # Clicar em avançar
            print("🔹 Clicando em avançar...")
            page.click("#identifierNext", timeout=5000)
            
            # Aguardar e preencher senha
            print("🔹 Inserindo senha do Google...")
            page.wait_for_selector("input[type='password']", timeout=15000)
            page.fill("input[type='password']", self.config.senha)
            page.click("#passwordNext", timeout=5000)
            
            # Aguardar redirecionamento
            print("🔹 Aguardando redirecionamento...")
            time.sleep(5)
            
            # Verificar se o login foi bem-sucedido
            if self._verificar_login_sucesso(page):
                print("✅ Login realizado com sucesso!")
                # Salvar cookies para uso futuro
                self.browser_manager.salvar_cookies()
                return True
            else:
                print("❌ Falha no login")
                return False
                
        except Exception as e:
            print(f"❌ Erro durante o login: {e}")
            page.screenshot(path="erro_login.png")
            print("📸 Screenshot salvo como 'erro_login.png'")
            return False
    
    def _verificar_login_sucesso(self, page: Page) -> bool:
        """Verifica se o login foi bem-sucedido"""
        try:
            # Aguardar redirecionamento para dashboard
            page.wait_for_url("**/dashboard**", timeout=15000)
            
            # Verificar se há elementos do dashboard
            if page.locator("text=Dashboard").count() > 0:
                return True
            elif page.locator("text=Welcome").count() > 0:
                return True
            else:
                return False
        except:
            return False
    
    def resolver_captcha_manual(self, page: Page):
        """Permite resolução manual do captcha se necessário"""
        print("⚠ Resolva o captcha manualmente se necessário")
        page.screenshot(path="captcha_manual.png")
        input("Pressione Enter após resolver o captcha...")
