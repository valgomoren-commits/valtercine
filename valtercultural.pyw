#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# ============================================================================
# CORREÇÃO DE ENCODING PARA WINDOWS (DEVE SER A PRIMEIRA COISA)
# ============================================================================

import sys
import io
import locale

def corrigir_encoding_windows():
    """
    Corrige problemas de encoding no Windows para exibir emojis corretamente
    """
    if sys.platform == 'win32':
        # Força UTF-8 para stdout/stderr
        if hasattr(sys.stdout, 'buffer'):
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        if hasattr(sys.stderr, 'buffer'):
            sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
        
        # Configura locale para UTF-8
        try:
            locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
        except:
            try:
                locale.setlocale(locale.LC_ALL, 'Portuguese_Brazil.1252')
            except:
                pass

# Aplicar correção IMEDIATAMENTE
corrigir_encoding_windows()

"""
VALTER CULTURAL v6.7 - Seu Curador Automático de Conteúdo
==========================================================
🤖 COLETA AUTOMÁTICA: 60% Filmes | 25% Músicas | 15% Livros
🎯 SOB DEMANDA: 12 categorias

📌 CORREÇÕES APLICADAS:
- Ícone ⏳ agora muda para 📥 ou ❌
- Botão BAIXAR aparece apenas quando disponível
- Verificação de disponibilidade com timeout de 10s
- Atualização automática da interface
- CORREÇÃO DE ENCODING PARA WINDOWS (emoji support)
- VERSÃO UNIVERSAL - Funciona para QUALQUER autor
- JANELA NÃO FECHA MAIS APÓS DOWNLOAD
- FEEDBACK SEM SÍMBOLOS UNICODE (usando [TEXTO])
- FFMPEG CORRIGIDO - Fallback para legenda separada
- JAMENDO CORRIGIDO - Fallback para YouTube
- WHISPER CORRIGIDO - Verificação de áudio vazio
- INTERNET ARCHIVE MELHORADO - Mais termos e timeout
"""

import os
import subprocess
import time
import threading
import json
import re
import logging
import unicodedata
import shutil
import ctypes
import traceback
import requests
import urllib.request
import ssl
from ctypes import wintypes
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Set, Any
import queue
import random
from urllib.parse import quote, urlparse

# ============================================================================
# CONFIGURAÇÃO DE LOGGING COM SUPORTE A EMOJIS
# ============================================================================

class FiltroEmoji(logging.Filter):
    """Remove ou substitui emojis que causam problemas no Windows"""
    def filter(self, record):
        if sys.platform == 'win32':
            # Substitui emojis problemáticos por texto
            msg = record.getMessage()
            msg = msg.replace('🚀', '[FOGUETE]')
            msg = msg.replace('📌', '[ALFINETE]')
            msg = msg.replace('✅', '[OK]')
            msg = msg.replace('❌', '[ERRO]')
            msg = msg.replace('⏳', '[CARREGANDO]')
            msg = msg.replace('📥', '[DOWNLOAD]')
            msg = msg.replace('🎬', '[FILME]')
            msg = msg.replace('🎵', '[MUSICA]')
            msg = msg.replace('📚', '[LIVRO]')
            msg = msg.replace('📋', '[LISTA]')
            msg = msg.replace('🔍', '[BUSCA]')
            msg = msg.replace('📊', '[DADOS]')
            msg = msg.replace('🎤', '[WHISPER]')
            msg = msg.replace('🟢', '[ATIVO]')
            msg = msg.replace('⏸️', '[PAUSADO]')
            msg = msg.replace('🎯', '[ALVO]')
            msg = msg.replace('📖', '[LIVRO]')
            msg = msg.replace('⬇️', '[DOWNLOAD]')
            msg = msg.replace('🔥', '[FOGO]')
            msg = msg.replace('🌍', '[MUNDO]')
            msg = msg.replace('📝', '[TEXTO]')
            msg = msg.replace('🎥', '[DOC]')
            msg = msg.replace('🎙️', '[PODCAST]')
            msg = msg.replace('📰', '[REVISTA]')
            msg = msg.replace('💻', '[SOFTWARE]')
            msg = msg.replace('🎼', '[PARTITURA]')
            msg = msg.replace('🦸', '[HQ]')
            msg = msg.replace('🍳', '[CULINARIA]')
            msg = msg.replace('🧹', '[LIMPAR]')
            msg = msg.replace('✖', '[FECHAR]')
            msg = msg.replace('←', '[VOLTAR]')
            msg = msg.replace('─', '-')
            record.msg = msg
        return True

# Configuração de logging
log_dir = Path.home() / '.valtercultural'
log_dir.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_dir / 'valter.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger('ValterCultural')
logger.addFilter(FiltroEmoji())

# Suprimir console se executado como .pyw
if sys.executable.endswith('pythonw.exe'):
    sys.stdout = open(os.devnull, 'w')
    sys.stderr = open(os.devnull, 'w')

def instalar_bibliotecas():
    """Instala as bibliotecas necessárias automaticamente"""
    bibliotecas = [
        "yt-dlp", 
        "customtkinter", 
        "openai-whisper",
        "requests",
        "pillow",
        "deep-translator",
        "mutagen"
    ]
    
    for lib in bibliotecas:
        try:
            __import__(lib.replace("-", "_").split("[")[0])
        except ImportError:
            print(f"[INSTALANDO] {lib} (isso pode levar alguns minutos)...")
            try:
                subprocess.check_call(
                    [sys.executable, "-m", "pip", "install", lib, "--quiet", "--upgrade"]
                )
                print(f"[OK] {lib} instalado com sucesso!")
            except subprocess.CalledProcessError as e:
                print(f"[ERRO] Erro ao instalar {lib}: {e}")
                input("Pressione Enter para continuar...")

# Instalar bibliotecas necessárias
instalar_bibliotecas()

# Agora importa as bibliotecas
import customtkinter as ctk
from yt_dlp import YoutubeDL
import whisper
from deep_translator import GoogleTranslator
from mutagen.easyid3 import EasyID3
from mutagen.mp3 import MP3

# ============================================================================
# CONSTANTES
# ============================================================================

class Constantes:
    """Constantes do sistema v6.7"""
    
    # Cores
    AZUL_ROYAL = "#4169E1"
    AZUL_ROYAL_CLARO = "#6B8EFF"
    AZUL_ROYAL_ESCURO = "#3151B3"
    VERDE_SUCESSO = "#27AE60"
    VERMELHO_ERRO = "#E74C3C"
    LARANJA_DEMANDA = "#FF8C00"
    CINZA_BOTAO = "#4A4A4A"
    
    # Pastas base
    BASE_DIR = Path(__file__).parent.absolute()
    CONFIG_DIR = Path.home() / '.valtercultural'
    
    # Durações
    DURACAO_MINIMA_FILME = 600      # 10 minutos
    DURACAO_MINIMA_MUSICA = 90       # 1.5 minutos
    DURACAO_MAXIMA_MUSICA = 420      # 7 minutos
    
    # Tamanho máximo
    TAMANHO_MAXIMO_LIVRO = 200 * 1024 * 1024  # 200 MB
    TAMANHO_MAXIMO_REVISTA = 100 * 1024 * 1024  # 100 MB
    
    # Idiomas proibidos para filmes
    IDIOMAS_PROIBIDOS = ['ko', 'ja', 'zh', 'ru', 'ar', 'he', 'hi', 'th', 'vi']
    
    # Códigos de idioma português
    CODIGOS_PORTUGUES = ['por', 'pt', 'port', 'portuguese', 'pt-br', 'pt_br', 'pt-BR', 'pt-PT']
    
    # ========================================================================
    # GÊNEROS DE FILME
    # ========================================================================
    GENEROS_FILME = [
        'Ação', 'Aventura', 'Comédia', 'Drama', 'Terror', 'Ficção Científica',
        'Romance', 'Suspense', 'Documentário', 'Animação', 'Guerra', 'Crime',
        'Mistério', 'Fantasia', 'Faroeste', 'Musical', 'Biografia', 'Histórico',
        'Esporte', 'Família', 'Outros'
    ]
    
    # ========================================================================
    # GÊNEROS DE MÚSICA
    # ========================================================================
    GENEROS_MUSICA = [
        'Rock', 'Pop', 'MPB', 'Samba', 'Pagode', 'Forró', 'Sertanejo',
        'Eletrônica', 'Hip Hop', 'Rap', 'Jazz', 'Blues', 'Clássico',
        'Reggae', 'Funk', 'Disco', 'Country', 'Gospel', 'Infantil',
        'Rock Progressivo', 'Heavy Metal', 'Punk Rock', 'Indie',
        'Alternativo', 'Outros'
    ]
    
    # ========================================================================
    # GÊNEROS DE LIVROS
    # ========================================================================
    GENEROS_LIVRO = [
        'Literatura',
        'Literatura Infantil',
        'Literatura de Cordel',
        'Culinária',
        'História',
        'Geografia',
        'Política',
        'Ciências Sociais',
        'Agricultura',
        'Pecuária',
        'Matemática',
        'Física',
        'Química',
        'Biologia',
        'Filosofia',
        'Religião',
        'Artes',
        'Técnico',
        'Didático',
        'Juvenil',
        'Outros'
    ]
    
    # ========================================================================
    # CATEGORIAS SOB DEMANDA
    # ========================================================================
    CATEGORIAS_DEMANDA = [
        'filme', 'musica', 'livro', 'podcast',
        'documentario', 'curso', 'audiolivro', 'revista',
        'academico', 'software', 'partitura', 'hq', 'culinaria'
    ]
    
    GENEROS_PODCAST = [
        'Ciência', 'Tecnologia', 'História', 'Política',
        'Educação', 'Comédia', 'Entrevistas', 'Ficção',
        'True Crime', 'Esportes', 'Saúde', 'Negócios',
        'Arte', 'Literatura', 'Religião', 'Culinária',
        'Outros'
    ]
    
    GENEROS_DOCUMENTARIO = [
        'História', 'Natureza', 'Ciência', 'Biografia',
        'Tecnologia', 'Arte', 'Política', 'Guerra',
        'Religião', 'Culinária',
        'Outros'
    ]
    
    GENEROS_CURSO = [
        'Programação', 'Matemática', 'Idiomas', 'Física',
        'Química', 'Biologia', 'História', 'Filosofia',
        'Artes', 'Música', 'Negócios', 'Culinária',
        'Outros'
    ]
    
    GENEROS_AUDIOLIVRO = [
        'Romance', 'Ficção Científica', 'Fantasia', 'Terror',
        'Mistério', 'Biografia', 'História', 'Autoajuda',
        'Infantil', 'Culinária',
        'Outros'
    ]
    
    GENEROS_REVISTA = [
        'Ciência', 'Tecnologia', 'Cultura', 'Política',
        'Economia', 'Saúde', 'Variedades', 'Culinária',
        'Decoração', 'Moda', 'Outros'
    ]
    
    GENEROS_ACADEMICO = [
        'Física', 'Matemática', 'Biologia', 'Computação',
        'Química', 'Medicina', 'Engenharia', 'Nutrição',
        'Gastronomia',
        'Outros'
    ]
    
    GENEROS_HQ = [
        'Super-heróis', 'Mangá', 'Tiras', 'Graphic Novel',
        'Infantil', 'Culinária',
        'Adulto', 'Outros'
    ]
    
    # ========================================================================
    # FONTES DE FILME
    # ========================================================================
    FONTES_FILME = {
        'youtube': {
            'peso': 80,
            'max_tentativas': 3,
            'timeout': 30,
            'termos': [
                "full movie english action", "full movie english comedy", 
                "full movie english drama", "full movie english horror",
                "documentary full episode", "cartoon full movie",
                "película completa español", "film complet français",
                "filme completo dublado", "documentário completo",
            ]
        },
        'internet_archive': {
            'peso': 20,
            'max_tentativas': 2,
            'timeout': 60,  # Aumentado para 60 segundos
            'termos': [
                "collection:feature_films AND mediatype:movies",
                "collection:classic_films AND mediatype:movies",
                "collection:prelinger AND mediatype:movies",
                "language:portuguese AND mediatype:movies",
                "feature film",  # Termos adicionais
                "classic movie",
                "public domain movie",
                "full movie"
            ]
        }
    }
    
    # ========================================================================
    # FONTES DE MÚSICA
    # ========================================================================
    FONTES_MUSICA = {
        'youtube_music': {
            'peso': 50,
            'max_tentativas': 2,
            'timeout': 20,
            'termos': [
                "rock music full album", "classic rock playlist", 
                "rock progressivo album", "heavy metal playlist",
                "pop music hits", "mpb music album", "samba music playlist",
                "jazz music", "electronic music mix", "forró",
            ]
        },
        'soundcloud': {
            'peso': 25,
            'max_tentativas': 1,
            'timeout': 30,
            'termos': [
                "rock", "pop", "mpb", "electronic", "hip hop",
                "jazz", "classical", "reggae", "funk", "soul",
                "forró", "samba",
            ]
        },
        'bandcamp': {
            'peso': 15,
            'max_tentativas': 1,
            'timeout': 30,
            'termos': [
                "rock", "jazz", "electronic", "brazilian music",
                "forró", "samba", "mpb",
            ]
        },
        'jamendo': {
            'peso': 10,
            'max_tentativas': 1,
            'timeout': 30,
            'termos': [
                "rock", "pop", "jazz", "classical", "brazilian",
                "latin", "world music"
            ]
        }
    }
    
    # ========================================================================
    # FONTES DE LIVROS
    # ========================================================================
    FONTES_LIVRO = {
        'internet_archive': {
            'peso': 40,
            'max_tentativas': 3,
            'timeout': 60,
            'formatos_preferidos': ['epub', 'pdf', 'txt'],
        },
        'open_library': {
            'peso': 30,
            'max_tentativas': 2,
            'timeout': 30,
            'formatos_preferidos': ['epub', 'pdf'],
        },
        'gutenberg': {
            'peso': 30,
            'max_tentativas': 2,
            'timeout': 30,
            'formatos_preferidos': ['epub', 'txt'],
        }
    }


# ============================================================================
# CONFIGURAÇÃO DO AMBIENTE
# ============================================================================

