
import sounddevice #* Para grabar audio
from scipy.io.wavfile import write #* Para guardar el audio

#* Taza de muestreo
fs = 44100 #sample_rate

second = int(input("Duracion de la grabacion (segundos): ")) #enter your required time..
print("Grabando....\n")

#* numero de muestras a grabar
#* channels: 2 canales para estereo, 1 para sonido mono
record_voice = sounddevice.rec(int(second * fs),samplerate=fs,channels=2)
sounddevice.wait()
write("out.wav",fs,record_voice)
print("Finished...\nPlease Check it...")