import re, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

PAISES_VPN = {
    "Switzerland", "Norway", "Netherlands", "Poland", "Romania",
    "Canada", "United States", "Mexico", "Japan", "Singapore"
}

with open("ListaCompletaFinal.m3u", encoding="utf-8") as f:
    linhas = f.read().splitlines()

canais = []
totais_pais = Counter()
for i, l in enumerate(linhas):
    if l.startswith("#EXTINF"):
        mg = re.search(r'group-title="([^"]*)"', l)
        grp = mg.group(1) if mg else ""
        if grp in PAISES_VPN:
            totais_pais[grp] += 1
            nome = l.rsplit(",", 1)[1].strip() if "," in l else "Sem nome"
            for j in range(i + 1, min(i + 5, len(linhas))):
                if linhas[j].strip() and not linhas[j].startswith("#"):
                    canais.append((grp, nome, linhas[j].strip()))
                    break

def verificar(item):
    grp, nome, url = item
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as r:
            if r.status == 200:
                return (grp, nome)
    except Exception:
        pass
    return None

with ThreadPoolExecutor(max_workers=50) as ex:
    ativos = [r for r in ex.map(verificar, canais) if r]

cont_ativos = Counter(g for g, _ in ativos)
print(f"=== RESUMO DOS 10 PAÍSES PROTONVPN ({len(ativos)} ONLINE de {len(canais)}) ===")
for p in sorted(PAISES_VPN):
    print(f"{p:<15} | Online: {cont_ativos[p]:<4} de {totais_pais[p]}")

print("\n=== LISTA DE CANAIS ATIVOS ===")
for grp, nome in sorted(ativos):
    print(f"[{grp}] {nome}")
