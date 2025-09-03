import os
import flet as ft

def main(page: ft.Page):
    page.title = "Interface com OS"
    page.theme_mode = "dark"
    page.bgcolor = "#121212"
    
    # Função para criar pastas
    def criar_pasta(e):
        texto = texto_recebido.value
        try:
            os.mkdir(texto)
            informativo.value = f"Pasta criada seu vagabundo: '{texto}'"
        except FileExistsError:
            informativo.value = f"A pasta '{texto}' foi criada seu vagabundo."
        page.update()
    
    # Função para criar arquivos
    def criar_arquivo(e):
        texto = texto_recebido.value
        try:
            open(texto, "w").close()
            informativo.value = f"Arquivo criado seu pau no cu: '{texto}.txt'"
        except Exception as erro:
            informativo.value = f"seu arquivo foi criado seu pau no cu: {texto}.txt"
        page.update()
        
        #funçâo para remover arquivo
    def remover_arquivo():
        texto = texto_recebido.value
        try:
            open(texto,"w").close()
            informativo.value  = f"seu arquivo foi removido:'{texto}.txt"
        except Exception as erro:
            informativo.value = f"seu arquivo foi removido:'{texto}.txt"

    # Campos e botões
    texto_recebido = ft.TextField(label="Escreva o nome do arquivo/pasta/remover...")
    botao_pasta = ft.ElevatedButton("CRIAR PASTA", bgcolor="WHITE",color="GRAY", width=200, on_click=criar_pasta)
    botao_arquivo = ft.ElevatedButton("CRIAR ARQUIVO", bgcolor="WHITE", color="GRAY", width=200, on_click=criar_arquivo)
    botao_remover_arquivo = ft.ElevatedButton("REMOVER ARQUIVO",bgcolor="WHITE",color="GRAY",width=200,on_click=remover_arquivo)
    informativo = ft.Text("", size=20, color="white")

    # Layout
    page.add(
        ft.Row([texto_recebido], alignment="center"),
        ft.Row([botao_pasta, botao_arquivo,botao_remover_arquivo], alignment="center"),
        ft.Row([informativo], alignment="center")
    )
ft.app(target=main)          





