import json
import os
import secrets
import wave
from threading import Thread

import pyaudio
from flask import Flask, Response, request, send_from_directory
from nltk import corpus, word_tokenize
from nltk.tokenize import word_tokenize

from inicializador_modelo import *
from transcritor import *
from viagem_lembretes import *
from viagem_reservas import *
from viagem_roteiro import *

LINGUAGEM = "portuguese"
FORMATO = pyaudio.paInt16
CANAIS = 1
AMOSTRAS = 1024
TEMPO_GRAVACAO = 5

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CAMINHO_AUDIO_FALAS = os.path.join(BASE_DIR, "temp")
CONFIGURACOES = os.path.join(BASE_DIR, "config.json")
# -----------------------------

MODO_LINHA_DE_COMANDO = 1
MODO_WEB = 2
MODO_DE_FUNCIONAMENTO = MODO_LINHA_DE_COMANDO


def iniciar(dispositivo):
    modelo_iniciado, processador, modelo = iniciar_modelo(MODELOS[0], dispositivo)
    gravador = pyaudio.PyAudio()
    palavras_de_parada = set(corpus.stopwords.words(LINGUAGEM))

    if not os.path.exists(CAMINHO_AUDIO_FALAS):
        os.makedirs(CAMINHO_AUDIO_FALAS)

    try:
        with open(CONFIGURACOES, "r", encoding="utf-8") as arquivo_configuracoes:
            configuracoes = json.load(arquivo_configuracoes)
            acoes = configuracoes["acoes"]
            arquivo_configuracoes.close()
    except FileNotFoundError:
        print(f"ERRO: Arquivo 'config.json' não encontrado no caminho: {CONFIGURACOES}")
        print("Por favor, crie o 'config.json' antes de continuar.")
        return False, None, None, None, None, None
    except json.JSONDecodeError:
        print(f"ERRO: O arquivo 'config.json' está mal formatado.")
        return False, None, None, None, None, None

    return modelo_iniciado, processador, modelo, gravador, palavras_de_parada, acoes


def iniciar_atuadores():
    atuadores = []

    if iniciar_roteiro():
        atuadores.append({"nome": "roteiro", "atuacao": atuar_sobre_roteiro})

    if iniciar_reservas():
        atuadores.append({"nome": "reservas", "atuacao": atuar_sobre_reservas})

    if iniciar_lembretes():
        atuadores.append({"nome": "lembrete", "atuacao": atuar_sobre_lembretes})

    if not atuadores:
        print("Nenhum atuador iniciado com sucesso.")
    else:
        print(f"{len(atuadores)} atuador(es) iniciado(s).")

    return atuadores


def capturar_fala(gravador):
    gravacao = gravador.open(
        format=FORMATO,
        channels=CANAIS,
        rate=TAXA_AMOSTRAGEM,
        input=True,
        frames_per_buffer=AMOSTRAS,
    )

    print("fale o seu comando...")

    fala = []
    for _ in range(0, int(TAXA_AMOSTRAGEM / AMOSTRAS * TEMPO_GRAVACAO)):
        fala.append(gravacao.read(AMOSTRAS))

    gravacao.stop_stream()
    gravacao.close()

    print("comando capturado")

    return fala


def gravar_fala(gravador, fala):
    gravado, arquivo = (
        False,
        f"{CAMINHO_AUDIO_FALAS}/{secrets.token_hex(32).lower()}.wav",
    )

    try:
        wav = wave.open(arquivo, "wb")
        wav.setnchannels(CANAIS)
        wav.setsampwidth(gravador.get_sample_size(FORMATO))
        wav.setframerate(TAXA_AMOSTRAGEM)
        wav.writeframes(b"".join(fala))
        wav.close()

        gravado = True
    except Exception as e:
        print(f"erro ao gravar arquivo de fala: {str(e)}")

    return gravado, arquivo


