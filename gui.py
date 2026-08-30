from tkinter import *
from tkinter import filedialog
import tkinter as tk
import customtkinter as ctk
import yt_dlp
import os

# pasta_videos = "C:/Users/nickolas/Desktop/programação/Yt downloader/Videos"
# pasta_audios = "C:/Users/nickolas/Desktop/programação/Yt downloader/Audios"

pasta_default = os.path.expanduser("~/Downloads")

pasta_escolhida = None

def escolher_pasta():
    global pasta_escolhida
    pasta_escolhida = filedialog.askdirectory()
    

def baixar_video():
    url = url_gui.get()
    status_label.configure(text="Baixando...", font= fonte_titulo)
    root.update()
    if pasta_escolhida:
        yt_dlp.YoutubeDL(
            {"format" : "bestvideo+bestaudio/best",
            'outtmpl': os.path.join(pasta_escolhida, '%(title)s.%(ext)s'),}
        ).download([url])
    else:
        yt_dlp.YoutubeDL(
                    {"format" : "bestvideo+bestaudio/best",
                    'outtmpl': os.path.join(pasta_default, '%(title)s.%(ext)s'),}
                ).download([url])
    status_label.configure(text="Download concluído", font= fonte_titulo)

def baixar_audio():
    url = url_gui.get()
    status_label.configure(text="Baixando...", font=fonte_titulo)
    root.update()
    if pasta_escolhida:
        yt_dlp.YoutubeDL(
            {'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',  # ou '0' para melhor qualidade possível (VBR)
        }],
        'outtmpl': os.path.join(pasta_escolhida, '%(title)s.%(ext)s'),}
        ).download([url])
    else:
        yt_dlp.YoutubeDL(
                    {'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',  # ou '0' para melhor qualidade possível (VBR)
                }],
                'outtmpl': os.path.join(pasta_default, '%(title)s.%(ext)s'),}
                ).download([url])
    status_label.configure(text="Download concluído", font=fonte_titulo)


#-- GUI --
root = ctk.CTk()
root.title("YT Downloader")
root.geometry("400x300")

fonte_texto = ctk.CTkFont(family="Inter", size=14, weight= 'normal')
fonte_titulo = ctk.CTkFont(family="Inter", size=18, weight="bold")

frame = ctk.CTkFrame(root)
frame.pack(padx=50, pady= [30,10])

titulo = ctk.CTkLabel(frame, 
                      text="Video/Audio downloader",
                      font= fonte_titulo)
titulo.pack(pady=(15,5))

ctk.CTkLabel(frame, text="Insira o URL: ", font=fonte_texto ).pack(pady=[0,5])
url_gui = ctk.CTkEntry(frame)
url_gui.pack()

botao_escolher_pasta = ctk.CTkButton(frame, text="Escolher destino do download", command=escolher_pasta, font= fonte_texto)
botao_escolher_pasta.pack(pady=(5, 15), padx=30)

grid = ctk.CTkFrame(root)
grid.pack(pady=[0, 10],)

bv_btn = ctk.CTkButton(grid, text="Baixar Video", command=baixar_video, font= fonte_texto)
bv_btn.grid(row=0, column=0, padx=(15,10), pady=10)

ba_btn = ctk.CTkButton(grid, text="Baixar Audio", command=baixar_audio, font= fonte_texto)
ba_btn.grid(row=0, column=1, padx=(10, 15), pady=10)

status_label = ctk.CTkLabel(root, text="")
status_label.pack(pady=5)

root.mainloop()