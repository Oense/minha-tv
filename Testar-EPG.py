import gzip, io, lzma, re, urllib.request

# Lê todos os tvg-id reais da tua lista atual
with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    ids_lista = set(re.findall(r'tvg-id="([^"]+)"', f.read(), re.I))

# Cola aqui todos os links que queres testar
CANDIDATOS = [
    ("M3UPT", "https://githubusercontent.com"),
    ("TDT Spain", "https://tdtchannels.com"),
    ("PlutoTV i.mjh", "https://mjh.nz"),
    ("Samsung i.mjh", "https://mjh.nz"),
    ("Plex i.mjh", "https://mjh.nz"),
    ("DistroTV i.mjh", "https://mjh.nz"),
    ("Xumo i.mjh", "https://mjh.nz"),
    ("PLUTO1", "https://epgshare01.online"),
    ("DISTROTV1", "https://epgshare01.online"),
    ("RAKUTEN1", "https://epgshare01.online"),
    ("PLEX1", "https://epgshare01.online"),
    ("LG1", "https://epgshare01.online"),
    ("UK1", "https://epgshare01.online"),
    ("US2", "https://epgshare01.online"),
    ("CA2", "https://epgshare01.online"),
    ("AU1", "https://epgshare01.online"),
    ("IT1", "https://epgshare01.online"),
    ("ES1", "https://epgshare01.online"),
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
        print(f"OK | {nome:<15} | Canais na tua lista: {iguais:<5} | Data mais recente: {ultima_data}")
    except Exception as e:
        print(f"ERRO | {nome:<15} | {e}")