def processar_transcricao(transcricao, palavras_de_parada):
    comando = []
    tokens = word_tokenize(transcricao.lower())
    tokens_filtrados = [t for t in tokens if t not in palavras_de_parada]

    # print(f"Tokens originais: {tokens}")
    # print(f"Tokens filtrados: {tokens_filtrados}")

    i = 0
    while i < len(tokens_filtrados):
        token_atual = tokens_filtrados[i]

        if (
            token_atual == "adicionar"
            and i + 1 < len(tokens_filtrados)
            and tokens_filtrados[i + 1] == "destino"
        ):
            comando.append("adicionar")
            comando.append("destino")
            i += 2

        elif (
            token_atual == "mostrar"
            and i + 1 < len(tokens_filtrados)
            and tokens_filtrados[i + 1] == "roteiro"
        ):
            comando.append("mostrar")
            comando.append("roteiro")
            i += 2

        elif (
            token_atual == "verificar"
            and i + 1 < len(tokens_filtrados)
            and tokens_filtrados[i + 1] == "reservas"
        ):
            comando.append("verificar")
            comando.append("reservas")
            i += 2

        elif (
            token_atual == "definir"
            and i + 1 < len(tokens_filtrados)
            and tokens_filtrados[i + 1] == "lembrete"
        ):
            comando.append("definir")
            comando.append("lembrete")
            i += 2

        else:
            i += 1

    return comando


def validar_comando(comando, acoes):
    valido, acao, dispositivo = False, None, None

    if len(comando) < 2:
        return False, None, None, "Comando incompleto (menos de 2 tokens)"

    acao = comando[0].lower()       
    dispositivo = comando[1].lower() 

    for acao_prevista in acoes:
        nome_acao = acao_prevista["nome"].lower()

        if acao == nome_acao:
            dispositivos_lower = [d.lower() for d in acao_prevista["dispositivos"]]

            if dispositivo in dispositivos_lower:
                valido = True
                return True, acao, dispositivo, "Comando válido"
            else:
                return False, None, None, f"Entidade '{dispositivo}' não permitida para a ação '{acao}'"
            
    return False, None, None, f"Ação '{acao}' não reconhecida"

def atuar(acao, dispositivo, atuadores):
    atuador_alvo = None

    if dispositivo in ["destino", "roteiro"]:
        atuador_alvo = "roteiro"
    elif dispositivo == "reservas":
        atuador_alvo = "reservas"
    elif dispositivo == "lembrete":
        atuador_alvo = "lembrete"

    if atuador_alvo:
        for atuador in atuadores:
            if atuador["nome"] == atuador_alvo:
                atuacao = Thread(target=atuador["atuacao"], args=[acao, dispositivo])
                atuacao.start()
                return

    print(f"Nenhum atuador encontrado para a entidade '{dispositivo}'")


def ativar_linha_de_comando():
    while True:
        print("\n=== Assistente de Viagem (Pressione 1 ou 2) ===")
        print(" 1 - Capturar comando de voz")
        print(" 2 - Sair")
        opcao = input(" > Escolha uma opção: ")

        if opcao == "1":
            fala = capturar_fala(gravador)
            gravado, arquivo = gravar_fala(gravador, fala)
            
            if gravado:
                try:
                    print("[INFO] Processando áudio...")
                    fala_carregada = carregar_fala(arquivo)
                    transcricao = transcrever_fala(dispositivo, fala_carregada, modelo, processador)
                    
                    print(f"[DEBUG] Transcrição: '{transcricao}'")

                    comando = processar_transcricao(transcricao, palavras_de_parada)
                    print(f"[DEBUG] Comando processado: {comando}")

                    valido, acao, dispositivo_alvo, motivo = validar_comando(comando, acoes)
                    
                    if valido:
                        print(f"[INFO] Comando válido detectado: Ação={acao}, Entidade={dispositivo_alvo}")
                        atuar(acao, dispositivo_alvo, atuadores)
                    else:
                        print(f"[AVISO] Comando inválido: {motivo}")
                
                except Exception as e:
                    print(f"[ERRO] Erro no processamento do áudio: {e}")
                
                finally:
                    if os.path.exists(arquivo):
                        os.remove(arquivo) 
            else:
                print("[ERRO] Ocorreu um erro ao gravar a fala.")
        
        elif opcao == "2":
            print("[INFO] Encerrando o assistente...")
            break
        else:
            print("[AVISO] Opção inválida. Tente novamente.")


if __name__ == "__main__":
    dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"

    iniciado, processador, modelo, gravador, palavras_de_parada, acoes = iniciar(
        dispositivo
    )

    if iniciado:
        atuadores = iniciar_atuadores()
        ativar_linha_de_comando()
    else:
        print(
            "Ocorreu um erro de inicialização. Verifique o config.json e as dependências."
        )
