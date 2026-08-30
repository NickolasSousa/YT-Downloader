# YT Downloader GUI

Um aplicativo desktop simples para baixar vídeos ou áudio (MP3) do YouTube, com interface gráfica feita em Python.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-informational)

## ✨ Funcionalidades

- Baixar vídeo em melhor qualidade disponível
- Baixar apenas o áudio, convertido em MP3
- Escolher a pasta de destino do download (ou usar a pasta Downloads como padrão)
- Feedback visual de status ("Baixando...", "Concluído!")
- Interface moderna feita com [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)

## 📦 Como usar

### Opção 1 — Baixar o executável pronto (mais fácil)

Não precisa ter Python instalado. Vá até a aba [Releases](../../releases) deste repositório, baixe o `.zip` da versão mais recente, extraia e execute o `.exe`.

> ⚠️ Ao executar, o Windows pode exibir um aviso do SmartScreen dizendo que o app não é reconhecido. Isso é normal para aplicativos independentes sem certificado de assinatura pago — o código-fonte está disponível neste repositório para quem quiser conferir. Para executar, clique em **"Mais informações"** → **"Executar assim mesmo"**.

### Opção 2 — Rodar via código-fonte

Pré-requisitos:

- [Python 3.10+](https://www.python.org/downloads/)
- [FFmpeg](https://ffmpeg.org/download.html) instalado e configurado no PATH (necessário para converter áudio em MP3)

Passos:

```bash
git clone https://github.com/SEU-USUARIO/yt-downloader-gui.git
cd yt-downloader-gui
pip install -r requirements.txt
python gui.py
```

## 🖥️ Como funciona

1. Cole a URL do vídeo do YouTube no campo de texto
2. (Opcional) Clique em "Escolher destino do download" para selecionar a pasta
3. Clique em "Baixar Vídeo" ou "Baixar Áudio"
4. Aguarde a mensagem de "Concluído!"

## 🛠️ Tecnologias usadas

- [Python](https://www.python.org/)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — motor de download
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) — interface gráfica
- [PyInstaller](https://pyinstaller.org/) — empacotamento em executável (.exe)

## ⚠️ Aviso

Este projeto é apenas para fins educacionais. Respeite os termos de serviço do YouTube e os direitos autorais do conteúdo baixado.

## 📄 Licença

Este projeto está sob a licença MIT — sinta-se livre para usar, modificar e distribuir.
