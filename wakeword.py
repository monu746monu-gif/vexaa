from openwakeword.model import Model
from intent import extract_intent
from action import run_action
import pyaudio
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write

import subprocess
import time
import os

model = Model(
    wakeword_models=["models/hey_jarvis_v0.1.onnx"],
    melspec_model_path="models/melspectrogram.onnx",
    embedding_model_path="models/embedding_model.onnx",
    inference_framework="onnx"
)

audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=16000,
    input=True,
    frames_per_buffer=1280
)

print("Listening for wake word...")

cooldown = False

while True:

    if cooldown:
        time.sleep(2)
        cooldown = False

    audio_data = stream.read(1280, exception_on_overflow=False)

    audio_array = np.frombuffer(audio_data, dtype=np.int16)

    prediction = model.predict(audio_array)

    for wakeword, score in prediction.items():

        if score > 0.5:

            cooldown = True

            print("Wake word detected!")

            os.system('say "Hey jarvis"')

            time.sleep(1.5)

            fs = 16000
            max_seconds = 10
            silence_threshold = 500
            silence_duration = 10

            print("Recording command...")

            recorded_audio = []

            silent_chunks = 0
            chunk_size = 1024

            max_chunks = int((fs / chunk_size) * max_seconds)

            silence_chunks_needed = int(
                (fs / chunk_size) * silence_duration
            )

            input_stream = sd.InputStream(
                samplerate=fs,
                channels=1,
                dtype='int16',
                blocksize=chunk_size
            )

            input_stream.start()

            for _ in range(max_chunks):

                chunk, overflowed = input_stream.read(chunk_size)

                recorded_audio.append(chunk)

                volume = np.abs(chunk).mean()

                if volume < silence_threshold:
                    silent_chunks += 1
                else:
                    silent_chunks = 0

                if silent_chunks > silence_chunks_needed:
                    print("Silence detected. Stopping recording.")
                    break

            input_stream.stop()
            input_stream.close()

            recording = np.concatenate(recorded_audio, axis=0)

            write("command.wav", fs, recording)

            print("Transcribing...")

            result = subprocess.run(
                [
                    "/Users/monupoonia/Desktop/whisper/whisper.cpp/build/bin/whisper-cli",
                    "-m",
                    "/Users/monupoonia/Desktop/whisper/whisper.cpp/models/ggml-base.en.bin",
                    "-f",
                    "command.wav"
                ],
                capture_output=True,
                text=True
            )

            print(result.stdout)
            text = result.stdout

intent_data = extract_intent(text)
run_action(intent_data)