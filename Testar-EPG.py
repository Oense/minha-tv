import gzip, lzma, re, urllib.request

GH = "https://raw.githubusercontent." + "com/"
IO = "https://iptv-org.github." + "io/"
TD = "https://www.tdtchannels." + "com/"
MJ = "https://i.mjh." + "nz/"
ES = "https://epgshare01." + "online/epgshare01/epg_ripper_"
OE = "https://" + ".".join(["www", "open-epg", "com"]) + "/files/"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    ids_lista = set(re.findall(r'tvg-id="([^"]+)"', f.read(), re.I))

CANDIDATOS = [
    ("OpenEPG AR", OE + "argentina.xml.gz"),
    ("OpenEPG AU", OE + "australia.xml.gz"),
    ("OpenEPG BR", OE + "brazil.xml.gz"),
    ("OpenEPG CA", OE + "canada.xml.gz"),
    ("OpenEPG MX", OE + "mexico.xml.gz"),
    ("OpenEPG CL", OE + "chile.xml.gz"),
    ("OpenEPG CO", OE + "colombia.xml.gz"),
    ("OpenEPG PE", OE + "peru.xml.gz"),
    ("OpenEPG NL", OE + "netherlands.xml.gz"),
    ("OpenEPG BE", OE + "belgium.xml.gz"),
    ("OpenEPG CH", OE + "switzerland.xml.gz"),
    ("OpenEPG PL", OE + "poland.xml.gz"),
    ("OpenEPG RO", OE + "romania.xml.gz"),
    ("OpenEPG GR", OE + "greece.xml.gz"),
    ("OpenEPG TR", OE + "turkey.xml.gz"),
    ("OpenEPG IN", OE + "india.xml.gz"),
    ("UK2", ES + "UK2.xml.gz"),
    ("CA1", ES + "CA1.xml.gz"),
    ("AU2", ES + "AU2.xml.gz"),
    ("NZ1", ES + "NZ1.xml.gz"),
    ("NZ2", ES + "NZ2.xml.gz"),
    ("IT2", ES + "IT2.xml.gz"),
    ("ES2", ES + "ES2.xml.gz"),
    ("FR2", ES + "FR2.xml.gz"),
    ("DE2", ES + "DE2.xml.gz"),
    ("PT2", ES + "PT2.xml.gz"),
    ("LATAM1", ES + "LATAM1.xml.gz"),
    ("MOVISTAR1", ES + "MOVISTAR1.xml.gz"),
    ("SKY1", ES + "SKY1.xml.gz"),
    ("DIRECTV1", ES + "DIRECTV1.xml.gz"),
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