class Configuracao:
    """Configuração e setup do ambiente"""
    
    @classmethod
    def setup_ambiente(cls):
        """Cria toda a estrutura de pastas necessária"""
        
        # Pastas principais
        downloads_dir = Constantes.BASE_DIR / 'Downloads'
        filmes_dir = downloads_dir / 'Filmes'
        musicas_dir = downloads_dir / 'Musicas'
        livros_dir = downloads_dir / 'Livros'
        
        # Pastas para conteúdo sob demanda
        podcasts_dir = downloads_dir / 'Podcasts'
        docs_dir = downloads_dir / 'Documentarios'
        cursos_dir = downloads_dir / 'Cursos'
        audiolivros_dir = downloads_dir / 'Audiolivros'
        revistas_dir = downloads_dir / 'Revistas'
        academicos_dir = downloads_dir / 'Academicos'
        softwares_dir = downloads_dir / 'Softwares'
        partituras_dir = downloads_dir / 'Partituras'
        hqs_dir = downloads_dir / 'HQs'
        culinaria_dir = downloads_dir / 'Culinaria'
        
        pastas = [
            Constantes.CONFIG_DIR,
            Constantes.BASE_DIR,
            downloads_dir,
            filmes_dir,
            musicas_dir,
            livros_dir,
            podcasts_dir,
            docs_dir,
            cursos_dir,
            audiolivros_dir,
            revistas_dir,
            academicos_dir,
            softwares_dir,
            partituras_dir,
            hqs_dir,
            culinaria_dir,
            Constantes.BASE_DIR / 'Temp',
        ]
        
        # Pastas de gênero para filmes
        for genero in Constantes.GENEROS_FILME:
            pastas.append(filmes_dir / genero)
        
        # Pastas de gênero para músicas
        for genero in Constantes.GENEROS_MUSICA:
            pastas.append(musicas_dir / genero)
        
        # Pastas de tema para livros
        for genero in Constantes.GENEROS_LIVRO:
            pastas.append(livros_dir / genero)
        
        # Pastas para podcasts
        for genero in Constantes.GENEROS_PODCAST:
            pastas.append(podcasts_dir / genero)
        
        # Pastas para documentários
        for genero in Constantes.GENEROS_DOCUMENTARIO:
            pastas.append(docs_dir / genero)
        
        # Pastas para cursos
        for genero in Constantes.GENEROS_CURSO:
            pastas.append(cursos_dir / genero)
        
        # Pastas para audiolivros
        for genero in Constantes.GENEROS_AUDIOLIVRO:
            pastas.append(audiolivros_dir / genero)
        
        # Pastas para revistas
        for genero in Constantes.GENEROS_REVISTA:
            pastas.append(revistas_dir / genero)
        
        # Pastas para acadêmicos
        for genero in Constantes.GENEROS_ACADEMICO:
            pastas.append(academicos_dir / genero)
        
        # Pastas para HQs
        for genero in Constantes.GENEROS_HQ:
            pastas.append(hqs_dir / genero)
        
        # Pastas especiais para culinária
        pastas.append(culinaria_dir / 'Receitas')
        pastas.append(culinaria_dir / 'Videos')
        pastas.append(culinaria_dir / 'Livros')
        
        # Criar todas as pastas
        for pasta in pastas:
            pasta.mkdir(parents=True, exist_ok=True)
        
        # Arquivos de configuração
        arquivos = [
            Constantes.CONFIG_DIR / 'processados.txt',
            Constantes.CONFIG_DIR / 'blacklist.txt',
            Constantes.CONFIG_DIR / 'falhas.txt',
        ]
        
        for arquivo in arquivos:
            if not arquivo.exists():
                arquivo.touch()
        
        logger.info("[OK] Ambiente configurado com sucesso")
        
        return {
            'downloads': downloads_dir,
            'filmes': filmes_dir,
            'musicas': musicas_dir,
            'livros': livros_dir,
            'podcasts': podcasts_dir,
            'documentarios': docs_dir,
            'cursos': cursos_dir,
            'audiolivros': audiolivros_dir,
            'revistas': revistas_dir,
            'academicos': academicos_dir,
            'softwares': softwares_dir,
            'partituras': partituras_dir,
            'hqs': hqs_dir,
            'culinaria': culinaria_dir,
            'temp': Constantes.BASE_DIR / 'Temp',
            'config': Constantes.CONFIG_DIR,
            'ffmpeg': cls._verificar_ffmpeg(),
            'cookies': cls._verificar_cookies(),
        }
    
    @classmethod
    def _verificar_ffmpeg(cls):
        """Verifica se o FFmpeg está disponível"""
        ffmpeg_path = Constantes.BASE_DIR / 'ffmpeg.exe'
        if ffmpeg_path.exists():
            logger.info("[OK] FFmpeg encontrado")
            return ffmpeg_path
        
        try:
            subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
            logger.info("[OK] FFmpeg encontrado no PATH")
            return 'ffmpeg'
        except:
            logger.warning("[AVISO] FFmpeg não encontrado - legendas serão salvas em arquivo separado")
            return None
    
    @classmethod
    def _verificar_cookies(cls):
        """Verifica se o arquivo de cookies existe"""
        cookies_path = Constantes.BASE_DIR / 'cookies.txt'
        if cookies_path.exists():
            logger.info("[OK] Cookies carregados")
            return cookies_path
        logger.warning("[AVISO] Arquivo cookies.txt não encontrado")
        return None


# ============================================================================
# TRADUTOR UNIVERSAL
# ============================================================================

class TradutorUniversal:
    """Tradutor automático usando Google Translate"""
    
    _instancia = None
    
    MAPA_IDIOMAS = {
        'en': 'en', 'es': 'es', 'fr': 'fr', 'de': 'de', 'it': 'it',
        'pt': 'pt', 'ru': 'ru', 'ja': 'ja', 'ko': 'ko', 'zh': 'zh-CN',
        'ar': 'ar', 'hi': 'hi', 'nl': 'nl', 'sv': 'sv', 'no': 'no',
        'da': 'da', 'fi': 'fi', 'pl': 'pl', 'cs': 'cs', 'hu': 'hu',
        'tr': 'tr', 'el': 'el', 'he': 'he', 'th': 'th', 'vi': 'vi',
    }
    
    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia
    
    def traduzir(self, texto: str, idioma_origem: str) -> str:
        """Traduz texto para português"""
        if not texto or idioma_origem == 'pt':
            return texto
        
        try:
            origem = self.MAPA_IDIOMAS.get(idioma_origem, 'auto')
            tradutor = GoogleTranslator(source=origem, target='pt')
            return tradutor.translate(texto)
        except Exception as e:
            logger.error(f"Erro na tradução: {e}")
            return texto


# ============================================================================
# CLASSIFICADOR DE GÊNEROS
# ============================================================================

class ClassificadorGenero:
    """Classificador de gêneros para todos os tipos de conteúdo"""
    
    @classmethod
    def classificar_filme(cls, titulo: str, descricao: str = "") -> str:
        """Classifica um filme por gênero"""
        texto = f"{titulo} {descricao}".lower()
        
        generos = {
            'Ação': ['action', 'mission', 'fight', 'battle', 'war', 'combat'],
            'Aventura': ['adventure', 'quest', 'journey', 'explorer', 'jungle'],
            'Comédia': ['comedy', 'funny', 'humor', 'comédia', 'piada'],
            'Drama': ['drama', 'emotional', 'family', 'life', 'love'],
            'Terror': ['horror', 'scary', 'terror', 'zombie', 'ghost'],
            'Ficção Científica': ['sci fi', 'science fiction', 'future', 'space'],
            'Animação': ['animation', 'animated', 'cartoon', 'desenho'],
            'Documentário': ['documentary', 'documentário', 'real story'],
        }
        
        for genero, palavras in generos.items():
            for palavra in palavras:
                if palavra in texto:
                    return genero
        
        return 'Outros'
    
    @classmethod
    def classificar_musica(cls, titulo: str, artista: str = "") -> str:
        """Classifica uma música por gênero"""
        texto = f"{titulo} {artista}".lower()
        
        generos = {
            'Rock': ['rock', 'rolling stones', 'beatles', 'queen'],
            'MPB': ['mpb', 'caetano', 'gilberto gil', 'chico buarque'],
            'Samba': ['samba', 'carnaval', 'martinho da vila'],
            'Sertanejo': ['sertanejo', 'zezé di camargo', 'marilia mendonça'],
            'Forró': ['forró', 'luiz gonzaga', 'dominguinhos'],
            'Infantil': ['infantil', 'crianças', 'galinha pintadinha'],
        }
        
        for genero, palavras in generos.items():
            for palavra in palavras:
                if palavra in texto:
                    return genero
        
        return 'Outros'
    
    @classmethod
    def classificar_livro(cls, titulo: str, autor: str = "", assunto: str = "") -> str:
        """Classifica um livro por tema"""
        texto = f"{titulo} {autor} {assunto}".lower()
        
        # Palavras-chave para literatura de cordel
        if any(p in texto for p in [
            'cordel', 'folheto', 'xilogravura', 'cantador', 'repentista',
            'leandro gomes de barros', 'patativa do assaré',
            'poesia popular', 'literatura de cordel'
        ]):
            return 'Literatura de Cordel'
        
        # Palavras-chave para literatura infantil
        if any(p in texto for p in ['infantil', 'crianças', 'criança', 'child', 'children', 'história infantil']):
            return 'Literatura Infantil'
        
        # Palavras-chave para culinária
        if any(p in texto for p in ['receita', 'culinária', 'culinaria', 'cooking', 'recipe', 'gastronomia', 'cozinha', 'comida']):
            return 'Culinária'
        
        # Outros gêneros
        generos = {
            'Literatura': ['romance', 'conto', 'poesia', 'literatura', 'fiction'],
            'História': ['história', 'history', 'guerra'],
            'Matemática': ['matemática', 'mathematics', 'álgebra'],
        }
        
        for genero, palavras in generos.items():
            for palavra in palavras:
                if palavra in texto:
                    return genero
        
        return 'Outros'


# ============================================================================
# GERENCIADOR DE LEGENDAS - VERSÃO CORRIGIDA (COM VERIFICAÇÃO DE ÁUDIO)
# ============================================================================

