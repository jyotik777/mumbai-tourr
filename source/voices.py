import numpy as np,soundfile as sf,subprocess,os,json
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.int8.onnx','voices-v1.0.bin');print([v for v in k.get_voices() if v[0]=='h'])
L={'h_in':('hm_omega','ये शहर कभी नहीं रुकता।',.92),'h_sea':('hm_omega','समंदर सब सुनता है।',.9),'h_time':('hm_omega','वक़्त मेरे साथ है।',.9),'h_top':('hm_omega','यहाँ से पूरा शहर दिखता है।',.92),'h_home':('hm_omega','यही है मेरी मुंबई।',.9),'h_station':('hm_omega','यहाँ हर कोई कहीं जा रहा है।',.95),'h_go':('hm_omega','रुक जा!',1.0),'h_got':('hm_omega','बस। अब दौड़ना बंद।',.95),'h_end':('hm_omega','मुंबई जाग गई।',.88),
'p_thief':('hm_psi','चोर! चोर! पकड़ो उसे!',1.15),'p_good':('hm_psi','शाबाश, मुंबईकर!',1.0),'t_stop':('hm_psi','गाड़ी रोको! पहले लोगों को जाने दो।',1.1),'t_hey':('hm_psi','भाई साहब, सड़क पर संभल के!',1.08),'th_sorry':('hm_psi','छोड़ दो भाई, गलती हो गई!',1.2),
's_dadar':('hf_alpha','पुढील स्टेशन, दादर। अगला स्टेशन, दादर।',.88),'s_church':('hf_alpha','पुढील स्टेशन, चर्चगेट। अगला स्टेशन, चर्चगेट।',.88),'s_plat':('hf_alpha','प्लेटफ़ॉर्म नंबर दो पर आने वाली लोकल, चर्चगेट जाएगी।',.9),'c_who':('hf_beta','अरे, ऊपर देखो! वो कौन है?',1.1),'c_bus':('hm_psi','आगे बढ़ो, आगे बढ़ो!',1.1)}
O='/home/claude/mumbai-tourr/assets/voice';os.makedirs(O,exist_ok=True);dur={}
for n,(v,t,s) in L.items():
    a,sr=k.create(t,voice=v,speed=s,lang='hi');a=a/max(1e-6,abs(a).max())*.9;sf.write('t.wav',a,sr);dur[n]=round(len(a)/sr,2)
    f={'h':'asetrate=24000*0.93,aresample=24000,atempo=1.04,bass=g=4:f=140,acompressor=threshold=-18dB:ratio=3','s':'highpass=f=380,lowpass=f=3600,aecho=0.8:0.6:70|140:0.32|0.18','p':'highpass=f=160,acompressor=threshold=-20dB:ratio=4,volume=1.2','t':'highpass=f=160,acompressor=threshold=-20dB:ratio=4','c':'highpass=f=200,aecho=0.8:0.5:45:0.2'}[n[0]]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','t.wav','-af',f+',loudnorm=I=-16:TP=-1.5','-ac','1','-ar','32000','-b:a','56k',f'{O}/{n}.mp3'],check=True)
print(dur)
