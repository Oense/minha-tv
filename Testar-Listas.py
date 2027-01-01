import re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
RB = "https://api.radio-browser." + "info/m3u/stations/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    urls_atuais = set(l.strip() for l in f if l.strip().startswith("http"))

CANDIDATOS = [
    ("Radios Portugues (Global)", RB + "bylanguage/portuguese"),
    ("Radios Brasil", RB + "bycountry/brazil"),
    ("AlonDrilich Radios BR", GH + "AlonDrilich/radio-playlists/main/countries/br.m3u"),
    ("Junguler Radios BR", GH + "junguler/m3u-radio-music-playlists/main/---county---/Brazil.m3u"),
    ("IPTV-BR 2026", GH + "eduardomartins1/iptv-br/main/iptv.m3u"),
    ("Canais-BR", GH + "pedro-hs/iptv-brasil/main/brasil.m3u"),
    ("Tuga-TV", GH + "ricardosilva86/iptv-pt/main/pt.m3u"),
    ("Freetv-PT", GH + "iptv-restream/iptv-pt/main/pt.m3u"),
    ("Radios Portuguesas (Tag)", RB + "bytag/portuguese"),
    ("Radios Portugal (Tag)", RB + "bytag/portugal"),
    ("Radios Fado", RB + "bytag/fado"),
    ("Radios Emigrantes", RB + "bytag/lusofonia"),
]

for nome, url in CANDIDATOS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        linhas = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore").splitlines()
        urls_lista = set(l.strip() for l in linhas if l.strip().startswith("http"))
        novos = len(urls_lista - urls_atuais)
        if novos > 0:
            print(f"VENCEDOR | {nome:<26} | Novos: {novos:<5} (de {len(urls_lista)})")
    except Exception:
        pass
