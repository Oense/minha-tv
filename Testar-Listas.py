import re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
AP = "https://www.apsattv." + "com/"
IO = "https://iptv-org.github." + "io/iptv/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    urls_atuais = set(l.strip() for l in f if l.strip().startswith("http"))

CANDIDATOS = [
    ("APSATT Pluto All", AP + "pluto.m3u"),
    ("APSATT Samsung All", AP + "samsung.m3u"),
    ("APSATT Plex All", AP + "plex.m3u"),
    ("APSATT Xumo All", AP + "xumo.m3u"),
    ("APSATT Roku All", AP + "roku.m3u"),
    ("APSATT Tubi All", AP + "tubi.m3u"),
    ("APSATT Stirr", AP + "stirr.m3u"),
    ("APSATT LocalNow", AP + "localnow.m3u"),
    ("APSATT PBS", AP + "pbs.m3u"),
    ("APSATT Sportstribal", AP + "sportstribal.m3u"),
    ("Buddy Pluto All", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plutotv_all.m3u"),
    ("Buddy Stirr", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/stirr_all.m3u"),
    ("Buddy LocalNow", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/localnow_all.m3u"),
    ("Buddy DistroTV", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/distrotv_all.m3u"),
    ("IPTV-ORG All", IO + "index.m3u"),
    ("IPTV-ORG Category", IO + "index.category.m3u"),
    ("IPTV-ORG Language", IO + "index.language.m3u"),
    ("Freetv-br Portugal", GH + "victorhugolgr/iptv-brasil/main/portugal.m3u"),
    ("Freetv-br Brasil", GH + "victorhugolgr/iptv-brasil/main/brasil.m3u"),
    ("IPTV-Brasil", GH + "RamiresOliv/IPTV-Brasil/main/lista.m3u"),
    ("World-IPTV", GH + "jnk22/kodinerds-iptv/master/iptv/kodi/kodi_tv_main.m3u"),
    ("Samsung All GitHub", GH + "dtankdast/samsung-tv-plus-m3u/main/samsung_tv_plus.m3u"),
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
