import torch
import torchaudio

TAXA_AMOSTRAGEM = 16_000

def carregar_fala(caminho_audio):
    try:
        audio, amostragem = torchaudio.load(caminho_audio)
    except Exception as e:
        print(f"[ERRO] Não foi possível carregar o arquivo de áudio: {caminho_audio}")
        print(f"       Detalhe: {e}")
        return None

    if audio.shape[0] > 1:
        audio = torch.mean(audio, dim=0, keepdim=True)

    if amostragem != TAXA_AMOSTRAGEM:
        try:
            adaptador_amostragem = torchaudio.transforms.Resample(amostragem, TAXA_AMOSTRAGEM)
            audio = adaptador_amostragem(audio)
        except Exception as e:
            print(f"[ERRO] Falha ao reamostrar o áudio de {amostragem}Hz para {TAXA_AMOSTRAGEM}Hz.")
            print(f"       Detalhe: {e}")
            return None

    return audio.squeeze()

def transcrever_fala(dispositivo, fala, modelo, processador):
    if fala is None:
        return ""

    try:
        entrada = processador(fala, return_tensors="pt", sampling_rate=TAXA_AMOSTRAGEM).input_values.to(dispositivo)
        
        with torch.no_grad(): 
            saida = modelo(entrada).logits

        predicao = torch.argmax(saida, dim=-1)
        transcricao = processador.batch_decode(predicao)[0]

        return transcricao.lower()
    
    except Exception as e:
        print(f"[ERRO] Falha durante a transcrição do áudio.")
        print(f"       Detalhe: {e}")
        return ""
