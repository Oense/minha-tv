import gzip, lzma, re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
TD = "https://www.tdtchannels." + "com/"
MJ = "https://i.mjh." + "nz/"
ES = "https://epgshare01." + "online/epgshare01/epg_ripper_"
OE = "https://" + ".".join(["www", "open-epg", "com"]) + "/files/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    ids_lista = set(re.findall(r'tvg-id="([^"]+)"', f.read(), re.I))

CANDIDATOS = [
    ("Xumo Buddy", GH + "BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_epg.xml.gz"),
    ("TDT Spain", TD + "epg/TV.xml.gz"),
    ("IT1", ES + "IT1.xml.gz"),
    ("ES1", ES + "ES1.xml.gz"),
    ("HU1", ES + "HU1.xml.gz"),
    ("OpenEPG PT", OE + "portugal.xml.gz"),
    ("OpenEPG ES", OE + "spain.xml.gz"),
    ("OpenEPG DE", OE + "germany.xml.gz"),
    ("OpenEPG PL", OE + "poland.xml.gz"),
    ("OpenEPG RO", OE + "romania.xml.gz"),
    ("OpenEPG IN", OE + "india.xml.gz"),
    ("OpenEPG AR", OE + "argentina.xml.gz"),
    ("OpenEPG TR", OE + "turkey.xml.gz"),
    ("OpenEPG IT", OE + "italy.xml.gz"),
    ("OpenEPG UK", OE + "unitedkingdom.xml.gz"),
    ("OpenEPG US", OE + "unitedstates.xml.gz"),
    ("OpenEPG FR", OE + "france.xml.gz"),
    ("M3UPT", GH + "LITUATUI/M3UPT/main/EPG/epg-m3upt.xml.xz"),
    ("PlutoTV i.mjh", MJ + "PlutoTV/all.xml.gz"),
    ("Plex i.mjh", MJ + "Plex/all.xml.gz"),
    ("Samsung i.mjh", MJ + "SamsungTVPlus/all.xml.gz"),
    # --- Novos países ProtonVPN ---
    ("CH1", ES + "CH1.xml.gz"),
    ("OpenEPG CH", OE + "switzerland.xml.gz"),
    ("NO1", ES + "NO1.xml.gz"),
    ("OpenEPG NO", OE + "norway.xml.gz"),
    ("NL1", ES + "NL1.xml.gz"),
    ("OpenEPG NL", OE + "netherlands.xml.gz"),
    ("CA2", ES + "CA2.xml.gz"),
    ("OpenEPG CA", OE + "canada.xml.gz"),
    ("MX1", ES + "MX1.xml.gz"),
    ("OpenEPG MX", OE + "mexico.xml.gz"),
    ("JP1", ES + "JP1.xml.gz"),
    ("OpenEPG JP", OE + "japan.xml.gz"),
    ("SG1", ES + "SG1.xml.gz"),
    ("OpenEPG SG", OE + "singapore.xml.gz"),
    ("PL1", ES + "PL1.xml.gz"),
    ("RO1", ES + "RO1.xml.gz"),
    ("US2", ES + "US2.xml.gz"),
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
        print(f"OK   | {nome:<15} | Canais: {iguais:<5} | Data: {ultima_data}")
    except Exception as e:
        print(f"ERRO | {nome:<15} | {e}")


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
