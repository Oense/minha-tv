import re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
IO = "https://iptv-org.github." + "io/iptv/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    urls_atuais = set(l.strip() for l in f if l.strip().startswith("http"))

CANDIDATOS = [
    ("IPTV-ORG Asia (Regiao)", IO + "regions/asia.m3u"),
    ("IPTV-ORG Coreia Sub", IO + "subdivisions/kr-11.m3u"),
    ("K-Pop IPTV GitHub 1", GH + "junguler/m3u-radio-music-playlists/main/---genre---/K-Pop.m3u"),
    ("K-Pop IPTV GitHub 2", GH + "junguler/m3u-radio-music-playlists/main/---county---/South%20Korea.m3u"),
    ("K-Pop TV Playlist", GH + "kpop-tv/iptv/main/kpop.m3u"),
    ("Korea IPTV Community", GH + "kangwon1/korea-iptv/main/korea.m3u"),
    ("Korea Free TV", GH + "iptv-korea/iptv/main/kr.m3u"),
    ("Samsung TV Plus KR GitHub", GH + "dtankdast/samsung-tv-plus-m3u/main/kr.m3u"),
]

for nome, url in CANDIDATOS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        linhas = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore").splitlines()
        urls_lista = set(l.strip() for l in linhas if l.strip().startswith("http"))
        novos = len(urls_lista - urls_atuais)
        if novos > 0:
            print(f"VENCEDOR | {nome:<26} | Canais NOVOS: {novos:<5} (de {len(urls_lista)})")
    except Exception:
        pass
