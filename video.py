import sounddevice as sd
from scipy.io.wavfile import write
import wavio as wv

freq = 44100

#for duration 
dur=5

max_chanel = sd.query_devices(kind="input")["max_input_channels"]
channel = min(2,max_chanel)

print("Voice Recording...")
recording=sd.rec(int(dur * freq),
             samplerate=freq,
             channels=channel,
             dtype="int16")
sd.wait()
print("done")
write("record1.wav",freq,recording)
wv.write("record2.wav",recording,freq,sampwidth=2)
   