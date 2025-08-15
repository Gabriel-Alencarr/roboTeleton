from playwright.sync_api import Page
import time
import os

class NFEConsulta:
    
    def __init__(self, config, browser_manager):
        self.config = config
        self.browser_manager = browser_manager
        self.url_consulta = "https://www.nfe.fazenda.gov.br/portal/consultaRecaptcha.aspx?tipoConsulta=resumo&tipoConteudo=7PhJ+gAVw2g="
        
    def consultar_nfe(self, chave_acesso: str) -> bool:
        """Realiza a consulta de NF-e"""
        try:
            print("\n🔹 Iniciando consulta de NF-e...")
            page = self.browser_manager.nova_pagina()
            
            # Acessar página de consulta
            print("🔹 Acessando página de consulta...")
            page.goto(self.url_consulta, timeout=self.config.timeout_padrao)
            
            # Preencher chave de acesso
            print(f"🔹 Preenchendo chave de acesso: {chave_acesso[:20]}...")
            page.fill("input[id*='txtChaveAcesso']", chave_acesso)
            
            # Resolver captcha
            if not self._resolver_captcha(page):
                print("⚠ Falha na resolução automática do captcha")
                self._resolver_captcha_manual(page)
            
            # Finalizar consulta
            print("🔹 Finalizando consulta...")
            page.click("input[id*='btnConsultarHCaptcha']")
            
            # Aguardar e salvar resultados
            if self._aguardar_resultados(page):
                self._salvar_resultados(page)
                print("✅ Consulta finalizada com sucesso!")
                return True
            else:
                print("❌ Falha na consulta")
                return False
                
        except Exception as e:
            print(f"❌ Erro durante consulta: {e}")
            page.screenshot(path="erro_consulta.png")
            return False
        finally:
            page.close()
    
    def _resolver_captcha(self, page: Page) -> bool:
        """Tenta resolver o captcha automaticamente"""
        try:
            print("🔹 Tentando resolver captcha automaticamente...")
            
            # Localizar frame do hCaptcha
            frame = page.frame_locator("iframe[src*='hcaptcha']").first
            
            # Aguardar carregamento do captcha
            frame.locator("#checkbox").wait_for(timeout=5000)
            
            # Clicar no checkbox
            frame.locator("#checkbox").click(timeout=5000)
            
            # Aguardar resolução
            time.sleep(3)
            
            # Verificar se foi resolvido
            if frame.locator(".check").count() > 0:
                print("✅ Captcha resolvido automaticamente!")
                return True
            else:
                print("⚠ Captcha não foi resolvido automaticamente")
                return False
                
        except Exception as e:
            print(f"⚠ Erro na resolução automática: {e}")
            return False
    
    def _resolver_captcha_manual(self, page: Page):
        """Permite resolução manual do captcha"""
        print("⚠ Resolva o captcha manualmente")
        page.screenshot(path="captcha_manual.png")
        input("Pressione Enter após resolver o captcha...")
    
    def _aguardar_resultados(self, page: Page) -> bool:
        """Aguarda o carregamento dos resultados"""
        try:
            # Aguardar elemento de resultado
            page.wait_for_selector("#divResultado", timeout=self.config.timeout_captcha)
            return True
        except:
            print("⚠ Timeout aguardando resultados")
            return False
    
    def _salvar_resultados(self, page: Page):
        """Salva os resultados da consulta"""
        try:
            # Salvar página completa
            with open("resultado.html", "w", encoding="utf-8") as f:
                f.write(page.content())
            
            # Tentar extrair informações específicas
            self._extrair_informacoes_nfe(page)
            
            print("✅ Resultados salvos com sucesso!")
            
        except Exception as e:
            print(f"⚠ Erro ao salvar resultados: {e}")
    
    def _extrair_informacoes_nfe(self, page: Page):
        """Extrai informações específicas da NF-e"""
        try:
            # Tentar extrair dados básicos
            dados = {}
            
            # Chave de acesso
            chave_elem = page.locator("text=Chave de Acesso").first
            if chave_elem.count() > 0:
                dados['chave_acesso'] = chave_elem.text_content()
            
            # Data de emissão
            data_elem = page.locator("text=Data de Emissão").first
            if data_elem.count() > 0:
                dados['data_emissao'] = data_elem.text_content()
            
            # Salvar dados extraídos
            if dados:
                with open("dados_nfe.json", "w", encoding="utf-8") as f:
                    import json
                    json.dump(dados, f, indent=2, ensure_ascii=False)
                print("✅ Dados da NF-e extraídos e salvos!")
                
        except Exception as e:
            print(f"⚠ Erro ao extrair dados: {e}")
