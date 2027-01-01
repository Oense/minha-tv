import re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
IO = "https://iptv-org.github." + "io/iptv/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    urls_atuais = set(l.strip() for l in f if l.strip().startswith("http"))

CANDIDATOS = [
    ("IPTV-ORG Portugal", IO + "countries/pt.m3u"),
    ("IPTV-ORG Angola", IO + "countries/ao.m3u"),
    ("IPTV-ORG Mocambique", IO + "countries/mz.m3u"),
    ("IPTV-ORG Cabo Verde", IO + "countries/cv.m3u"),
    ("IPTV-ORG Macau", IO + "countries/mo.m3u"),
    ("IPTV-ORG Portugues", IO + "languages/por.m3u"),
    ("Free-TV Portugal", GH + "Free-TV/IPTV/master/playlists/playlist_portugal.m3u8"),
    ("Free-TV Brasil", GH + "Free-TV/IPTV/master/playlists/playlist_brazil.m3u8"),
    ("Tuga-IPTV", GH + "Bruno2109/IPTV-Portugal/main/iptv.m3u"),
    ("PT-Channels", GH + "marcio-bastos/iptv-portugal/main/portugal.m3u"),
    ("Lusofonia IPTV", GH + "jonatas-dias/iptv-lusofonia/main/lista.m3u"),
    ("BR-Channels", GH + "Helder-M/iptv-brasil/main/brasil.m3u"),
]

for nome, url in CANDIDATOS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        linhas = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore").splitlines()
        urls_lista = set(l.strip() for l in linhas if l.strip().startswith("http"))
        novos = len(urls_lista - urls_atuais)
        if novos > 0:
            print(f"VENCEDOR | {nome:<22} | Canais NOVOS: {novos:<5} (de {len(urls_lista)})")
    except Exception:
        pass