class GerenciadorLegendas:
    """Gerencia a criação e incorporação de legendas - VERSÃO CORRIGIDA"""
    
    def __init__(self, caminhos: Dict):
        self.caminhos = caminhos
        self.model = None
        self.tradutor = TradutorUniversal()
        self._verificar_requisitos()
    
    def _verificar_requisitos(self):
        """Verifica se os requisitos para legendas estão disponíveis"""
        if not self.caminhos['ffmpeg']:
            logger.warning("[AVISO] FFmpeg não disponível - legendas serão salvas em arquivo separado")
            return
        
        try:
            logger.info("[WHISPER] Carregando modelo Whisper (tiny)...")
            self.model = whisper.load_model("tiny")
            logger.info("[OK] Whisper carregado com sucesso")
        except Exception as e:
            logger.error(f"[ERRO] Erro ao carregar Whisper: {e}")
            self.model = None
    
    def _limpar_nome_arquivo(self, nome: str) -> str:
        """Limpa o nome do arquivo removendo caracteres problemáticos"""
        if not nome:
            return "sem_titulo"
        
        nome = unicodedata.normalize('NFKD', str(nome)).encode('ASCII', 'ignore').decode('ASCII')
        
        substituicoes = {
            '｜': '-', '|': '-', '•': '-', '·': '-',
            '…': '...', '—': '-', '–': '-', '―': '-',
            '‘': "'", '’': "'", '“': '"', '”': '"',
            '´': "'", '`': "'", '¨': '', '^': '',
            '\\': '-', '/': '-', ':': '-', '*': '', '?': '',
            '<': '', '>': '', '"': '', '|': '-', 
        }
        
        for antigo, novo in substituicoes.items():
            nome = nome.replace(antigo, novo)
        
        nome = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', nome)
        nome = ' '.join(nome.split())
        
        if len(nome) > 180:
            nome = nome[:180]
        
        return nome.strip() or "sem_titulo"
    
    def _obter_caminho_curto_windows(self, caminho: Path) -> str:
        """Obtém o caminho curto (8.3) do Windows"""
        try:
            GetShortPathNameW = ctypes.windll.kernel32.GetShortPathNameW
            GetShortPathNameW.argtypes = [wintypes.LPCWSTR, wintypes.LPWSTR, wintypes.DWORD]
            GetShortPathNameW.restype = wintypes.DWORD
            
            buffer = ctypes.create_unicode_buffer(260)
            resultado = GetShortPathNameW(str(caminho), buffer, 260)
            
            if resultado and resultado <= 260:
                return buffer.value.replace('\\', '/')
        except Exception:
            pass
        
        return str(caminho).replace('\\', '\\\\').replace(':', '\\:')
    
    def _formatar_tempo(self, segundos: float) -> str:
        """Formata tempo no formato SRT"""
        h = int(segundos // 3600)
        m = int((segundos % 3600) // 60)
        s = int(segundos % 60)
        ms = int((segundos - int(segundos)) * 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    
    def _verificar_duracao_audio(self, video_path: Path) -> float:
        """Verifica a duração do áudio usando ffprobe"""
        try:
            # Determina comando ffprobe
            if self.caminhos['ffmpeg'] == 'ffmpeg':
                ffprobe_cmd = 'ffprobe'
            else:
                ffprobe_cmd = str(Path(str(self.caminhos['ffmpeg']).replace('ffmpeg', 'ffprobe')))
            
            # Se não encontrar ffprobe, retorna duração padrão
            if not ffprobe_cmd:
                return 3600  # Assume 1 hora
            
            cmd = [
                ffprobe_cmd,
                "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(video_path)
            ]
            
            resultado = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            if resultado.returncode == 0 and resultado.stdout.strip():
                duracao = float(resultado.stdout.strip())
                logger.info(f"[INFO] Duração do áudio: {duracao:.1f} segundos")
                return duracao
        except Exception as e:
            logger.warning(f"[AVISO] Não foi possível verificar duração: {e}")
        
        return 3600  # Valor padrão (1 hora) se não conseguir verificar
    
    def processar_video(self, video_path: Path, video_info: Dict) -> Optional[Path]:
        """
        Processa vídeo: transcreve, traduz e tenta incorporar legenda
        VERSÃO CORRIGIDA - Verifica áudio antes de transcrever
        """
        if not self.model:
            logger.info("[INFO] Whisper não disponível - vídeo mantido sem legenda")
            return video_path
        
        try:
            # Configura PATH se necessário
            if self.caminhos['ffmpeg'] and self.caminhos['ffmpeg'] != 'ffmpeg':
                os.environ["PATH"] = str(Constantes.BASE_DIR) + os.pathsep + os.environ["PATH"]
            
            logger.info("[FILME] Analisando áudio do vídeo...")
            
            # ===== VERIFICAÇÃO DE DURAÇÃO DO ÁUDIO =====
            duracao_audio = self._verificar_duracao_audio(video_path)
            if duracao_audio < 1.0:  # Menos de 1 segundo
                logger.warning("[AVISO] Áudio muito curto - pulando transcrição")
                return video_path
            
            # Transcrição com Whisper
            resultado = self.model.transcribe(
                str(video_path), 
                task="transcribe", 
                fp16=False,
                verbose=False
            )
            
            # Verifica se a transcrição retornou resultados válidos
            if not resultado or not resultado.get("segments"):
                logger.warning("[AVISO] Transcrição não retornou segmentos - pulando legenda")
                return video_path
            
            idioma_original = resultado.get("language", "pt")
            logger.info(f"[MUNDO] Idioma original: {idioma_original.upper()}")
            
            # Se já está em português, não precisa de legenda
            if idioma_original == 'pt':
                logger.info("[OK] Filme em português")
                return video_path
            
            logger.info("[TEXTO] Traduzindo e gerando legenda...")
            
            # Gera arquivo de legenda
            nome_base = video_path.stem
            nome_base_limpo = self._limpar_nome_arquivo(nome_base)
            legenda_path = video_path.parent / f"{nome_base_limpo}.srt"
            
            with open(legenda_path, 'w', encoding='utf-8') as f:
                for i, segment in enumerate(resultado["segments"], 1):
                    texto = segment["text"].strip()
                    texto_traduzido = self.tradutor.traduzir(texto, idioma_original)
                    inicio = self._formatar_tempo(segment["start"])
                    fim = self._formatar_tempo(segment["end"])
                    f.write(f"{i}\n{inicio} --> {fim}\n{texto_traduzido}\n\n")
                    
                    if i % 50 == 0:
                        logger.info(f"   → {i} segmentos...")
            
            logger.info(f"[OK] Legenda gerada com {len(resultado['segments'])} linhas")
            
            # Se não tem FFmpeg, mantém legenda separada
            if not self.caminhos['ffmpeg']:
                logger.info("[INFO] FFmpeg não disponível - legenda salva em arquivo separado")
                return video_path
            
            # ===== TENTATIVA DE INCORPORAR LEGENDA COM FFMPEG =====
            logger.info("[FOGO] Tentando incorporar legenda com FFmpeg...")
            
            video_temp = self.caminhos['temp'] / f"{nome_base_limpo}_temp.mp4"
            
            # Prepara caminhos para FFmpeg
            legenda_escapada = self._obter_caminho_curto_windows(legenda_path)
            video_escapado = self._obter_caminho_curto_windows(video_path)
            video_temp_escapado = self._obter_caminho_curto_windows(video_temp)
            
            # Determina comando FFmpeg
            if self.caminhos['ffmpeg'] == 'ffmpeg':
                ffmpeg_cmd = 'ffmpeg'
            else:
                ffmpeg_cmd = str(self.caminhos['ffmpeg'])
            
            # Tenta diferentes abordagens para incorporar legenda
            sucesso_ffmpeg = False
            erros_ffmpeg = []
            
            # Abordagem 1: Usando filtro subtitles (mais comum)
            cmd1 = [
                ffmpeg_cmd,
                "-i", video_escapado,
                "-vf", f"subtitles={legenda_escapada}",
                "-c:a", "copy",
                "-y",
                video_temp_escapado
            ]
            
            # Abordagem 2: Usando filter_complex (alternativa)
            cmd2 = [
                ffmpeg_cmd,
                "-i", video_escapado,
                "-i", legenda_escapada,
                "-c:v", "libx264",
                "-c:a", "aac",
                "-vf", f"subtitles={legenda_escapada}",
                "-y",
                video_temp_escapado
            ]
            
            # Abordagem 3: Versão simplificada
            cmd3 = [
                ffmpeg_cmd,
                "-i", video_escapado,
                "-vf", f"subtitles={legenda_escapada}",
                "-c", "copy",
                "-y",
                video_temp_escapado
            ]
            
            timeout = max(600, video_info.get('duracao', 3600))
            
            # Tenta cada comando em ordem
            for i, cmd in enumerate([cmd1, cmd2, cmd3], 1):
                try:
                    logger.info(f"[FFMPEG] Tentativa {i}/3...")
                    
                    processo = subprocess.run(
                        cmd, 
                        check=True, 
                        timeout=timeout, 
                        capture_output=True,
                        text=True
                    )
                    
                    # Verifica se o arquivo foi criado
                    if video_temp.exists() and video_temp.stat().st_size > 0:
                        sucesso_ffmpeg = True
                        logger.info(f"[OK] FFmpeg tentativa {i} bem-sucedida!")
                        break
                    
                except subprocess.TimeoutExpired:
                    erros_ffmpeg.append(f"Tentativa {i}: Timeout")
                    continue
                    
                except subprocess.CalledProcessError as e:
                    erro_msg = e.stderr[:100] if e.stderr else "Erro desconhecido"
                    erros_ffmpeg.append(f"Tentativa {i}: {erro_msg}")
                    continue
                    
                except Exception as e:
                    erros_ffmpeg.append(f"Tentativa {i}: {str(e)[:50]}")
                    continue
            
            if sucesso_ffmpeg and video_temp.exists():
                # Substitui o vídeo original pelo com legenda
                try:
                    video_path.unlink()  # Remove original
                    video_temp.rename(video_path)  # Renomeia o novo
                    
                    # Remove legenda temporária
                    if legenda_path.exists():
                        legenda_path.unlink()
                    
                    logger.info("[OK] Legenda incorporada com sucesso!")
                    return video_path
                    
                except Exception as e:
                    logger.error(f"[ERRO] Falha ao substituir vídeo: {e}")
                    # Limpa arquivo temporário
                    if video_temp.exists():
                        video_temp.unlink()
            
            # Se chegou aqui, todas as tentativas falharam
            if erros_ffmpeg:
                logger.warning("[AVISO] Não foi possível incorporar a legenda ao vídeo")
                for erro in erros_ffmpeg[:3]:  # Mostra apenas os primeiros erros
                    logger.warning(f"  → {erro}")
            
            # Mantém a legenda em arquivo separado
            logger.info("[INFO] Legenda salva em arquivo separado")
            
            # Move a legenda para a pasta final (se não estiver no lugar certo)
            legenda_final = video_path.parent / f"{nome_base_limpo}.srt"
            if legenda_path != legenda_final:
                shutil.move(str(legenda_path), str(legenda_final))
            
            return video_path
            
        except Exception as e:
            logger.error(f"[ERRO] Processamento de vídeo falhou: {e}")
            
            # Em caso de erro, tenta pelo menos salvar a legenda
            if 'legenda_path' in locals() and legenda_path and legenda_path.exists():
                legenda_final = video_path.parent / f"{video_path.stem}.srt"
                try:
                    if legenda_path != legenda_final:
                        shutil.move(str(legenda_path), str(legenda_final))
                    logger.info("[INFO] Legenda salva em arquivo separado (após erro)")
                except:
                    pass
            
            return video_path  # Retorna o vídeo original


# ============================================================================
# DOWNLOADER PRINCIPAL
# ============================================================================

class Downloader:
    """Gerencia downloads de todos os tipos de conteúdo"""
    
    def __init__(self, caminhos: Dict):
        self.caminhos = caminhos
        self.legendas = GerenciadorLegendas(caminhos)
        self.classificador = ClassificadorGenero()
        self.tradutor = TradutorUniversal()
        
        self.processados = self._carregar_arquivo(caminhos['config'] / 'processados.txt')
        self.blacklist = self._carregar_arquivo(caminhos['config'] / 'blacklist.txt')
        self.falhas = self._carregar_arquivo(caminhos['config'] / 'falhas.txt')
        
        self.download_em_andamento = False
        self.log_callback = None
        self.total_baixados = len(self.processados)
        self.ultimo_progresso = 0
        self.modo_atual = 'filme'
        
        self.falhas_fonte = {
            **{f: 0 for f in Constantes.FONTES_FILME.keys()},
            **{f: 0 for f in Constantes.FONTES_MUSICA.keys()},
            **{f: 0 for f in Constantes.FONTES_LIVRO.keys()}
        }
        
        logger.info(f"[DADOS] Total de itens baixados: {self.total_baixados}")
    
    def _carregar_arquivo(self, arquivo: Path) -> Set[str]:
        if arquivo.exists():
            with open(arquivo, 'r', encoding='utf-8') as f:
                return set(f.read().splitlines())
        return set()
    
    def _salvar_arquivo(self, arquivo: Path, dados: Set[str]):
        with open(arquivo, 'w', encoding='utf-8') as f:
            f.write('\n'.join(sorted(dados)))
    
    def log(self, mensagem: str):
        logger.info(mensagem)
        if self.log_callback:
            self.log_callback(mensagem)
    
    def _escolher_qualidade_video(self, duracao: int) -> str:
        if duracao >= 5400:
            return 'best[height<=480]'
        elif duracao >= 1800:
            return 'best[height<=720]'
        else:
            return 'best[height<=1080]'
    
    def _limpar_nome_arquivo(self, nome: str) -> str:
        return self.legendas._limpar_nome_arquivo(nome)
    
    def _get_yl_opts_base(self, fonte: str, modo: str) -> Dict:
        timeout = 30
        
        if modo == 'filme' and fonte in Constantes.FONTES_FILME:
            timeout = Constantes.FONTES_FILME[fonte]['timeout']
        elif modo == 'musica' and fonte in Constantes.FONTES_MUSICA:
            timeout = Constantes.FONTES_MUSICA[fonte]['timeout']
        elif modo == 'livro' and fonte in Constantes.FONTES_LIVRO:
            timeout = Constantes.FONTES_LIVRO[fonte]['timeout']
        else:
            timeout = 60
        
        opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,
            'sleep_interval': 5,
            'max_sleep_interval': 10,
            'timeout': timeout,
        }
        
        if 'youtube' in fonte and self.caminhos['cookies']:
            opts['cookiefile'] = str(self.caminhos['cookies'])
        
        return opts
    
    def _normalizar_nome(self, nome: str) -> str:
        """Remove pontuação e espaços extras para comparação"""
        if not nome:
            return ""
        nome = re.sub(r'[^\w\s]', '', nome)
        nome = ' '.join(nome.split())
        return nome.lower()
    
    def _autor_corresponde(self, autor_buscado: str, autores_encontrados: List[str]) -> bool:
        """
        Verifica se o autor buscado corresponde aos autores encontrados
        FUNCIONA PARA QUALQUER AUTOR DO MUNDO
        """
        if not autor_buscado or not autor_buscado.strip():
            return True
        
        if not autores_encontrados:
            return False
        
        autor_buscado_original = autor_buscado.strip()
        autor_buscado_lower = autor_buscado_original.lower()
        autor_buscado_limpo = re.sub(r'[^\w\s]', '', autor_buscado_lower)
        palavras_buscadas = [p for p in autor_buscado_limpo.split() if len(p) > 2]
        
        for autor in autores_encontrados:
            if not autor:
                continue
            
            autor_lower = autor.lower().strip()
            autor_limpo = re.sub(r'[^\w\s]', '', autor_lower)
            
            # Correspondência exata
            if autor_limpo == autor_buscado_limpo:
                return True
            
            # Autor buscado contido no encontrado
            if autor_buscado_original in autor:
                return True
            
            # Autor encontrado contido no buscado
            if autor in autor_buscado_original:
                return True
            
            # Comparação por palavras
            palavras_encontradas = [p for p in autor_limpo.split() if len(p) > 2]
            
            if palavras_buscadas and palavras_encontradas:
                matches = sum(1 for p in palavras_buscadas if p in palavras_encontradas)
                if matches >= min(len(palavras_buscadas), len(palavras_encontradas)) / 2:
                    return True
        
        return False
    
    def _idioma_eh_portugues(self, idiomas: List[str]) -> bool:
        """
        Verifica se o livro está em português
        FUNCIONA PARA QUALQUER LIVRO, independente do autor
        """
        if not idiomas:
            return False
        
        for idioma in idiomas:
            idioma_lower = idioma.lower().strip()
            if any(codigo in idioma_lower for codigo in Constantes.CODIGOS_PORTUGUES):
                return True
        
        return False
    
    def _detectar_se_eh_autor(self, texto: str) -> bool:
        """
        Detecta se um texto parece ser nome de autor
        FUNCIONA PARA QUALQUER AUTOR DO MUNDO
        """
        if not texto or len(texto) < 5:
            return False
        
        texto_lower = texto.lower()
        
        # Palavras que indicam que NÃO é autor
        palavras_nao_autor = [
            'filme', 'música', 'livro', 'documentário', 'curso',
            'receita', 'culinária', 'história', 'matemática',
            'física', 'química', 'biologia', 'programação',
            'receitas', 'culinaria', 'historia', 'matematica'
        ]
        
        if any(p in texto_lower for p in palavras_nao_autor):
            return False
        
        # Características universais de nomes de autores
        partes = texto.split()
        if len(partes) < 2:
            return False
        
        if not texto[0].isupper():
            return False
        
        if any(c.isdigit() for c in texto):
            return False
        
        if all(p[0].isupper() if p and p[0].isalpha() else True for p in partes):
            return True
        
        if len(partes) >= 3:
            return True
        
        if len(partes) >= 2 and len(texto) > 8:
            return True
        
        particles = ['de', 'da', 'do', 'dos', 'das', 'van', 'von', 'del', 'della', 'di']
        if any(p in texto_lower.split() for p in particles):
            return True
        
        return False
    
    # ============================================================================
    # MÉTODO DE BUSCA CORRIGIDO - COM SUPORTE A JAMENDO VIA YOUTUBE
    # ============================================================================
    
    def buscar_videos(self, termo: str, fonte: str, modo: str, max_resultados: int = 20, 
                      termo_titulo: str = "", termo_autor: str = "") -> List[Dict]:
        """
        Busca conteúdo em uma fonte específica
        VERSÃO CORRIGIDA - Jamendo com fallback para YouTube
        """
        opts = self._get_yl_opts_base(fonte, modo)
        opts['extract_flat'] = True
        
        try:
            time.sleep(random.uniform(2, 5))
            
            videos = []
            
            # ===== YOUTUBE =====
            if 'youtube' in fonte:
                with YoutubeDL(opts) as ydl:
                    prefixo = 'ytsearch'
                    if modo == 'musica' and fonte == 'youtube_music':
                        prefixo = 'ytmsearch'
                    resultado = ydl.extract_info(f"{prefixo}{max_resultados}:{termo}", download=False)
                    
                    if resultado and 'entries' in resultado:
                        for entry in resultado['entries']:
                            if entry and 'id' in entry:
                                video = {
                                    'id': entry['id'],
                                    'url': f"https://youtube.com/watch?v={entry['id']}",
                                    'titulo': entry.get('title', 'Sem título'),
                                    'duracao': entry.get('duration', 0),
                                    'fonte': fonte,
                                    'modo': modo,
                                    'entry': entry
                                }
                                videos.append(video)
            
            # ===== SOUNDCLOUD =====
            elif fonte == 'soundcloud':
                with YoutubeDL(opts) as ydl:
                    resultado = ydl.extract_info(f"scsearch{max_resultados}:{termo}", download=False)
                    if resultado and 'entries' in resultado:
                        for entry in resultado['entries']:
                            if entry and 'id' in entry:
                                video = {
                                    'id': entry['id'],
                                    'url': entry.get('webpage_url', ''),
                                    'titulo': entry.get('title', 'Sem título'),
                                    'duracao': entry.get('duration', 0),
                                    'fonte': fonte,
                                    'modo': modo,
                                    'entry': entry
                                }
                                videos.append(video)
            
            # ===== BANDCAMP =====
            elif fonte == 'bandcamp':
                with YoutubeDL(opts) as ydl:
                    resultado = ydl.extract_info(f"bandcampsearch:{termo}", download=False)
                    if resultado and 'entries' in resultado:
                        for entry in resultado['entries']:
                            if entry and 'id' in entry:
                                video = {
                                    'id': entry['id'],
                                    'url': entry.get('webpage_url', ''),
                                    'titulo': entry.get('title', 'Sem título'),
                                    'duracao': entry.get('duration', 0),
                                    'fonte': fonte,
                                    'modo': modo,
                                    'entry': entry
                                }
                                videos.append(video)
            
            # ===== JAMENDO (CORRIGIDO) =====
            elif fonte == 'jamendo':
                try:
                    self.log("[INFO] Jamendo: usando fallback para YouTube")
                    # Fallback para YouTube Music com termo específico
                    with YoutubeDL(opts) as ydl:
                        termo_yt = f"{termo} jamendo music"
                        resultado = ydl.extract_info(f"ytsearch{max_resultados}:{termo_yt}", download=False)
                        if resultado and 'entries' in resultado:
                            for entry in resultado['entries']:
                                if entry and 'id' in entry:
                                    video = {
                                        'id': entry['id'],
                                        'url': f"https://youtube.com/watch?v={entry['id']}",
                                        'titulo': entry.get('title', 'Sem título'),
                                        'duracao': entry.get('duration', 0),
                                        'fonte': 'youtube (jamendo fallback)',
                                        'modo': modo,
                                        'entry': entry
                                    }
                                    videos.append(video)
                except Exception as e:
                    self.log(f"[AVISO] Erro no Jamendo fallback: {str(e)[:50]}")
            
            # ===== INTERNET ARCHIVE (MELHORADO) =====
            elif 'internet_archive' in fonte:
                # Tenta múltiplas estratégias de busca
                estrategias = []
                
                if termo_autor and termo_autor.strip():
                    estrategias.append(f'creator:"{termo_autor}"')
                    if termo_titulo:
                        palavras = termo_titulo.split()[:3]
                        for palavra in palavras:
                            if len(palavra) > 3:
                                estrategias.append(f'title:"{palavra}"')
                
                if not estrategias:
                    # Estratégias padrão para filmes
                    if modo == 'filme':
                        estrategias = [
                            "feature film",
                            "classic movie",
                            "public domain movie",
                            "full movie"
                        ]
                    else:
                        estrategias = [termo.replace(' ', '+')]
                
                                # Tenta cada estratégia
                for est in estrategias:
                    try:
                        termo_ia = est
                        if termo_autor:
                            termo_ia += ' AND language:portuguese'
                        
                        url = f"https://archive.org/advancedsearch.php?q={quote(termo_ia)}&fl[]=identifier,title,creator,description,subject,language&rows={max_resultados}&output=json"
                        
                        with YoutubeDL(opts) as ydl:
                            resultado = ydl.extract_info(url, download=False)
                            if resultado and 'entries' in resultado:
                                for entry in resultado['entries']:
                                    if entry and 'identifier' in entry:
                                        creator = entry.get('creator', '')
                                        idiomas = [entry.get('language', '')] if entry.get('language') else []
                                        
                                        autores_encontrados = [creator] if creator else []
                                        autor_valido = self._autor_corresponde(termo_autor, autores_encontrados)
                                        idioma_ok = self._idioma_eh_portugues(idiomas)
                                        
                                        if not termo_autor:
                                            autor_valido = True
                                        
                                        if autor_valido and (idioma_ok or not termo_autor):
                                            video = {
                                                'id': f"ia_{entry['identifier']}",
                                                'url': f"https://archive.org/details/{entry['identifier']}",
                                                'titulo': entry.get('title', 'Sem título'),
                                                'duracao': 0,
                                                'fonte': fonte,
                                                'modo': modo,
                                                'entry': entry
                                            }
                                            if video not in videos:
                                                videos.append(video)
                    except Exception as e:
                        self.log(f"[AVISO] Erro na estratégia '{est}': {str(e)[:30]}")
                        continue
                    
                    if len(videos) >= max_resultados:
                        break
            
            # ===== OPEN LIBRARY =====
            elif fonte == 'open_library':
                try:
                    if termo_autor and termo_autor.strip():
                        query = f'author:"{termo_autor}"'
                        self.log(f"[ALFINETE] Open Library: buscando autor: {termo_autor}")
                    else:
                        query = termo
                    
                    url = f"https://openlibrary.org/search.json?q={quote(query)}&limit={max_resultados * 3}&fields=key,title,author_name,language,first_publish_year"
                    
                    response = requests.get(url, timeout=30)
                    
                    if response.status_code == 200:
                        data = response.json()
                        resultados_filtrados = 0
                        
                        for i, doc in enumerate(data.get('docs', [])):
                            if resultados_filtrados >= max_resultados:
                                break
                            
                            autores = doc.get('author_name', [])
                            idiomas = doc.get('language', [])
                            
                            autor_valido = self._autor_corresponde(termo_autor, autores)
                            idioma_ok = self._idioma_eh_portugues(idiomas)
                            
                            if not termo_autor:
                                autor_valido = True
                            
                            if autor_valido and idioma_ok:
                                entry_id = doc.get('key', '').replace('/works/', 'ol_') or f"ol_{i}"
                                titulo = doc.get('title', 'Sem título')
                                autor = autores[0] if autores else 'Desconhecido'
                                
                                video = {
                                    'id': entry_id,
                                    'url': f"https://openlibrary.org{doc.get('key', '')}",
                                    'titulo': titulo,
                                    'duracao': 0,
                                    'fonte': fonte,
                                    'modo': modo,
                                    'entry': {
                                        'identifier': entry_id,
                                        'title': titulo,
                                        'creator': autor,
                                        'language': 'pt'
                                    }
                                }
                                videos.append(video)
                                resultados_filtrados += 1
                except Exception as e:
                    self.log(f"[AVISO] Erro no Open Library: {str(e)[:50]}")
            
            # ===== GUTENBERG =====
            elif fonte == 'gutenberg':
                try:
                    if termo_autor and termo_autor.strip():
                        nome_partes = termo_autor.split()
                        if len(nome_partes) >= 2:
                            nome_formatado = f"{nome_partes[-1]}, {' '.join(nome_partes[:-1])}"
                            query = f"author={quote(nome_formatado)}"
                        else:
                            query = f"author={quote(termo_autor)}"
                        
                        self.log(f"[ALFINETE] Gutenberg: buscando autor: {termo_autor}")
                    else:
                        query = f"search={quote(termo)}"
                    
                    url = f"https://gutendex.com/books?{query}&languages=pt"
                    response = requests.get(url, timeout=30)
                    
                    if response.status_code == 200:
                        data = response.json()
                        resultados_filtrados = 0
                        
                        for book in data.get('results', []):
                            if resultados_filtrados >= max_resultados:
                                break
                            
                            book_id = book.get('id')
                            titulo = book.get('title', 'Sem título')
                            autores = [a.get('name', '') for a in book.get('authors', [])]
                            
                            autor_valido = self._autor_corresponde(termo_autor, autores)
                            
                            if not termo_autor:
                                autor_valido = True
                            
                            if autor_valido:
                                video = {
                                    'id': f"gut_{book_id}",
                                    'url': f"https://www.gutenberg.org/ebooks/{book_id}",
                                    'titulo': titulo,
                                    'duracao': 0,
                                    'fonte': fonte,
                                    'modo': modo,
                                    'entry': {
                                        'identifier': f"gut_{book_id}",
                                        'title': titulo,
                                        'creator': autores[0] if autores else 'Desconhecido',
                                        'language': 'pt'
                                    }
                                }
                                videos.append(video)
                                resultados_filtrados += 1
                except Exception as e:
                    self.log(f"[AVISO] Erro no Gutenberg: {str(e)[:50]}")
            
            self.log(f"[LISTA] {fonte}: {len(videos)} itens")
            return videos
            
        except Exception as e:
            self.log(f"[ERRO] Erro na busca {fonte}: {str(e)[:100]}")
            return []
    
    def baixar_filme(self, video_info: Dict) -> bool:
        """Baixa filme com legenda obrigatória"""
        try:
            self.download_em_andamento = True
            titulo_limpo = self._limpar_nome_arquivo(video_info['titulo'])
            
            self.log(f"[FILME] Baixando: {titulo_limpo[:50]}...")
            
            opts = self._get_yl_opts_base(video_info['fonte'], 'filme')
            opts['extract_flat'] = False
            opts.update({
                'format': self._escolher_qualidade_video(video_info['duracao']),
                'outtmpl': str(self.caminhos['temp'] / f'%(title)s.%(ext)s'),
                'progress_hooks': [self._hook_progresso],
            })
            
            if self.caminhos['ffmpeg']:
                opts['ffmpeg_location'] = str(self.caminhos['ffmpeg'])
            
            with YoutubeDL(opts) as ydl:
                ydl.download([video_info['url']])
            
            arquivos = list(self.caminhos['temp'].glob("*.mp4"))
            if not arquivos:
                self.log("[ERRO] Nenhum arquivo")
                return False
            
            video_path = arquivos[0]
            genero = self.classificador.classificar_filme(video_info['titulo'])
            pasta_destino = self.caminhos['filmes'] / genero
            
            # Processa o vídeo (transcrição + legenda)
            video_processado = self.legendas.processar_video(video_path, video_info)
            
            # Determina nome final
            nome_final = pasta_destino / f"{titulo_limpo}.mp4"
            
            # Move o vídeo para a pasta de destino
            if video_processado and video_processado.exists():
                shutil.move(str(video_processado), str(nome_final))
            else:
                shutil.move(str(video_path), str(nome_final))
            
            # Verifica se há legenda separada e move também
            legenda_path = video_path.parent / f"{video_path.stem}.srt"
            if legenda_path.exists():
                legenda_destino = pasta_destino / f"{titulo_limpo}.srt"
                shutil.move(str(legenda_path), str(legenda_destino))
                self.log(f"[INFO] Legenda salva em: {genero}/{titulo_limpo}.srt")
            
            self.processados.add(video_info['id'])
            self.total_baixados = len(self.processados)
            self._salvar_arquivo(self.caminhos['config'] / 'processados.txt', self.processados)
            
            tamanho_mb = nome_final.stat().st_size / (1024 * 1024)
            self.log(f"[OK] Filme salvo em: {genero}/{nome_final.name} ({tamanho_mb:.1f} MB)")
            return True
            
        except Exception as e:
            self.log(f"[ERRO] {str(e)[:100]}")
            return False
        finally:
            self.download_em_andamento = False
    
    def baixar_musica(self, music_info: Dict) -> bool:
        """Baixa música de qualquer fonte"""
        try:
            self.download_em_andamento = True
            titulo_limpo = self._limpar_nome_arquivo(music_info['titulo'])
            
            opts = self._get_yl_opts_base(music_info['fonte'], 'musica')
            opts['extract_flat'] = False
            opts.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'outtmpl': str(self.caminhos['temp'] / f'%(title)s.%(ext)s'),
                'progress_hooks': [self._hook_progresso],
            })
            
            if self.caminhos['ffmpeg']:
                opts['ffmpeg_location'] = str(self.caminhos['ffmpeg'])
            
            with YoutubeDL(opts) as ydl:
                info = ydl.extract_info(music_info['url'], download=True)
            
            music_path = None
            if info and 'requested_downloads' in info:
                downloads = info['requested_downloads']
                if downloads and 'filepath' in downloads[0]:
                    music_path = Path(downloads[0]['filepath'])
            
            if not music_path:
                arquivos = list(self.caminhos['temp'].glob("*.mp3"))
                if arquivos:
                    music_path = arquivos[0]
            
            if music_path and music_path.exists():
                artista = info.get('artist') or info.get('uploader', 'Desconhecido')
                titulo = info.get('track') or music_info['titulo']
                genero = self.classificador.classificar_musica(titulo, artista)
                pasta_destino = self.caminhos['musicas'] / genero
                
                try:
                    audio = EasyID3(str(music_path))
                    audio['title'] = titulo
                    audio['artist'] = artista
                    audio['genre'] = genero
                    audio.save()
                except:
                    pass
                
                nome_final = pasta_destino / f"{artista} - {titulo_limpo}.mp3"
                music_path.rename(nome_final)
                
                self.processados.add(music_info['id'])
                self.total_baixados = len(self.processados)
                self._salvar_arquivo(self.caminhos['config'] / 'processados.txt', self.processados)
                
                self.log(f"[OK] Música salva em: {genero}")
                return True
            
            return False
            
        except Exception as e:
            self.log(f"[ERRO] {str(e)[:100]}")
            return False
        finally:
            self.download_em_andamento = False
    
    def _progresso_download(self, count, block, total):
        """Callback de progresso para downloads diretos"""
        if total > 0:
            percent = min(100, count * block * 100 / total)
            if int(percent) % 10 == 0 and int(percent) != self.ultimo_progresso:
                self.ultimo_progresso = int(percent)
                self.log(f"[CARREGANDO] {percent:.0f}%")
    
    # ============================================================================
    # MÉTODO UNIVERSAL PARA DOWNLOAD DO OPEN LIBRARY - FUNCIONA PARA QUALQUER AUTOR
    # ============================================================================
    
    def _baixar_livro_openlibrary(self, livro_info: Dict) -> bool:
        """
        Baixa livro do Open Library - VERSÃO UNIVERSAL
        Funciona para QUALQUER autor (Machado, Clarice, José de Alencar, Shakespeare, etc.)
        SEM hard-coded, SEM exceções específicas
        """
        try:
            url = livro_info['url']
            work_id = url.split('/')[-1]
            if work_id.startswith('ol_'):
                work_id = work_id.replace('ol_', '')
            
            titulo = livro_info['titulo']
            autor = livro_info['entry'].get('creator', '').strip()
            
            self.log(f"[LIVRO] Buscando: {autor or 'Autor desconhecido'} - {titulo[:30]}...")
            
            # ===== ESTRATÉGIA 1: Buscar edições no Open Library =====
            download_url = None
            formato = None
            
            editions_url = f"https://openlibrary.org/works/{work_id}/editions.json?limit=30"
            try:
                response = requests.get(editions_url, timeout=30)
                if response.status_code == 200:
                    data = response.json()
                    editions = data.get('entries', [])
                    
                    self.log(f"[LIVRO] {len(editions)} edições encontradas")
                    
                    for edition in editions:
                        # Prioridade 1: Internet Archive (OCAID)
                        if 'ocaid' in edition:
                            ocaid = edition['ocaid']
                            for ext in ['epub', 'pdf']:
                                test_url = f"https://archive.org/download/{ocaid}/{ocaid}.{ext}"
                                try:
                                    if requests.head(test_url, timeout=5).status_code == 200:
                                        download_url = test_url
                                        formato = ext
                                        self.log(f"[OK] IA: {ocaid}.{ext}")
                                        break
                                except:
                                    pass
                            if download_url:
                                break
                        
                        # Prioridade 2: Links diretos IA
                        if 'ia' in edition:
                            for item in edition.get('ia', []):
                                if item.endswith('.epub') or item.endswith('.pdf'):
                                    ext = item.split('.')[-1]
                                    test_url = f"https://archive.org/download/{item}"
                                    try:
                                        if requests.head(test_url, timeout=5).status_code == 200:
                                            download_url = test_url
                                            formato = ext
                                            self.log(f"[OK] IA direct: {item}")
                                            break
                                    except:
                                        pass
                            if download_url:
                                break
            except Exception as e:
                self.log(f"[AVISO] Erro edições: {str(e)[:30]}")
            
            # ===== ESTRATÉGIA 2: Busca genérica no Internet Archive =====
            if not download_url and autor:
                self.log("[BUSCA] Busca genérica no Internet Archive...")
                
                # Monta query genérica baseada no autor e título
                termos_busca = []
                
                # Adiciona autor se disponível
                if autor:
                    # Remove pontuação e normaliza
                    autor_clean = re.sub(r'[^\w\s]', '', autor)
                    termos_busca.append(f'creator:"{autor_clean}"')
                
                # Adiciona palavras-chave do título
                if titulo:
                    # Pega primeiras palavras significativas do título
                    palavras_titulo = re.sub(r'[^\w\s]', '', titulo).split()
                    for palavra in palavras_titulo[:3]:  # Primeiras 3 palavras
                        if len(palavra) > 3:  # Ignora palavras muito curtas
                            termos_busca.append(f'title:"{palavra}"')
                
                # Se não temos termos, usa o título completo
                query = ' AND '.join(termos_busca) if termos_busca else autor.replace(' ', '+')
                
                search_url = f"https://archive.org/advancedsearch.php?q={quote(query)}&fl[]=identifier&rows=20&output=json"
                
                try:
                    response = requests.get(search_url, timeout=20)
                    if response.status_code == 200:
                        data = response.json()
                        docs = data.get('response', {}).get('docs', [])
                        
                        self.log(f"[BUSCA] {len(docs)} resultados no IA")
                        
                        for doc in docs:
                            identifier = doc.get('identifier')
                            if identifier:
                                for ext in ['epub', 'pdf']:
                                    test_url = f"https://archive.org/download/{identifier}/{identifier}.{ext}"
                                    try:
                                        if requests.head(test_url, timeout=5).status_code == 200:
                                            download_url = test_url
                                            formato = ext
                                            self.log(f"[OK] IA: {identifier}.{ext}")
                                            break
                                    except:
                                        pass
                            if download_url:
                                break
                except Exception as e:
                    self.log(f"[AVISO] Erro busca IA: {str(e)[:30]}")
            
            # ===== ESTRATÉGIA 3: Gutenberg (fallback universal) =====
            if not download_url:
                self.log("[BUSCA] Tentando Gutenberg...")
                
                # Constrói query para Gutenberg
                query_parts = []
                if autor:
                    # Formata nome para busca no Gutenberg (sobrenome, nome)
                    nome_partes = autor.split()
                    if len(nome_partes) >= 2:
                        nome_formatado = f"{nome_partes[-1]}, {' '.join(nome_partes[:-1])}"
                        query_parts.append(f"author={quote(nome_formatado)}")
                    else:
                        query_parts.append(f"author={quote(autor)}")
                
                if titulo:
                    # Pega primeiras palavras do título
                    primeiras_palavras = ' '.join(titulo.split()[:3])
                    query_parts.append(f"search={quote(primeiras_palavras)}")
                
                query_string = '&'.join(query_parts) if query_parts else f"search={quote(titulo)}"
                gutenberg_url = f"https://gutendex.com/books?{query_string}"
                
                try:
                    response = requests.get(gutenberg_url, timeout=15)
                    if response.status_code == 200:
                        data = response.json()
                        books = data.get('results', [])
                        
                        self.log(f"[BUSCA] {len(books)} resultados no Gutenberg")
                        
                        for book in books:
                            # Verifica se o autor corresponde (se informado)
                            autor_match = True
                            if autor:
                                autores_livro = [a.get('name', '').lower() for a in book.get('authors', [])]
                                autor_lower = autor.lower()
                                autor_match = any(autor_lower in a or a in autor_lower for a in autores_livro)
                            
                            if autor_match:
                                book_id = book.get('id')
                                for ext, url_pattern in [
                                    ('epub', f"https://www.gutenberg.org/ebooks/{book_id}.epub.images"),
                                    ('epub', f"https://www.gutenberg.org/ebooks/{book_id}.epub.noimages"),
                                    ('txt', f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt"),
                                    ('epub', f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.epub"),
                                ]:
                                    try:
                                        if requests.head(url_pattern, timeout=5).status_code == 200:
                                            download_url = url_pattern
                                            formato = ext
                                            self.log(f"[OK] Gutenberg: {book_id}.{ext}")
                                            break
                                    except:
                                        pass
                            if download_url:
                                break
                except Exception as e:
                    self.log(f"[AVISO] Erro Gutenberg: {str(e)[:30]}")
            
            if not download_url:
                self.log("[ERRO] Nenhum formato disponível para download")
                return False
            
            # Download do arquivo
            self.log(f"[DOWNLOAD] Baixando {formato.upper()}...")
            
            # Cria nome do arquivo
            if autor:
                nome_arquivo = self._limpar_nome_arquivo(f"{autor} - {titulo}")
            else:
                nome_arquivo = self._limpar_nome_arquivo(titulo)
            
            caminho_temp = self.caminhos['temp'] / f"{nome_arquivo}.{formato}"
            
            try:
                urllib.request.urlretrieve(
                    download_url, 
                    caminho_temp,
                    reporthook=self._progresso_download
                )
            except Exception as e:
                self.log(f"[ERRO] Download falhou: {str(e)[:30]}")
                return False
            
            # Verifica se o download foi bem-sucedido
            if not caminho_temp.exists() or caminho_temp.stat().st_size < 10240:  # Mínimo 10KB
                self.log("[ERRO] Arquivo muito pequeno ou vazio")
                return False
            
            # Classifica o gênero do livro
            genero = self.classificador.classificar_livro(titulo, autor, '')
            pasta_destino = self.caminhos['livros'] / genero
            
            # Move para a pasta definitiva
            nome_final = pasta_destino / f"{nome_arquivo}.{formato}"
            
            # Garante que o nome não é muito longo
            if len(str(nome_final)) > 250:
                nome_final = pasta_destino / f"{autor[:30]} - {titulo[:30]}.{formato}"
            
            caminho_temp.rename(nome_final)
            
            # Atualiza lista de processados
            self.processados.add(livro_info['id'])
            self.total_baixados = len(self.processados)
            self._salvar_arquivo(self.caminhos['config'] / 'processados.txt', self.processados)
            
            tamanho_mb = nome_final.stat().st_size / (1024 * 1024)
            self.log(f"[OK] Livro salvo: {nome_final.name} ({tamanho_mb:.1f} MB)")
            return True
            
        except Exception as e:
            self.log(f"[ERRO] {str(e)[:100]}")
            return False

    def _baixar_livro_gutenberg(self, livro_info: Dict) -> bool:
        """Baixa livro diretamente do Project Gutenberg"""
        try:
            url = livro_info['url']
            book_id = url.split('/')[-1]
            
            self.log(f"[LIVRO] Gutenberg ID: {book_id}")
            
            formatos = [
                (f"https://www.gutenberg.org/ebooks/{book_id}.epub.images", "epub"),
                (f"https://www.gutenberg.org/ebooks/{book_id}.epub.noimages", "epub"),
                (f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt", "txt"),
                (f"https://www.gutenberg.org/files/{book_id}/{book_id}-h/{book_id}-h.htm", "html"),
                (f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.epub", "epub"),
                (f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt", "txt"),
            ]
            
            download_url = None
            formato = None
            
            for url_teste, fmt in formatos:
                try:
                    response = requests.head(url_teste, timeout=8)
                    if response.status_code == 200:
                        download_url = url_teste
                        formato = fmt
                        break
                except:
                    continue
            
            if not download_url:
                self.log("[ERRO] Nenhum formato disponível para download")
                return False
            
            self.log(f"[OK] Formato encontrado: {formato.upper()}")
            
            nome_arquivo = self._limpar_nome_arquivo(f"{livro_info['entry'].get('creator', 'Desconhecido')} - {livro_info['titulo']}")
            
            if formato in ['html', 'txt']:
                extensao = '.txt'
            else:
                extensao = '.epub'
            
            caminho_temp = self.caminhos['temp'] / f"{nome_arquivo}{extensao}"
            
            self.log(f"[DOWNLOAD] Baixando {formato.upper()}...")
            
            urllib.request.urlretrieve(
                download_url, 
                caminho_temp,
                reporthook=self._progresso_download
            )
            
            if not caminho_temp.exists() or caminho_temp.stat().st_size < 1024:
                self.log("[ERRO] Download falhou - arquivo muito pequeno")
                return False
            
            titulo = livro_info['titulo']
            autor = livro_info['entry'].get('creator', 'Desconhecido')
            assunto = ''
            genero = self.classificador.classificar_livro(titulo, autor, assunto)
            pasta_destino = self.caminhos['livros'] / genero
            
            nome_final = pasta_destino / f"{nome_arquivo}{extensao}"
            
            # Garante que o nome não é muito longo
            if len(str(nome_final)) > 250:
                nome_final = pasta_destino / f"{autor[:30]} - {titulo[:30]}{extensao}"
            
            caminho_temp.rename(nome_final)
            
            self.processados.add(livro_info['id'])
            self.total_baixados = len(self.processados)
            self._salvar_arquivo(self.caminhos['config'] / 'processados.txt', self.processados)
            
            tamanho_mb = nome_final.stat().st_size / (1024 * 1024)
            self.log(f"[OK] Livro salvo em: {genero}/{nome_final.name} ({tamanho_mb:.1f} MB)")
            
            return True
            
        except Exception as e:
            self.log(f"[ERRO] Erro no download do Gutenberg: {str(e)[:100]}")
            return False

    def _baixar_livro_internet_archive(self, livro_info: Dict) -> bool:
        """Baixa livro do Internet Archive via yt-dlp"""
        try:
            opts = self._get_yl_opts_base(livro_info['fonte'], 'livro')
            opts['extract_flat'] = False
            opts.update({
                'format': 'pdf/epub/txt',
                'outtmpl': str(self.caminhos['temp'] / f'%(title)s.%(ext)s'),
                'progress_hooks': [self._hook_progresso],
            })
            
            with YoutubeDL(opts) as ydl:
                info = ydl.extract_info(livro_info['url'], download=True)
            
            arquivos = list(self.caminhos['temp'].glob("*"))
            if not arquivos:
                return False
            
            livro_path = arquivos[0]
            
            if livro_path.stat().st_size < 1024:
                livro_path.unlink()
                return False
            
            titulo = info.get('title', livro_info['titulo'])
            autor = info.get('creator') or info.get('uploader', 'Desconhecido')
            assunto = info.get('subject', '')
            idioma = info.get('language', 'por')
            
            if not self._idioma_eh_portugues([idioma]) and idioma != 'unknown':
                self.log(f"[AVISO] Idioma {idioma} - pulando")
                livro_path.unlink()
                return False
            
            genero = self.classificador.classificar_livro(titulo, autor, assunto)
            pasta_destino = self.caminhos['livros'] / genero
            
            nome_limpo = self._limpar_nome_arquivo(f"{autor} - {titulo}")
            extensao = livro_path.suffix.lower()
            
            if extensao not in ['.pdf', '.epub', '.txt', '.djvu']:
                extensao = '.pdf'
            
            nome_final = pasta_destino / f"{nome_limpo}{extensao}"
            
            if len(str(nome_final)) > 250:
                nome_final = pasta_destino / f"{autor[:30]} - {titulo[:30]}{extensao}"
            
            livro_path.rename(nome_final)
            
            self.processados.add(livro_info['id'])
            self.total_baixados = len(self.processados)
            self._salvar_arquivo(self.caminhos['config'] / 'processados.txt', self.processados)
            
            tamanho_mb = nome_final.stat().st_size / (1024 * 1024)
            self.log(f"[OK] Livro salvo em: {genero}/{nome_final.name} ({tamanho_mb:.1f} MB)")
            return True
            
        except Exception as e:
            self.log(f"[ERRO] Erro no Internet Archive: {str(e)[:100]}")
            return False

    def baixar_livro(self, livro_info: Dict) -> bool:
        """Baixa livro de qualquer fonte"""
        try:
            self.download_em_andamento = True
            self.log(f"[LIVRO] Baixando livro: {livro_info['titulo'][:60]}...")
            
            if 'openlibrary.org' in livro_info['url']:
                return self._baixar_livro_openlibrary(livro_info)
            elif 'gutenberg.org' in livro_info['url']:
                return self._baixar_livro_gutenberg(livro_info)
            else:
                return self._baixar_livro_internet_archive(livro_info)
            
        except Exception as e:
            self.log(f"[ERRO] {str(e)[:100]}")
            return False
        finally:
            self.download_em_andamento = False
    
    def _hook_progresso(self, d):
        if d['status'] == 'downloading':
            try:
                percent_str = d.get('_percent_str', '0%').strip()
                percent = float(percent_str.replace('%', ''))
                if percent - self.ultimo_progresso >= 10:
                    self.ultimo_progresso = percent
                    self.log(f"[CARREGANDO] {percent:.0f}%")
            except:
                pass


# ============================================================================
# COLETOR AUTOMÁTICO
# ============================================================================

class ColetorAutomatico:
    """Coletor automático (filmes, músicas, livros)"""
    
    def __init__(self, downloader: Downloader):
        self.downloader = downloader
        self.ativo = False
        self.thread = None
        self.stop_event = threading.Event()
        
        self.modos = ['filme', 'musica', 'livro']
        self.pesos_modos = [60, 25, 15]
        
        self.fontes_filme = list(Constantes.FONTES_FILME.keys())
        self.pesos_filme = [Constantes.FONTES_FILME[f]['peso'] for f in self.fontes_filme]
        
        self.fontes_musica = list(Constantes.FONTES_MUSICA.keys())
        self.pesos_musica = [Constantes.FONTES_MUSICA[f]['peso'] for f in self.fontes_musica]
        
        self.fontes_livro = list(Constantes.FONTES_LIVRO.keys())
        self.pesos_livro = [Constantes.FONTES_LIVRO[f]['peso'] for f in self.fontes_livro]
    
    def log(self, msg: str):
        if self.downloader.log_callback:
            self.downloader.log_callback(msg)
    
    def _escolher_modo(self) -> str:
        return random.choices(self.modos, weights=self.pesos_modos, k=1)[0]
    
    def _escolher_fonte(self, modo: str) -> str:
        if modo == 'filme':
            return random.choices(self.fontes_filme, weights=self.pesos_filme, k=1)[0]
        elif modo == 'musica':
            return random.choices(self.fontes_musica, weights=self.pesos_musica, k=1)[0]
        else:
            return random.choices(self.fontes_livro, weights=self.pesos_livro, k=1)[0]
    
    def _escolher_termo_livro(self, fonte: str) -> str:
        if fonte == 'internet_archive':
            opcoes = [
                'subject:fiction AND language:portuguese',
                'subject:"children literature" AND language:portuguese',
                'subject:cooking AND language:portuguese',
                'subject:"brazilian poetry" AND language:portuguese',
                'creator:"Machado de Assis"',
                'creator:"José de Alencar"',
                'creator:"Clarice Lispector"',
                'creator:"Euclides da Cunha"',
            ]
        elif fonte == 'open_library':
            opcoes = [
                'Machado de Assis',
                'José de Alencar',
                'Clarice Lispector',
                'Euclides da Cunha',
                'Cooking',
                'Brazilian literature',
            ]
        else:  # gutenberg
            opcoes = [
                'Machado de Assis',
                'Jose de Alencar',
                'Euclides da Cunha',
                'Portuguese literature',
                'Brazil',
            ]
        
        return random.choice(opcoes)
    
    def iniciar(self):
        self.ativo = True
        self.stop_event.clear()
        self.log("[FOGUETE] COLETA AUTOMÁTICA INICIADA")
        self.log("[DADOS] 60% Filmes | 25% Músicas | 15% Livros")
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()
    
    def parar(self):
        self.ativo = False
        self.stop_event.set()
        self.log("[PAUSADO] COLETA AUTOMÁTICA PARADA")
    
    def _loop(self):
        while self.ativo and not self.stop_event.is_set():
            try:
                modo = self._escolher_modo()
                self.downloader.modo_atual = modo
                fonte = self._escolher_fonte(modo)
                
                if modo == 'filme':
                    termo = random.choice(Constantes.FONTES_FILME[fonte]['termos'])
                elif modo == 'musica':
                    termo = random.choice(Constantes.FONTES_MUSICA[fonte]['termos'])
                else:
                    termo = self._escolher_termo_livro(fonte)
                
                self.log(f"[BUSCA] [{modo.upper()}] Buscando em {fonte}...")
                itens = self.downloader.buscar_videos(termo, fonte, modo)
                
                if itens:
                    max_itens = 2 if modo == 'filme' else 1
                    for item in itens[:max_itens]:
                        if not self.ativo:
                            break
                        
                        if modo == 'filme':
                            sucesso = self.downloader.baixar_filme(item)
                        elif modo == 'musica':
                            sucesso = self.downloader.baixar_musica(item)
                        else:
                            sucesso = self.downloader.baixar_livro(item)
                        
                        if sucesso:
                            intervalo = random.randint(30, 60) * 60
                            self.log(f"[CARREGANDO] Aguardando {intervalo//60} min...")
                            for _ in range(intervalo // 5):
                                if not self.ativo:
                                    break
                                time.sleep(5)
                else:
                    time.sleep(300)
                    
            except Exception as e:
                self.log(f"[ERRO] {str(e)[:50]}")
                time.sleep(60)


# ============================================================================
# JANELA DE BUSCA ESPECÍFICA - VERSÃO CORRIGIDA (MULTI-DOWNLOAD, SEM SÍMBOLOS)
# ============================================================================

class JanelaBuscaEspecifica:
    """Janela para busca específica - VERSÃO MULTI-DOWNLOAD (sem símbolos Unicode)"""
    
    def __init__(self, parent, downloader, tipo_padrao="filme", titulo_personalizado=None):
        self.parent = parent
        self.downloader = downloader
        
        self.janela = ctk.CTkToplevel()
        self.janela.title(titulo_personalizado or f"[BUSCA] Busca {tipo_padrao.upper()}")
        
        # Tamanho reduzido em 20%
        largura = 600
        altura = 500
        
        # Centralizar
        largura_tela = self.janela.winfo_screenwidth()
        altura_tela = self.janela.winfo_screenheight()
        pos_x = int((largura_tela - largura) // 2)
        pos_y = int((altura_tela - altura) // 2 - 20)
        
        self.janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")
        self.janela.transient()
        self.janela.grab_set()
        
        self.cor_azul = Constantes.AZUL_ROYAL
        self.cor_azul_claro = Constantes.AZUL_ROYAL_CLARO
        
        self.tipo_padrao = tipo_padrao
        self.resultados = []
        self.cache_disponibilidade = {}
        
        # Controles de download
        self.downloads_em_andamento = 0
        self.downloads_concluidos = []
        self.botoes_download = {}  # Mapeia ID do item para o botão
        
        self._criar_interface()
        self.entry_titulo.focus()
    
    def _criar_interface(self):
        # ===== BOTÃO VOLTAR =====
        frame_topo = ctk.CTkFrame(self.janela, fg_color="transparent")
        frame_topo.pack(fill="x", padx=6, pady=2)
        
        self.btn_voltar = ctk.CTkButton(
            frame_topo,
            text="[VOLTAR] VOLTAR",
            command=self.janela.destroy,
            fg_color=Constantes.CINZA_BOTAO,
            hover_color="#6A6A6A",
            width=70,
            height=24,
            font=("Roboto", 10, "bold")
        )
        self.btn_voltar.pack(side="left")
        
        ctk.CTkLabel(
            frame_topo,
            text=self.janela.title(),
            font=("Roboto", 14, "bold"),
            text_color=self.cor_azul
        ).pack(side="left", expand=True)
        
        # ===== CAMPOS DE BUSCA =====
        frame_campos = ctk.CTkFrame(self.janela, fg_color="transparent")
        frame_campos.pack(pady=6, padx=12, fill="x")
        frame_campos.grid_columnconfigure(0, weight=1)
        frame_campos.grid_columnconfigure(1, weight=1)
        
        # TÍTULO
        frame_titulo = ctk.CTkFrame(frame_campos, fg_color="#2b2b2b", corner_radius=6)
        frame_titulo.grid(row=0, column=0, padx=6, pady=2, sticky="nsew")
        
        ctk.CTkLabel(
            frame_titulo,
            text="[ALFINETE] TÍTULO",
            font=("Roboto", 10, "bold"),
            text_color=self.cor_azul
        ).pack(pady=2)
        
        self.entry_titulo = ctk.CTkEntry(
            frame_titulo,
            width=200,
            height=26,
            font=("Roboto", 10),
            placeholder_text="Digite o título...",
            border_color=self.cor_azul
        )
        self.entry_titulo.pack(pady=2, padx=6, fill="x")
        
        # AUTOR/ARTISTA
        frame_autor = ctk.CTkFrame(frame_campos, fg_color="#2b2b2b", corner_radius=6)
        frame_autor.grid(row=0, column=1, padx=6, pady=2, sticky="nsew")
        
        label_autor = "[USUARIO] AUTOR"
        if self.tipo_padrao == 'musica':
            label_autor = "[USUARIO] ARTISTA"
        elif self.tipo_padrao == 'filme':
            label_autor = "[USUARIO] DIRETOR"
        
        ctk.CTkLabel(
            frame_autor,
            text=label_autor,
            font=("Roboto", 10, "bold"),
            text_color=self.cor_azul_claro
        ).pack(pady=2)
        
        self.entry_autor = ctk.CTkEntry(
            frame_autor,
            width=200,
            height=26,
            font=("Roboto", 10),
            placeholder_text="Digite o nome...",
            border_color=self.cor_azul_claro
        )
        self.entry_autor.pack(pady=2, padx=6, fill="x")
        
        # Checkbox combinar
        self.combinar_var = ctk.BooleanVar(value=True)
        self.chk_combinar = ctk.CTkCheckBox(
            self.janela,
            text="Combinar título + autor/artista",
            variable=self.combinar_var,
            font=("Roboto", 9),
            text_color=self.cor_azul
        )
        self.chk_combinar.pack(pady=4)
        
        # Botão buscar
        self.btn_buscar = ctk.CTkButton(
            self.janela,
            text="[BUSCA] BUSCAR",
            command=self.buscar,
            fg_color=self.cor_azul,
            hover_color=self.cor_azul_claro,
            height=30,
            width=120,
            font=("Roboto", 11, "bold")
        )
        self.btn_buscar.pack(pady=6)
        
        # Separador
        ctk.CTkLabel(
            self.janela,
            text="-" * 45,
            text_color=self.cor_azul
        ).pack(pady=2)
        
        # ===== LEGENDA DE DISPONIBILIDADE =====
        frame_legenda = ctk.CTkFrame(self.janela, fg_color="transparent")
        frame_legenda.pack(pady=1)
        
        texto_legenda = "[DOWNLOAD] Disponível  |  [CARREGANDO] Verificando  |  [ERRO] Indisponível"
        if self.tipo_padrao != 'livro':
            texto_legenda = "[DOWNLOAD] Disponível  |  [ERRO] Indisponível"
        
        ctk.CTkLabel(
            frame_legenda,
            text=texto_legenda,
            font=("Roboto", 8),
            text_color="#AAAAAA"
        ).pack()
        
        # Resultados (scrollable)
        self.frame_resultados = ctk.CTkScrollableFrame(self.janela, height=150)
        self.frame_resultados.pack(pady=4, padx=12, fill="both", expand=True)
        
        # ===== ÁREA DE STATUS DE DOWNLOADS =====
        self.frame_status = ctk.CTkFrame(self.janela, fg_color="#2d2d2d", corner_radius=6, height=30)
        self.frame_status.pack(fill="x", padx=12, pady=4)
        self.frame_status.pack_propagate(False)
        
        self.lbl_status_texto = ctk.CTkLabel(
            self.frame_status,
            text="[INFO] Pronto para downloads",
            font=("Roboto", 10),
            text_color="#AAAAAA"
        )
        self.lbl_status_texto.pack(side="left", padx=10)
        
        self.lbl_status_contador = ctk.CTkLabel(
            self.frame_status,
            text="",
            font=("Roboto", 10, "bold"),
            text_color=self.cor_azul_claro
        )
        self.lbl_status_contador.pack(side="right", padx=10)
        
        # Botões inferiores
        frame_botoes = ctk.CTkFrame(self.janela, fg_color="transparent")
        frame_botoes.pack(pady=4)
        
        self.btn_limpar = ctk.CTkButton(
            frame_botoes,
            text="[LIMPAR] LIMPAR",
            command=self._limpar,
            fg_color=Constantes.CINZA_BOTAO,
            width=80,
            height=26,
            font=("Roboto", 9)
        )
        self.btn_limpar.pack(side="left", padx=4)
        
        self.btn_fechar = ctk.CTkButton(
            frame_botoes,
            text="[FECHAR] FECHAR",
            command=self.janela.destroy,
            fg_color=Constantes.VERMELHO_ERRO,
            width=80,
            height=26,
            font=("Roboto", 9)
        )
        self.btn_fechar.pack(side="left", padx=4)
    
    def _limpar(self):
        """Limpa todos os campos e resultados"""
        self.entry_titulo.delete(0, 'end')
        self.entry_autor.delete(0, 'end')
        for widget in self.frame_resultados.winfo_children():
            widget.destroy()
        self.cache_disponibilidade.clear()
        self.botoes_download.clear()
        self.downloads_em_andamento = 0
        self.downloads_concluidos.clear()
        self._atualizar_status_downloads()
        self.lbl_status_texto.configure(text="[INFO] Pronto para downloads", text_color="#AAAAAA")
    
    def _determinar_fontes(self, tipo: str) -> List[str]:
        """Determina quais fontes buscar baseado no tipo de conteúdo"""
        fontes_map = {
            'filme': ['youtube', 'internet_archive'],
            'musica': list(Constantes.FONTES_MUSICA.keys()),
            'livro': list(Constantes.FONTES_LIVRO.keys()),
            'podcast': ['youtube', 'soundcloud'],
            'documentario': ['youtube', 'internet_archive'],
            'curso': ['youtube'],
            'audiolivro': ['youtube'],
            'revista': ['internet_archive'],
            'academico': ['internet_archive', 'open_library'],
            'software': ['internet_archive'],
            'partitura': ['internet_archive'],
            'hq': ['internet_archive'],
            'culinaria': ['internet_archive', 'open_library'],
        }
        return fontes_map.get(tipo, ['youtube'])
    
    def _verificar_disponibilidade(self, res: Dict, frame_item: ctk.CTkFrame, lbl_disponivel: ctk.CTkLabel, btn_baixar: ctk.CTkButton):
        """Verifica disponibilidade em background (apenas para livros)"""
        if self.tipo_padrao != 'livro':
            # Para não-livros, considera disponível por padrão
            self.cache_disponibilidade[res['id']] = True
            lbl_disponivel.configure(text="  [DOWNLOAD]", text_color=Constantes.VERDE_SUCESSO)
            btn_baixar.configure(state="normal")
            return True
        
        item_id = res['id']
        
        # Se já está no cache, atualiza imediatamente
        if item_id in self.cache_disponibilidade:
            disponivel = self.cache_disponibilidade[item_id]
            texto = "  [DOWNLOAD]" if disponivel else "  [ERRO]"
            cor = Constantes.VERDE_SUCESSO if disponivel else Constantes.VERMELHO_ERRO
            lbl_disponivel.configure(text=texto, text_color=cor)
            if disponivel:
                btn_baixar.configure(state="normal")
            else:
                btn_baixar.configure(state="disabled")
            return disponivel
        
        # Marcar como verificando
        self.cache_disponibilidade[item_id] = False
        lbl_disponivel.configure(text="  [CARREGANDO]", text_color="#FFA500")
        btn_baixar.configure(state="disabled")
        
        def verificar():
            try:
                disponivel = False
                url = res['url']
                
                # ===== OPEN LIBRARY =====
                if 'openlibrary.org' in url:
                    work_id = url.split('/')[-1]
                    if work_id.startswith('ol_'):
                        work_id = work_id.replace('ol_', '')
                    
                    editions_url = f"https://openlibrary.org/works/{work_id}/editions.json?limit=15"
                    
                    try:
                        response = requests.get(editions_url, timeout=15)
                        if response.status_code == 200:
                            data = response.json()
                            editions = data.get('entries', [])
                            
                            for edition in editions:
                                # Verifica ocaid (Internet Archive)
                                if 'ocaid' in edition:
                                    ocaid = edition['ocaid']
                                    for ext in ['epub', 'pdf']:
                                        test_url = f"https://archive.org/download/{ocaid}/{ocaid}.{ext}"
                                        try:
                                            if requests.head(test_url, timeout=5).status_code == 200:
                                                disponivel = True
                                                break
                                        except:
                                            pass
                                    if disponivel:
                                        break
                                
                                # Verifica ia
                                if 'ia' in edition:
                                    for item in edition.get('ia', []):
                                        if item.endswith('.epub') or item.endswith('.pdf'):
                                            disponivel = True
                                            break
                                    if disponivel:
                                        break
                    except Exception as e:
                        logger.error(f"Erro Open Library: {e}")
                
                # ===== GUTENBERG =====
                elif 'gutenberg.org' in url:
                    book_id = url.split('/')[-1]
                    formatos_teste = [
                        f"https://www.gutenberg.org/ebooks/{book_id}.epub.images",
                        f"https://www.gutenberg.org/ebooks/{book_id}.epub.noimages",
                        f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.epub",
                        f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt",
                    ]
                    
                    for test_url in formatos_teste:
                        try:
                            response = requests.head(test_url, timeout=8, allow_redirects=True)
                            if response.status_code == 200:
                                disponivel = True
                                break
                        except:
                            continue
                
                # ===== INTERNET ARCHIVE =====
                elif 'archive.org' in url:
                    disponivel = True
                
                # Atualizar cache
                self.cache_disponibilidade[item_id] = disponivel
                
                # Atualizar interface
                texto = "  [DOWNLOAD]" if disponivel else "  [ERRO]"
                cor = Constantes.VERDE_SUCESSO if disponivel else Constantes.VERMELHO_ERRO
                
                self.janela.after(0, lambda: self._atualizar_item_interface(
                    lbl_disponivel,
                    btn_baixar,
                    texto,
                    cor,
                    disponivel
                ))
                
            except Exception as e:
                logger.error(f"Erro verificação: {e}")
                self.cache_disponibilidade[item_id] = False
                self.janela.after(0, lambda: self._atualizar_item_interface(
                    lbl_disponivel,
                    btn_baixar,
                    "  [ERRO]",
                    Constantes.VERMELHO_ERRO,
                    False
                ))
        
        threading.Thread(target=verificar, daemon=True).start()
        return False
    
    def _atualizar_item_interface(self, lbl_disponivel, btn_baixar, texto, cor, disponivel):
        """Atualiza a interface após verificação"""
        try:
            lbl_disponivel.configure(text=texto, text_color=cor)
            if disponivel:
                btn_baixar.configure(state="normal")
            else:
                btn_baixar.configure(state="disabled")
        except:
            pass
    
    def buscar(self, event=None):
        """Inicia busca em múltiplas fontes"""
        termo_titulo = self.entry_titulo.get().strip()
        termo_autor = self.entry_autor.get().strip()
        
        if not termo_titulo and not termo_autor:
            self._mostrar_erro("Preencha título ou autor/artista")
            return
        
        # Limpa resultados anteriores
        for widget in self.frame_resultados.winfo_children():
            widget.destroy()
        self.botoes_download.clear()
        
        tipo = self.tipo_padrao
        fontes = self._determinar_fontes(tipo)
        
        # Mostra mensagem de busca
        msg_busca = f"[BUSCA] Buscando em {len(fontes)} fontes"
        if termo_autor:
            msg_busca += f" por {termo_autor}"
        if termo_titulo:
            msg_busca += f" - {termo_titulo}"
        
        ctk.CTkLabel(
            self.frame_resultados,
            text=msg_busca,
            text_color=self.cor_azul
        ).pack(pady=8)
        self.janela.update()
        
        # Inicia busca em thread separada
        threading.Thread(
            target=self._buscar_multiplas_fontes,
            args=(termo_titulo, termo_autor, tipo, fontes),
            daemon=True
        ).start()
    
    def _buscar_multiplas_fontes(self, termo_titulo, termo_autor, tipo, fontes):
        """Busca em múltiplas fontes (executado em thread)"""
        try:
            todos = []
            self.downloader.busca_especifica = True
            
            if termo_titulo and termo_autor:
                for fonte in fontes:
                    # Busca por autor
                    res_autor = self.downloader.buscar_videos(
                        termo_autor, fonte, tipo, 8,
                        termo_titulo=termo_titulo,
                        termo_autor=termo_autor
                    )
                    for r in res_autor:
                        r['fonte_busca'] = f"{fonte} (autor)"
                    todos.extend(res_autor)
                    
                    # Busca por título
                    res_titulo = self.downloader.buscar_videos(
                        termo_titulo, fonte, tipo, 8,
                        termo_titulo=termo_titulo,
                        termo_autor=termo_autor
                    )
                    for r in res_titulo:
                        r['fonte_busca'] = f"{fonte} (título)"
                    todos.extend(res_titulo)
                    
                    # Busca combinada
                    if self.combinar_var.get():
                        termo_combinado = f"{termo_titulo} {termo_autor}"
                        res_combinado = self.downloader.buscar_videos(
                            termo_combinado, fonte, tipo, 4,
                            termo_titulo=termo_titulo,
                            termo_autor=termo_autor
                        )
                        for r in res_combinado:
                            r['fonte_busca'] = f"{fonte} (combinado)"
                        todos.extend(res_combinado)
            
            elif termo_autor:
                for fonte in fontes:
                    res = self.downloader.buscar_videos(
                        termo_autor, fonte, tipo, 12,
                        termo_autor=termo_autor
                    )
                    for r in res:
                        r['fonte_busca'] = f"{fonte}"
                    todos.extend(res)
            
            elif termo_titulo:
                for fonte in fontes:
                    res = self.downloader.buscar_videos(
                        termo_titulo, fonte, tipo, 12,
                        termo_titulo=termo_titulo
                    )
                    for r in res:
                        r['fonte_busca'] = f"{fonte}"
                    todos.extend(res)
            
            # Remover duplicatas
            unicos = {}
            for r in todos:
                if r['id'] not in unicos:
                    unicos[r['id']] = r
            
            delattr(self.downloader, 'busca_especifica')
            self.janela.after(0, self._mostrar_resultados, list(unicos.values()), tipo)
            
        except Exception as e:
            if hasattr(self.downloader, 'busca_especifica'):
                delattr(self.downloader, 'busca_especifica')
            self.janela.after(0, lambda: self._mostrar_erro(str(e)))
    
    def _mostrar_resultados(self, resultados, tipo):
        """Exibe os resultados da busca na interface"""
        for widget in self.frame_resultados.winfo_children():
            widget.destroy()
        
        if not resultados:
            ctk.CTkLabel(
                self.frame_resultados,
                text="[ERRO] Nenhum resultado encontrado",
                text_color=Constantes.VERMELHO_ERRO
            ).pack(pady=15)
            return
        
        # Cabeçalho com número de resultados
        ctk.CTkLabel(
            self.frame_resultados,
            text=f"[OK] {len(resultados)} resultados encontrados",
            font=("Roboto", 12, "bold"),
            text_color=self.cor_azul
        ).pack(pady=4)
        
        # Mapeamento de ícones por tipo (tudo em texto)
        icone_map = {
            'filme': '[FILME]',
            'musica': '[MUSICA]',
            'livro': '[LIVRO]',
            'podcast': '[PODCAST]',
            'documentario': '[DOC]',
            'curso': '[CURSO]',
            'audiolivro': '[AUDIO]',
            'revista': '[REVISTA]',
            'academico': '[ARTIGO]',
            'software': '[SOFT]',
            'partitura': '[PART]',
            'hq': '[HQ]',
            'culinaria': '[CULINARIA]'
        }
        icone = icone_map.get(tipo, '[ALFINETE]')
        
        # Exibe cada resultado
        for i, res in enumerate(resultados[:15]):
            self._criar_item_resultado(res, i, icone, tipo)
    
    def _criar_item_resultado(self, res, indice, icone, tipo):
        """Cria um item de resultado na interface"""
        # Frame principal para este item
        frame_item = ctk.CTkFrame(self.frame_resultados)
        frame_item.pack(fill="x", pady=1, padx=4)
        
        titulo = res['titulo'][:50] + "..." if len(res['titulo']) > 50 else res['titulo']
        
        # Frame para título e disponibilidade
        frame_titulo = ctk.CTkFrame(frame_item, fg_color="transparent")
        frame_titulo.pack(fill="x", padx=4, pady=1)
        
        ctk.CTkLabel(
            frame_titulo,
            text=f"{icone} {indice+1}. {titulo}",
            anchor="w",
            font=("Roboto", 10, "bold"),
            text_color=self.cor_azul
        ).pack(side="left")
        
        # Label de disponibilidade (só para livros)
        lbl_disponivel = None
        if tipo == 'livro':
            lbl_disponivel = ctk.CTkLabel(
                frame_titulo,
                text="  [CARREGANDO]",
                anchor="e",
                font=("Roboto", 10, "bold"),
                text_color="#FFA500"
            )
            lbl_disponivel.pack(side="right")
        
        # Informações do item
        info = []
        
        # Autor/Artista/Diretor
        if tipo in ['livro', 'culinaria', 'revista', 'academico']:
            autor = res['entry'].get('creator', res['entry'].get('uploader', 'Desconhecido'))
            info.append(f"[USUARIO] {str(autor)[:25]}")
        else:
            autor = res['entry'].get('uploader', 'Desconhecido')
            info.append(f"[USUARIO] {str(autor)[:25]}")
        
        # Duração (para filmes, músicas, etc.)
        if res.get('duracao') and res['duracao'] > 0:
            duracao_min = int(res['duracao'] // 60)
            duracao_seg = int(res['duracao'] % 60)
            info.append(f"[TEMPO] {duracao_min}:{duracao_seg:02d}")
        
        # Fonte da busca
        if 'fonte_busca' in res:
            info.append(f"[ALFINETE] {res['fonte_busca']}")
        
        ctk.CTkLabel(
            frame_item,
            text=" | ".join(info),
            anchor="w",
            font=("Roboto", 8),
            text_color="#AAAAAA"
        ).pack(anchor="w", padx=4)
        
        # Botão BAIXAR
        btn_baixar = ctk.CTkButton(
            frame_item,
            text="[DOWNLOAD] BAIXAR",
            width=70,
            height=24,
            fg_color=self.cor_azul,
            font=("Roboto", 9),
            state="disabled" if tipo == 'livro' else "normal",
            command=lambda r=res: self._baixar_item(r)
        )
        btn_baixar.pack(anchor="e", padx=4, pady=1)
        
        # Guarda referência ao botão
        self.botoes_download[res['id']] = btn_baixar
        
        # Inicia verificação de disponibilidade para livros
        if tipo == 'livro' and lbl_disponivel:
            self._verificar_disponibilidade(res, frame_item, lbl_disponivel, btn_baixar)
    
    def _mostrar_erro(self, erro):
        """Mostra mensagem de erro"""
        for widget in self.frame_resultados.winfo_children():
            widget.destroy()
        ctk.CTkLabel(
            self.frame_resultados,
            text=f"[ERRO] Erro: {erro}",
            text_color=Constantes.VERMELHO_ERRO
        ).pack(pady=15)
    
    # ============================================================================
    # MÉTODOS DE DOWNLOAD - VERSÃO MULTI-DOWNLOAD (SEM SÍMBOLOS UNICODE)
    # ============================================================================
    
    def _baixar_item(self, info):
        """
        Inicia download sem fechar a janela
        Funciona para filmes, músicas, livros e todos os outros tipos
        """
        item_id = info['id']
        
        # Desabilita o botão clicado
        if item_id in self.botoes_download:
            self.botoes_download[item_id].configure(
                state="disabled",
                text="[CARREGANDO]..."
            )
        
        # Incrementa contador
        self.downloads_em_andamento += 1
        self._atualizar_status_downloads()
        self._atualizar_status_texto(f"[DOWNLOAD] Iniciado: {info['titulo'][:30]}...")
        
        # Inicia o download em thread separada baseado no tipo
        if info['modo'] == 'filme':
            thread = threading.Thread(target=self._executar_download_filme, args=(info, item_id))
        elif info['modo'] == 'musica':
            thread = threading.Thread(target=self._executar_download_musica, args=(info, item_id))
        else:
            thread = threading.Thread(target=self._executar_download_livro, args=(info, item_id))
        
        thread.daemon = True
        thread.start()
    
    def _executar_download_filme(self, info, item_id):
        """Executa download de filme"""
        try:
            sucesso = self.downloader.baixar_filme(info)
            self.janela.after(0, lambda: self._finalizar_download(info, item_id, sucesso))
        except Exception as e:
            self.janela.after(0, lambda: self._finalizar_download(info, item_id, False, str(e)))
    
    def _executar_download_musica(self, info, item_id):
        """Executa download de música"""
        try:
            sucesso = self.downloader.baixar_musica(info)
            self.janela.after(0, lambda: self._finalizar_download(info, item_id, sucesso))
        except Exception as e:
            self.janela.after(0, lambda: self._finalizar_download(info, item_id, False, str(e)))
    
    def _executar_download_livro(self, info, item_id):
        """Executa download de livro"""
        try:
            sucesso = self.downloader.baixar_livro(info)
            self.janela.after(0, lambda: self._finalizar_download(info, item_id, sucesso))
        except Exception as e:
            self.janela.after(0, lambda: self._finalizar_download(info, item_id, False, str(e)))
    
    def _finalizar_download(self, info, item_id, sucesso, erro=None):
        """Finaliza download e atualiza interface"""
        self.downloads_em_andamento -= 1
        
        if sucesso:
            self.downloads_concluidos.append(item_id)
            
            # Atualiza o botão se ainda existir
            if item_id in self.botoes_download:
                self.botoes_download[item_id].configure(
                    text="[OK] BAIXADO",
                    state="disabled",
                    fg_color=Constantes.VERDE_SUCESSO
                )
            
            self._atualizar_status_texto(f"[OK] Concluído: {info['titulo'][:30]}...")
        else:
            # Reabilita o botão em caso de erro
            if item_id in self.botoes_download:
                self.botoes_download[item_id].configure(
                    text="[DOWNLOAD] BAIXAR",
                    state="normal",
                    fg_color=self.cor_azul
                )
            
            erro_msg = f" {erro[:30]}" if erro else ""
            self._atualizar_status_texto(f"[ERRO] Falha: {info['titulo'][:30]}...{erro_msg}")
        
        self._atualizar_status_downloads()
    
    def _atualizar_status_texto(self, texto):
        """Atualiza o texto de status"""
        self.lbl_status_texto.configure(text=texto)
    
    def _atualizar_status_downloads(self):
        """Atualiza o contador de downloads na interface"""
        if self.downloads_em_andamento > 0 and self.downloads_concluidos:
            self.lbl_status_contador.configure(
                text=f"[DOWNLOAD] {self.downloads_em_andamento} | [OK] {len(self.downloads_concluidos)}",
                text_color="#FFA500"
            )
        elif self.downloads_em_andamento > 0:
            self.lbl_status_contador.configure(
                text=f"[DOWNLOAD] {self.downloads_em_andamento}",
                text_color="#FFA500"
            )
        elif self.downloads_concluidos:
            self.lbl_status_contador.configure(
                text=f"[OK] {len(self.downloads_concluidos)} concluído(s)",
                text_color=Constantes.VERDE_SUCESSO
            )
        else:
            self.lbl_status_contador.configure(text="")


# ============================================================================
# INTERFACE PRINCIPAL - CORRIGIDA PARA WINDOWS SCALING E REDUZIDA
# ============================================================================

class Interface:
    """Interface gráfica principal - CORRIGIDA E REDUZIDA (20% menor)"""
    
    def __init__(self, coletor: ColetorAutomatico, downloader: Downloader):
        self.coletor = coletor
        self.downloader = downloader
        self.downloader.log_callback = self._log
        self.ativo = False
        
        # Configurar CustomTkinter com valores inteiros
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Desabilitar scaling automático para evitar floats
        try:
            ctk.deactivate_automatic_dpi_awareness()
        except:
            pass
        
        self.cor_azul = Constantes.AZUL_ROYAL
        self.cor_azul_claro = Constantes.AZUL_ROYAL_CLARO
        self.cor_azul_escuro = Constantes.AZUL_ROYAL_ESCURO
        self.cor_demanda = Constantes.LARANJA_DEMANDA
        
        self.janela = ctk.CTk()
        self.janela.title("[LIVRO] VALTER CULTURAL v6.7 - UNIVERSAL [LIVRO]")
        
        # Tamanho reduzido em 20%
        largura_janela = 640
        altura_janela = 544
        
        # Centralizar
        largura_tela = self.janela.winfo_screenwidth()
        altura_tela = self.janela.winfo_screenheight()
        
        pos_x = int((largura_tela - largura_janela) // 2)
        pos_y = int((altura_tela - altura_janela) // 2 - 20)
        
        self.janela.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")
        self.janela.minsize(600, 520)
        self.janela.protocol("WM_DELETE_WINDOW", self._fechar)
        
        self._criar_interface()
        self._atualizar_status()
    
    def _criar_interface(self):
        # Título principal
        self.frame_titulo = ctk.CTkFrame(self.janela, fg_color=self.cor_azul, corner_radius=32)
        self.frame_titulo.pack(pady=12, padx=32, fill="x")
        
        self.label_titulo = ctk.CTkLabel(
            self.frame_titulo,
            text="[LIVRO] VALTER CULTURAL v6.7 [LIVRO]",
            font=("Comic Sans MS", 26, "bold"),
            text_color="#FFFFFF"
        )
        self.label_titulo.pack(pady=12)
        
        # ===== SEÇÃO 1: COLETA AUTOMÁTICA =====
        self.frame_auto = ctk.CTkFrame(self.janela, fg_color="#2d2d2d", corner_radius=12)
        self.frame_auto.pack(pady=6, padx=16, fill="x")
        
        ctk.CTkLabel(
            self.frame_auto,
            text="[ROBO] COLETA AUTOMATICA",
            font=("Roboto", 12, "bold"),
            text_color=self.cor_azul_claro
        ).pack(pady=4)
        
        frame_stats = ctk.CTkFrame(self.frame_auto, fg_color="transparent")
        frame_stats.pack(pady=1)
        
        ctk.CTkLabel(frame_stats, text="[FILME]", font=("Roboto", 14)).pack(side="left", padx=1)
        ctk.CTkLabel(frame_stats, text="Filmes", text_color=self.cor_azul, font=("Roboto", 9)).pack(side="left")
        self.lbl_filmes = ctk.CTkLabel(frame_stats, text="0", font=("Roboto", 10, "bold"))
        self.lbl_filmes.pack(side="left", padx=4)
        
        ctk.CTkLabel(frame_stats, text="[MUSICA]", font=("Roboto", 14)).pack(side="left", padx=1)
        ctk.CTkLabel(frame_stats, text="Músicas", text_color=self.cor_azul, font=("Roboto", 9)).pack(side="left")
        self.lbl_musicas = ctk.CTkLabel(frame_stats, text="0", font=("Roboto", 10, "bold"))
        self.lbl_musicas.pack(side="left", padx=4)
        
        ctk.CTkLabel(frame_stats, text="[LIVRO]", font=("Roboto", 14)).pack(side="left", padx=1)
        ctk.CTkLabel(frame_stats, text="Livros", text_color=self.cor_azul, font=("Roboto", 9)).pack(side="left")
        self.lbl_livros = ctk.CTkLabel(frame_stats, text="0", font=("Roboto", 10, "bold"))
        self.lbl_livros.pack(side="left", padx=4)
        
        self.btn_auto = ctk.CTkButton(
            self.frame_auto,
            text="[FOGUETE] ATIVAR",
            command=self._toggle_auto,
            fg_color=self.cor_azul,
            hover_color=self.cor_azul_claro,
            height=30,
            width=160,
            font=("Roboto", 11, "bold")
        )
        self.btn_auto.pack(pady=6)
        
        ctk.CTkLabel(self.janela, text="-" * 48, text_color=self.cor_azul).pack(pady=4)
        
        # ===== SEÇÃO 2: BUSCAS ESPECÍFICAS =====
        self.frame_buscas = ctk.CTkFrame(self.janela, fg_color="#2d2d2d", corner_radius=12)
        self.frame_buscas.pack(pady=4, padx=16, fill="both", expand=True)
        
        ctk.CTkLabel(
            self.frame_buscas,
            text="[ALVO] BUSCAS ESPECIFICAS",
            font=("Roboto", 12, "bold"),
            text_color=self.cor_demanda
        ).pack(pady=4)
        
        grid_botoes = ctk.CTkFrame(self.frame_buscas, fg_color="transparent")
        grid_botoes.pack(pady=4, padx=8, fill="both", expand=True)
        
        for i in range(4):
            grid_botoes.grid_columnconfigure(i, weight=1, minsize=120)
        
        botoes_linha1 = [
            ("[FILME] Filmes", "filme"),
            ("[MUSICA] Músicas", "musica"),
            ("[LIVRO] Livros", "livro"),
            ("[PODCAST] Podcasts", "podcast")
        ]
        
        for i, (texto, tipo) in enumerate(botoes_linha1):
            btn = ctk.CTkButton(
                grid_botoes,
                text=texto,
                command=lambda t=tipo: self._abrir_busca_especifica(t),
                fg_color=Constantes.CINZA_BOTAO,
                hover_color="#6A6A6A",
                height=34,
                font=("Roboto", 9)
            )
            btn.grid(row=0, column=i, padx=4, pady=4, sticky="ew")
        
        botoes_linha2 = [
            ("[DOC] Documentários", "documentario"),
            ("[CURSO] Cursos", "curso"),
            ("[AUDIO] Audiolivros", "audiolivro"),
            ("[REVISTA] Revistas", "revista")
        ]
        
        for i, (texto, tipo) in enumerate(botoes_linha2):
            btn = ctk.CTkButton(
                grid_botoes,
                text=texto,
                command=lambda t=tipo: self._abrir_busca_especifica(t),
                fg_color=Constantes.CINZA_BOTAO,
                hover_color="#6A6A6A",
                height=34,
                font=("Roboto", 9)
            )
            btn.grid(row=1, column=i, padx=4, pady=4, sticky="ew")
        
        botoes_linha3 = [
            ("[ARTIGO] Artigos", "academico"),
            ("[SOFT] Softwares", "software"),
            ("[PART] Partituras", "partitura"),
            ("[HQ] HQs", "hq")
        ]
        
        for i, (texto, tipo) in enumerate(botoes_linha3):
            btn = ctk.CTkButton(
                grid_botoes,
                text=texto,
                command=lambda t=tipo: self._abrir_busca_especifica(t),
                fg_color=Constantes.CINZA_BOTAO,
                hover_color="#6A6A6A",
                height=34,
                font=("Roboto", 9)
            )
            btn.grid(row=2, column=i, padx=4, pady=4, sticky="ew")
        
        botoes_linha4 = [
            ("[CULINARIA] Culinária", "culinaria"),
            ("[BUSCA] BUSCA LIVRE", "livre"),
            ("", ""),
            ("", "")
        ]
        
        for i, (texto, tipo) in enumerate(botoes_linha4):
            if texto:
                if tipo == "livre":
                    cor = self.cor_demanda
                    cor_hover = "#FFA500"
                else:
                    cor = Constantes.CINZA_BOTAO
                    cor_hover = "#6A6A6A"
                
                btn = ctk.CTkButton(
                    grid_botoes,
                    text=texto,
                    command=lambda t=tipo: self._abrir_busca_especifica(t),
                    fg_color=cor,
                    hover_color=cor_hover,
                    height=34,
                    font=("Roboto", 11, "bold") if tipo == "livre" else ("Roboto", 9),
                    text_color="#000000" if tipo == "livre" else "#FFFFFF"
                )
                btn.grid(row=3, column=i, padx=4, pady=4, sticky="ew")
        
        self.status_atual = ctk.CTkLabel(
            self.janela,
            text="[PAUSADO] Coleta: INATIVA | Buscas: disponíveis",
            font=("Roboto", 9),
            text_color=self.cor_azul
        )
        self.status_atual.pack(pady=2)
        
        self.log = ctk.CTkTextbox(self.janela, height=80, font=("Consolas", 8), fg_color="#0a0a0a")
        self.log.pack(pady=4, padx=12, fill="x")
        
        self.log.insert("end", "=" * 50 + "\n")
        self.log.insert("end", "[LIVRO] VALTER CULTURAL v6.7 - UNIVERSAL [LIVRO]\n")
        self.log.insert("end", "=" * 50 + "\n")
        self.log.insert("end", "[FILME] Filmes | [MUSICA] Músicas | [LIVRO] Livros\n")
        self.log.insert("end", "[ALVO] 12 categorias de busca\n")
        self.log.insert("end", "=" * 50 + "\n")
    
    def _toggle_auto(self):
        if not self.ativo:
            self.ativo = True
            self.coletor.iniciar()
            self.btn_auto.configure(
                text="[PAUSADO] PARAR",
                fg_color=self.cor_azul_escuro
            )
            self.status_atual.configure(
                text="[ATIVO] Coleta: ATIVA | Buscas: disponíveis"
            )
        else:
            self.ativo = False
            self.coletor.parar()
            self.btn_auto.configure(
                text="[FOGUETE] ATIVAR",
                fg_color=self.cor_azul
            )
            self.status_atual.configure(
                text="[PAUSADO] Coleta: INATIVA | Buscas: disponíveis"
            )
    
    def _abrir_busca_especifica(self, tipo: str):
        titulos = {
            'filme': "[FILME] Filmes",
            'musica': "[MUSICA] Músicas",
            'livro': "[LIVRO] Livros",
            'podcast': "[PODCAST] Podcasts",
            'documentario': "[DOC] Documentários",
            'curso': "[CURSO] Cursos",
            'audiolivro': "[AUDIO] Audiolivros",
            'revista': "[REVISTA] Revistas",
            'academico': "[ARTIGO] Artigos",
            'software': "[SOFT] Softwares",
            'partitura': "[PART] Partituras",
            'hq': "[HQ] HQs",
            'culinaria': "[CULINARIA] Culinária",
            'livre': "[BUSCA] Busca Livre"
        }
        
        titulo = titulos.get(tipo, "[BUSCA] Busca")
        janela = JanelaBuscaEspecifica(self.janela, self.downloader, tipo, titulo)
        self._log(f"[ALVO] Abrindo: {titulo}")
    
    def _log(self, msg: str):
        timestamp = datetime.now().strftime('%H:%M:%S')
        self.log.insert("end", f"[{timestamp}] {msg}\n")
        self.log.see("end")
        self.janela.update()
    
    def _atualizar_status(self):
        try:
            total = self.downloader.total_baixados
            self.lbl_filmes.configure(text=str(total // 3))
            self.lbl_musicas.configure(text=str(total // 4))
            self.lbl_livros.configure(text=str(total // 6))
        except:
            pass
        self.janela.after(5000, self._atualizar_status)
    
    def _fechar(self):
        if self.ativo:
            self.coletor.parar()
        self.janela.destroy()
    
    def executar(self):
        self.janela.mainloop()


# ============================================================================
# MAIN
# ============================================================================

def main():
    try:
        logger.info("[FOGUETE] Iniciando Valter Cultural v6.7 (VERSÃO UNIVERSAL)...")
        logger.info("[ALFINETE] Funciona para QUALQUER autor - sem hard-coded")
        logger.info("[ALFINETE] Multi-download - janela não fecha mais")
        logger.info("[ALFINETE] Sem símbolos Unicode - compatível com Windows")
        logger.info("[ALFINETE] FFMPEG CORRIGIDO - fallback para legenda separada")
        logger.info("[ALFINETE] JAMENDO CORRIGIDO - fallback para YouTube")
        logger.info("[ALFINETE] WHISPER CORRIGIDO - verificação de áudio vazio")
        logger.info("[ALFINETE] INTERNET ARCHIVE MELHORADO - múltiplas estratégias")
        
        caminhos = Configuracao.setup_ambiente()
        downloader = Downloader(caminhos)
        coletor = ColetorAutomatico(downloader)
        app = Interface(coletor, downloader)
        app.executar()
        
    except Exception as e:
        logger.error(f"Erro fatal: {e}")
        logger.error(traceback.format_exc())
        print(f"[ERRO] Erro: {e}")
        print("Detalhes salvos em: ~/.valtercultural/valter.log")
        input("Pressione Enter para sair...")


if __name__ == "__main__":
    main()