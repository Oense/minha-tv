import gzip, lzma, re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
TD = "https://www.tdtchannels." + "com/"
MJ = "https://i.mjh." + "nz/"
ES = "https://epgshare01." + "online/epgshare01/epg_ripper_"
OE = "https://" + ".".join(["www", "open-epg", "com"]) + "/files/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    ids_lista = set(re.findall(r'tvg-id="([^"]+)"', f.read(), re.I))

CANDIDATOS = [
    ("M3UPT", GH + "LITUATUI/M3UPT/main/EPG/epg-m3upt.xml.xz"),
    ("TDT Spain", TD + "epg/TV.xml.gz"),
    ("PlutoTV i.mjh", MJ + "PlutoTV/all.xml.gz"),
    ("Samsung i.mjh", MJ + "SamsungTVPlus/all.xml.gz"),
    ("Plex i.mjh", MJ + "Plex/all.xml.gz"),
    ("DistroTV i.mjh", MJ + "DistroTV/all.xml.gz"),
    ("Xumo i.mjh", MJ + "Xumo/all.xml.gz"),
    ("PLUTO1", ES + "PLUTO1.xml.gz"),
    ("DISTROTV1", ES + "DISTROTV1.xml.gz"),
    ("RAKUTEN1", ES + "RAKUTEN1.xml.gz"),
    ("PLEX1", ES + "PLEX1.xml.gz"),
    ("LG1", ES + "LG1.xml.gz"),
    ("UK1", ES + "UK1.xml.gz"),
    ("US2", ES + "US2.xml.gz"),
    ("CA2", ES + "CA2.xml.gz"),
    ("AU1", ES + "AU1.xml.gz"),
    ("IT1", ES + "IT1.xml.gz"),
    ("ES1", ES + "ES1.xml.gz"),
    ("OpenEPG IT", OE + "italy.xml.gz"),
    ("OpenEPG UK", OE + "unitedkingdom.xml.gz"),
    ("OpenEPG US", OE + "unitedstates.xml.gz"),
    ("OpenEPG FR", OE + "france.xml.gz"),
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
        print(f"OK | {nome:<15} | Canais na tua lista: {iguais:<5} | Data: {ultima_data}")
    except Exception as e:
        print(f"ERRO | {nome:<15} | {e}")
