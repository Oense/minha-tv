import re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
MJ = "https://i.mjh." + "nz/"
AP = "https://www.apsattv." + "com/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    urls_atuais = set(l.strip() for l in f if l.strip().startswith("http"))

CANDIDATOS = [
    ("NZ Freeview (i.mjh)", MJ + "nz/raw-tv.m3u8"),
    ("NZ Freeview GitHub", GH + "matthuisman/i.mjh.nz/master/nz/raw-tv.m3u8"),
    ("Samsung TV Plus NZ", MJ + "SamsungTVPlus/nz.m3u8"),
    ("Samsung TV Plus NZ GH", GH + "matthuisman/i.mjh.nz/master/SamsungTVPlus/nz.m3u8"),
    ("Plex NZ", MJ + "Plex/nz.m3u8"),
    ("Plex NZ GH", GH + "matthuisman/i.mjh.nz/master/Plex/nz.m3u8"),
    ("APSATT NZ", AP + "nz.m3u"),
    ("Free-TV New Zealand", GH + "Free-TV/IPTV/master/playlists/playlist_new_zealand.m3u8"),
]

for nome, url in CANDIDATOS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        linhas = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore").splitlines()
        urls_lista = set(l.strip() for l in linhas if l.strip().startswith("http"))
        novos = len(urls_lista - urls_atuais)
        if novos > 0:
            print(f"VENCEDOR | {nome:<24} | Canais NOVOS: {novos:<5} (de {len(urls_lista)})")
    except Exception:
        pass
