
import gzip, lzma, re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
AP = "https://www.apsattv." + "com/"
SE = "https://xmltv." + "se/"
OV = "https://epg." + "ovh/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    ids_lista = set(re.findall(r'tvg-id="([^"]+)"', f.read(), re.I))

CANDIDATOS = [
    ("Roku Buddy XML", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/roku_epg.xml"),
    ("Tubi Buddy XML", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/tubi_epg.xml"),
    ("Samsung Buddy XML", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/samsungtvplus_epg.xml"),
    ("Plex Buddy XML", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plex_epg.xml"),
    ("Pluto Buddy XML", GH + "BuddyChewChew/pluto/refs/heads/main/pluto_epg.xml"),
    ("EPG.OVH", OV + "epg.xml.gz"),
    ("EPG.OVH FR", OV + "fr.xml.gz"),
    ("XMLTV.SE", SE + "se.xml.gz"),
    ("XMLTV.NO", SE + "no.xml.gz"),
    ("XMLTV.DK", SE + "dk.xml.gz"),
    ("XMLTV.FI", SE + "fi.xml.gz"),
    ("AP Rakuten All", AP + "rakuten.xml.gz"),
    ("AP Pluto All", AP + "pluto.xml.gz"),
    ("AP Samsung All", AP + "samsung.xml.gz"),
    ("AP Plex All", AP + "plex.xml.gz"),
    ("AP Xumo All", AP + "xumo.xml.gz"),
    ("AP Roku All", AP + "roku.xml.gz"),
    ("AP Tubi All", AP + "tubi.xml.gz"),
    ("Free-TV EPG", GH + "Free-TV/IPTV/master/epg.xml.gz"),
    ("M3UPT Alt", GH + "LITUATUI/M3UPT/main/EPG/epg-m3upt.xml.gz"),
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
            print(f"VENCEDOR | {nome:<18} | Canais: {iguais:<5} | Data: {ultima_data}")
    except Exception:
        pass
