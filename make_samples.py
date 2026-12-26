#!/usr/bin/env python3
"""Genera muestras positivas de «Acasio» en espanol con edge-tts (16 kHz mono wav)."""
import asyncio, os, subprocess, sys, tempfile
VOICES = ["es-ES-AlvaroNeural","es-ES-ElviraNeural","es-ES-AbrilNeural","es-ES-ArnauNeural",
          "es-MX-JorgeNeural","es-MX-DaliaNeural","es-MX-CeciliaNeural","es-US-AlonsoNeural",
          "es-US-PalomaNeural","es-AR-TomasNeural","es-AR-ElenaNeural","es-CO-SalomeNeural",
          "es-CL-LorenzoNeural","es-EC-AndreaNeural"]
TEXTS = ["Acasio.", "Acasio", "Acasio, quiero preguntarte algo.", "Oye Acasio.", "Acasio, ponme la radio."]
RATES = ["+0%","+15%","-10%"]
OUT = os.path.join(os.path.dirname(__file__), "samples", "es")

async def run():
    import edge_tts
    os.makedirs(OUT, exist_ok=True)
    n=0
    for v in VOICES:
        for t in TEXTS:
            for r in RATES:
                mp3 = os.path.join(OUT, f"tmp.mp3")
                try:
                    await edge_tts.Communicate(t, v, rate=r).save(mp3)
                except Exception as e:
                    print("skip", v, e); continue
                n+=1
                wav = os.path.join(OUT, f"acasio_{v}_{n:04d}.wav")
                subprocess.run(["ffmpeg","-y","-loglevel","error","-i",mp3,"-ar","16000","-ac","1",wav], check=False)
    try: os.remove(os.path.join(OUT,"tmp.mp3"))
    except OSError: pass
    print("muestras:", n)

asyncio.run(run())
