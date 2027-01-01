
import gzip, re, urllib.request

AP = "https://www.apsattv." + "com/"
ES = "https://epgshare01." + "online/epgshare01/epg_ripper_"

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    ids_lista = set(re.findall(r'tvg-id="([^"]+)"', f.read(), re.I))

CANDIDATOS = [
    ("LOCALNOW1", ES + "LOCALNOW1.xml.gz"),
    ("US_LOCALS1", ES + "US_LOCALS1.xml.gz"),
    ("US_NEWS1", ES + "US_NEWS1.xml.gz"),
    ("GLOBAL1", ES + "GLOBAL1.xml.gz"),
    ("AP LocalNow", AP + "localnow.xml.gz"),
    ("AP Xumo", AP + "xumo.xml.gz"),
]

for nome, url in CANDIDATOS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        texto = gzip.decompress(urllib.request.urlopen(req, timeout=25).read()).decode("utf-8", errors="ignore")
        ids_epg = set(re.findall(r'<channel id="([^"]+)"', texto))
        iguais = len(ids_lista & ids_epg)
        datas = re.findall(r'start="(\d{8})', texto)
        ultima_data = max(datas) if datas else "Sem data"
        if iguais > 0:
            print(f"VENCEDOR | {nome:<15} | Canais: {iguais:<5} | Data: {ultima_data}")
    except Exception:
        pass
