import os
import unittest

import torch

from assistente import (
    carregar_fala,
    iniciar,
    processar_transcricao,
    transcrever_fala,
    validar_comando,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIOS_DIR = os.path.join(BASE_DIR, "audios")

ADICIONAR_DESTINO = os.path.join(AUDIOS_DIR, "adicionar_destino.wav")
MOSTRAR_ROTEIRO = os.path.join(AUDIOS_DIR, "mostrar_roteiro.wav")
VERIFICAR_RESERVAS = os.path.join(AUDIOS_DIR, "verificar_reservas.wav")
DEFINIR_LEMBRETE = os.path.join(AUDIOS_DIR, "definir_lembrete.wav")


class TestesAssistenteViagem(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        print("Iniciando o modelo e carregando configurações (pode levar um tempo)...")
        cls.dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"

        (
            cls.iniciado,
            cls.processador,
            cls.modelo,
            _, 
            cls.palavras_de_parada,
            cls.acoes, 
        ) = iniciar(cls.dispositivo)

        if not cls.iniciado:
            raise Exception("Falha ao inicializar o assistente no setUpClass. "
                            "Verifique o modelo, o config.json e as dependências.")
        print("Modelo e configurações carregados com sucesso.")

    def testar_01_setup_inicializacao(self):
        print("\nExecutando Teste: Verificação de Setup")
        self.assertTrue(self.iniciado, "O modelo não foi sinalizado como iniciado")
        self.assertIsNotNone(self.processador, "O Processador (Wav2Vec2Processor) é None")
        self.assertIsNotNone(self.modelo, "O Modelo (Wav2Vec2ForCTC) é None")
        self.assertIsNotNone(self.acoes, "As ações do config.json não foram carregadas")
        self.assertTrue(len(self.acoes) == 4, "O config.json não carregou as 4 ações esperadas")

    def testar_02_adicionar_destino(self):
        print("\nExecutando Teste: Adicionar Destino")
        
        fala = carregar_fala(ADICIONAR_DESTINO)
        self.assertIsNotNone(fala, f"Arquivo de áudio não encontrado em {ADICIONAR_DESTINO}")

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        print(f"  > Transcrição: '{transcricao}'")

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        print(f"  > Comando processado: {comando}")

        valido, acao, entidade, motivo = validar_comando(comando, self.acoes)

        self.assertEqual(comando, ["adicionar", "destino"], "O processamento não gerou o comando esperado.")
        self.assertTrue(valido, f"O comando 'adicionar destino' foi INVÁLIDO. Motivo: {motivo}")
        self.assertEqual(acao, "adicionar")
        self.assertEqual(entidade, "destino")
        print("  > Teste 'Adicionar Destino' APROVADO.")

    def testar_03_mostrar_roteiro(self):
        print("\nExecutando Teste: Mostrar Roteiro")
        
        fala = carregar_fala(MOSTRAR_ROTEIRO)
        self.assertIsNotNone(fala, f"Arquivo de áudio não encontrado em {MOSTRAR_ROTEIRO}")

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        print(f"  > Transcrição: '{transcricao}'")

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        print(f"  > Comando processado: {comando}")

        valido, acao, entidade, motivo = validar_comando(comando, self.acoes)
        
        self.assertEqual(comando, ["mostrar", "roteiro"])
        self.assertTrue(valido, f"O comando 'mostrar roteiro' foi INVÁLIDO. Motivo: {motivo}")
        self.assertEqual(acao, "mostrar")
        self.assertEqual(entidade, "roteiro")
        print("  > Teste 'Mostrar Roteiro' APROVADO.")

    def testar_04_verificar_reservas(self):
        print("\nExecutando Teste: Verificar Reservas")
        
        fala = carregar_fala(VERIFICAR_RESERVAS)
        self.assertIsNotNone(fala, f"Arquivo de áudio não encontrado em {VERIFICAR_RESERVAS}")

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        print(f"  > Transcrição: '{transcricao}'")

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        print(f"  > Comando processado: {comando}")

        valido, acao, entidade, motivo = validar_comando(comando, self.acoes)
        
        self.assertEqual(comando, ["verificar", "reservas"])
        self.assertTrue(valido, f"O comando 'verificar reservas' foi INVÁLIDO. Motivo: {motivo}")
        self.assertEqual(acao, "verificar")
        self.assertEqual(entidade, "reservas")
        print("  > Teste 'Verificar Reservas' APROVADO.")

    def testar_05_definir_lembrete(self):
        print("\nExecutando Teste: Definir Lembrete")
        
        fala = carregar_fala(DEFINIR_LEMBRETE)
        self.assertIsNotNone(fala, f"Arquivo de áudio não encontrado em {DEFINIR_LEMBRETE}")

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        print(f"  > Transcrição: '{transcricao}'")

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        print(f"  > Comando processado: {comando}")

        valido, acao, entidade, motivo = validar_comando(comando, self.acoes)
        
        self.assertEqual(comando, ["definir", "lembrete"])
        self.assertTrue(valido, f"O comando 'definir lembrete' foi INVÁLIDO. Motivo: {motivo}")
        self.assertEqual(acao, "definir")
        self.assertEqual(entidade, "lembrete")
        print("  > Teste 'Definir Lembrete' APROVADO.")


if __name__ == "__main__":
    unittest.main()