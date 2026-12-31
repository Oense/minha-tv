import gzip, lzma, re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
ES = "https://epgshare01." + "online/epgshare01/epg_ripper_"
OE = "https://" + ".".join(["www", "open-epg", "com"]) + "/files/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    ids_lista = set(re.findall(r'tvg-id="([^"]+)"', f.read(), re.I))

CANDIDATOS = [
    ("US1", ES + "US1.xml.gz"),
    ("US_LOCALS1", ES + "US_LOCALS1.xml.gz"),
    ("US_SPORTS1", ES + "US_SPORTS1.xml.gz"),
    ("FANDUEL1", ES + "FANDUEL1.xml.gz"),
    ("DIRTV1", ES + "DIRTV1.xml.gz"),
    ("ROKU1", ES + "ROKU1.xml.gz"),
    ("ROKU2", ES + "ROKU2.xml.gz"),
    ("TUBI1", ES + "TUBI1.xml.gz"),
    ("TUBI2", ES + "TUBI2.xml.gz"),
    ("XUMO1", ES + "XUMO1.xml.gz"),
    ("Xumo Buddy", GH + "BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_epg.xml.gz"),
    ("Roku Buddy", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/roku_epg.xml.gz"),
    ("Tubi Buddy", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/tubi_epg.xml.gz"),
    ("Pluto Buddy", GH + "BuddyChewChew/pluto/refs/heads/main/pluto_epg.xml.gz"),
    ("Samsung Buddy", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/samsungtvplus_epg.xml.gz"),
    ("Plex Buddy", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plex_epg.xml.gz"),
    ("PT1", ES + "PT1.xml.gz"),
    ("BR1", ES + "BR1.xml.gz"),
    ("BR2", ES + "BR2.xml.gz"),
    ("MX1", ES + "MX1.xml.gz"),
    ("AR1", ES + "AR1.xml.gz"),
    ("CO1", ES + "CO1.xml.gz"),
    ("CL1", ES + "CL1.xml.gz"),
    ("PE1", ES + "PE1.xml.gz"),
    ("VE1", ES + "VE1.xml.gz"),
    ("EC1", ES + "EC1.xml.gz"),
    ("FR1", ES + "FR1.xml.gz"),
    ("DE1", ES + "DE1.xml.gz"),
    ("NL1", ES + "NL1.xml.gz"),
    ("BE1", ES + "BE1.xml.gz"),
    ("CH1", ES + "CH1.xml.gz"),
    ("AT1", ES + "AT1.xml.gz"),
    ("PL1", ES + "PL1.xml.gz"),
    ("SE1", ES + "SE1.xml.gz"),
    ("NO1", ES + "NO1.xml.gz"),
    ("DK1", ES + "DK1.xml.gz"),
    ("FI1", ES + "FI1.xml.gz"),
    ("GR1", ES + "GR1.xml.gz"),
    ("TR1", ES + "TR1.xml.gz"),
    ("OpenEPG PT", OE + "portugal.xml.gz"),
    ("OpenEPG ES", OE + "spain.xml.gz"),
    ("OpenEPG BR", OE + "brazil.xml.gz"),
    ("OpenEPG CA", OE + "canada.xml.gz"),
    ("OpenEPG AU", OE + "australia.xml.gz"),
    ("OpenEPG DE", OE + "germany.xml.gz"),
]

for nome, url in CANDIDATOS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        raw = urllib.request.urlopen(req, timeout=25).read()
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
            print(f"VENCEDOR | {nome:<15} | Canais: {iguais:<5} | Data: {ultima_data}")
    except Exception:
        pass
