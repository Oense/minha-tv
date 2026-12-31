import gzip, lzma, re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
AP = "https://www.apsattv." + "com/"
ES = "https://epgshare01." + "online/epgshare01/epg_ripper_"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    ids_lista = set(re.findall(r'tvg-id="([^"]+)"', f.read(), re.I))

CANDIDATOS = [
    ("Roku All Buddy", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/roku_all.xml.gz"),
    ("Tubi All Buddy", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/tubi_all.xml.gz"),
    ("Samsung All Buddy", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/samsungtvplus_all.xml.gz"),
    ("Plex All Buddy", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plex_all.xml.gz"),
    ("Pluto All Buddy", GH + "BuddyChewChew/pluto/refs/heads/main/pluto_all.xml.gz"),
    ("AP LG", AP + "lg.xml.gz"),
    ("AP TCL", AP + "tcl.xml.gz"),
    ("AP Vizio", AP + "vizio.xml.gz"),
    ("AP Xiaomi", AP + "xiaomi.xml.gz"),
    ("AP Distro", AP + "distro.xml.gz"),
    ("AP Rakuten ES", AP + "rakuten_es.xml.gz"),
    ("AP Rakuten UK", AP + "rakuten_uk.xml.gz"),
    ("AP Rakuten IT", AP + "rakuten_it.xml.gz"),
    ("AP Rakuten FR", AP + "rakuten_fr.xml.gz"),
    ("ALL_SOURCES1", ES + "ALL_SOURCES1.xml.gz"),
    ("SAMSUNG1", ES + "SAMSUNG1.xml.gz"),
    ("SAMSUNG2", ES + "SAMSUNG2.xml.gz"),
    ("PLUTOTV1", ES + "PLUTOTV1.xml.gz"),
    ("VIZIO1", ES + "VIZIO1.xml.gz"),
    ("TCL1", ES + "TCL1.xml.gz"),
    ("XIAOMI1", ES + "XIAOMI1.xml.gz"),
    ("REDBOX1", ES + "REDBOX1.xml.gz"),
    ("RO1", ES + "RO1.xml.gz"),
    ("BG1", ES + "BG1.xml.gz"),
    ("HR1", ES + "HR1.xml.gz"),
    ("RS1", ES + "RS1.xml.gz"),
    ("HU1", ES + "HU1.xml.gz"),
    ("CZ1", ES + "CZ1.xml.gz"),
    ("SK1", ES + "SK1.xml.gz"),
    ("UA1", ES + "UA1.xml.gz"),
    ("RU1", ES + "RU1.xml.gz"),
    ("IN1", ES + "IN1.xml.gz"),
    ("JP1", ES + "JP1.xml.gz"),
    ("KR1", ES + "KR1.xml.gz"),
    ("ZA1", ES + "ZA1.xml.gz"),
    ("AE1", ES + "AE1.xml.gz"),
]

for nome, url in CANDIDATOS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        raw = urllib.request.urlopen(req, timeout=30).read()
        if url.endswith(".gz"):
            texto = gzip.decompress(raw).decode("utf-8", errors="ignore")
        elif url.endswith(".xz"):
            texto = lzma.decompress(raw).decode("utf-8", errors="ignore")
        else:
            texto = raw.decode("utf-8", errors="ignore")
        
        ids_epg = set(re.findall(r'<channel id="([^"]+)"', texto))
        iguais = len(ids_lista & ids_epg)
        datas = re.findall(r'start="(\d{8})', texto)
        ultima_data = max(datas) if datas else "Sem data"
        if iguais > 0:
            print(f"VENCEDOR | {nome:<18} | Canais: {iguais:<5} | Data: {ultima_data}")
    except Exception:
        pass

