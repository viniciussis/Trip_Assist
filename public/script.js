const transcriptionDisplay = document.getElementById('transcription');
const recordButton = document.getElementById('recordButton');
const statusDisplay = document.getElementById('status');
const resultDisplay = document.getElementById('result');

let recorder;
let audioContext;
let stream;
let isRecording = false;

recordButton.addEventListener('click', async () => {
    if (!isRecording) {
        try {
            stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            audioContext = new (window.AudioContext || window.webkitAudioContext)();
            const source = audioContext.createMediaStreamSource(stream);
            recorder = new Recorder(source, { numChannels: 1 });
            recorder.record();

            statusDisplay.textContent = 'Gravando... (Fale seu comando)';
            recordButton.textContent = 'Parar Gravação';
            recordButton.style.backgroundColor = '#ff6b6b'; 
            isRecording = true;
        } catch (err) {
            console.error('Erro ao acessar microfone:', err);
            statusDisplay.textContent = 'Erro ao acessar microfone.';
        }
    } else {
        recorder.stop();
        stream.getTracks().forEach(track => track.stop());

        statusDisplay.textContent = 'Processando...';
        recordButton.textContent = 'Pressione para Falar';
        recordButton.style.backgroundColor = '#28a745'; 
        isRecording = false;

        recorder.exportWAV(async (audioBlob) => {
            const formData = new FormData();
            formData.append('fala', audioBlob, 'fala.wav');

            try {
                const response = await fetch('/reconhecer_comando', {
                    method: 'POST',
                    body: formData
                });

                const result = await response.json();

                if (response.ok) {
                    transcriptionDisplay.textContent = result.transcricao || "(Nenhuma transcrição)";
                    resultDisplay.textContent = result.resultado || "(Nenhuma ação executada)";
                } else {
                    transcriptionDisplay.textContent = "Erro na resposta do servidor.";
                    resultDisplay.textContent = result.erro || "Erro desconhecido";
                }

            } catch (error) {
                transcriptionDisplay.textContent = "Erro na comunicação com o servidor.";
                resultDisplay.textContent = "Verifique o console do navegador.";
                console.error("Erro:", error);
            }

            statusDisplay.textContent = 'Esperando';
        });
    }
});