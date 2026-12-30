import re, urllib.request
from collections import Counter

GH = "https://raw.githubusercontent." + "com/"
IO = "https://iptv-org.github." + "io/iptv/"
AP = "https://www.apsattv." + "com/"
TD = "https://www.tdtchannels." + "com/"
RB = "https://api.radio-browser." + "info/m3u/stations/bycountry/"
MJ = "https://i.mjh." + "nz/"
ES = "https://epgshare01." + "online/epgshare01/epg_ripper_"
OE = "https://" + ".".join(["www", "open-epg", "com"]) + "/files/"
MEU_GH = GH + "Oense/minha-tv/main/"

FONTES = [
    ("PT", GH + "LITUATUI/M3UPT/main/M3U/M3UPT.m3u"),
    ("Portugal - Radios", GH + "AlonDrilich/radio-playlists/main/countries/pt.m3u"),
    ("Portugal - Radios", GH + "junguler/m3u-radio-music-playlists/main/---county---/Portugal.m3u"),
    ("Portugal - Radios", RB + "portugal"),
    ("Kids", IO + "categories/kids.m3u"),
    ("Movies", IO + "categories/movies.m3u"),
    ("Movies", IO + "categories/documentary.m3u"),
    ("Music", IO + "categories/music.m3u"),
    ("Sports", IO + "categories/sports.m3u"),
    ("Sports", IO + "categories/auto.m3u"),
    ("AUTO", GH + "Free-TV/IPTV/master/playlist.m3u8"),
    ("AUTO", IO + "index.country.m3u"),
    ("Spain", TD + "lists/tv.m3u"),
    ("📺 Rakuten TV", AP + "rakuten_es.m3u"),
    ("Italy", IO + "languages/ita.m3u"),
    ("📺 Rakuten TV", AP + "rakuten_it.m3u"),
    ("AUTO", IO + "regions/eur.m3u"),
    ("Brazil", IO + "countries/br.m3u"),
    ("AUTO", IO + "regions/hispam.m3u"),
    ("AUTO", IO + "languages/spa.m3u"),
    ("Peru", IO + "countries/pe.m3u"),
    ("United Kingdom", IO + "countries/uk.m3u"),
    ("📺 Rakuten TV", AP + "rakuten_uk.m3u"),
    ("United States", IO + "countries/us.m3u"),
    ("📺 Xumo", GH + "BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_playlist.m3u"),
    ("📺 Roku", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/roku_all.m3u"),
    ("📺 Tubi", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/tubi_all.m3u"),
    ("📺 Pluto TV", GH + "BuddyChewChew/pluto/refs/heads/main/pluto_all.m3u"),
    ("📺 Samsung TV Plus", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/samsungtvplus_all.m3u"),
    ("📺 Plex", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plex_all.m3u"),
    ("📺 TCL", AP + "tcl.m3u"), ("📺 LG Channels", AP + "lg.m3u"),
    ("📺 Vizio", AP + "vizio.m3u"), ("📺 Xiaomi TV+", AP + "xiaomi.m3u"),
    ("📺 DistroTV", AP + "distro.m3u"), ("📺 Redbox", AP + "redbox.m3u"),
    ("🌍 Webcams", IO + "categories/travel.m3u"),
    ("🌍 Webcams", IO + "categories/outdoor.m3u")
]

PAISES = {
    "af":"Afghanistan","al":"Albania","dz":"Algeria","ad":"Andorra","ao":"Angola","ar":"Argentina",
    "am":"Armenia","au":"Australia","at":"Austria","az":"Azerbaijan","bh":"Bahrain","bd":"Bangladesh",
    "by":"Belarus","be":"Belgium","bo":"Bolivia","ba":"Bosnia and Herzegovina","br":"Brazil","bg":"Bulgaria",
    "kh":"Cambodia","cm":"Cameroon","ca":"Canada","cv":"Angola","cl":"Chile","cn":"China","co":"Colombia",
    "cr":"Costa Rica","hr":"Croatia","cu":"Cuba","cy":"Cyprus","cz":"Czechia","dk":"Denmark",
    "do":"Dominican Republic","ec":"Ecuador","eg":"Egypt","sv":"El Salvador","ee":"Estonia","et":"Ethiopia",
    "fi":"Finland","fr":"France","ge":"Georgia","de":"Germany","gh":"Ghana","gr":"Greece","gt":"Guatemala",
    "hn":"Honduras","hk":"China","hu":"Hungary","is":"Iceland","in":"India","id":"Indonesia","ir":"Iran",
    "iq":"Iraq","ie":"Ireland","il":"Israel","it":"Italy","jm":"Jamaica","jp":"Japan","jo":"Jordan",
    "kz":"Kazakhstan","ke":"Kenya","xk":"Albania","kw":"Kuwait","kg":"Kyrgyzstan","la":"Laos","lv":"Latvia",
    "lb":"Lebanon","ly":"Libya","lt":"Lithuania","lu":"Luxembourg","mo":"China","my":"Malaysia","mt":"Malta",
    "mx":"Mexico","md":"Moldova","mc":"Monaco","mn":"Mongolia","me":"Montenegro","ma":"Morocco","mz":"Mozambique",
    "mm":"Myanmar","np":"Nepal","nl":"Netherlands","nz":"New Zealand","ni":"Nicaragua","ng":"Nigeria",
    "kp":"Japan","mk":"North Macedonia","no":"Norway","om":"Oman","pk":"Pakistan","ps":"Palestine","pa":"Panama",
    "py":"Paraguay","pe":"Peru","ph":"Philippines","pl":"Poland","pt":"Portugal - DRM test","pr":"Cuba",
    "qa":"Qatar","ro":"Romania","ru":"Russia","sa":"Saudi Arabia","sn":"Senegal","rs":"Serbia",
    "sg":"Singapore","sk":"Slovakia","si":"Slovenia","za":"South Africa","kr":"Japan","es":"Spain",
    "lk":"Sri Lanka","se":"Sweden","ch":"Switzerland","sy":"Syria","tw":"Taiwan","th":"Thailand",
    "tn":"Tunisia","tr":"Turkey","ua":"Ukraine","ae":"United Arab Emirates","uk":"United Kingdom",
    "gb":"United Kingdom","us":"United States","uy":"Uruguay","uz":"Uzbekistan","ve":"Venezuela","vn":"Vietnam"
}

NORM = {"Cape Verde":"Angola","Cabo Verde":"Angola","Czech Republic":"Czechia","South Korea":"Japan","North Korea":"Japan","Puerto Rico":"Cuba","Kosovo":"Albania","Hong Kong":"China","Macao":"China","Portugal":"Portugal - DRM test"}
DRM = ["fora tedio", "fora tédio", "shemaroo bollywood", "4fun.tv", "red bull tv"]
TEMAS = ["Kids", "Movies", "Music", "Sports"]

OPEN_EPGS = [
    "portugal.xml.gz", "spain.xml.gz", "italy.xml.gz",
    "unitedkingdom.xml.gz", "unitedstates.xml.gz", "france.xml.gz"
]

EPGS = [
    GH + "LITUATUI/M3UPT/main/EPG/epg-m3upt.xml.xz",
    TD + "epg/TV.xml.gz",
    MJ + "PlutoTV/all.xml.gz",
    MJ + "SamsungTVPlus/all.xml.gz",
    MJ + "Plex/all.xml.gz",
    ES + "RAKUTEN1.xml.gz"
]

for nome_ficheiro in OPEN_EPGS:
    local_name = "epg_" + nome_ficheiro
    try:
        req = urllib.request.Request(OE + nome_ficheiro, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r, open(local_name, "wb") as out_f:
            out_f.write(r.read())
    except Exception:
        pass
    EPGS.append(MEU_GH + local_name)

urls, urls_webcams, nomes_radio_pt, canais, ordem = set(), set(), set(), [], 0
cab = f'#EXTM3U url-tvg="{",".join(EPGS)}"'

for tag, url in FONTES:
    try:
        linhas = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read().decode('utf-8', errors='ignore').splitlines()
    except Exception:
        continue
    i = 0
    while i < len(linhas):
        l = linhas[i].strip()
        if l.startswith("#EXTINF"):
            ex, s_url, j = [], "", i + 1
            while j < len(linhas):
                ln = linhas[j].strip()
                if ln.startswith("#EXTINF"): break
                elif ln.startswith("#") and not ln.startswith("#EXTM3U"): ex.append(ln)
                elif ln: s_url = ln; j += 1; break
                j += 1
            i = j
            if not s_url: continue
            if tag == "🌍 Webcams":
                if s_url in urls_webcams: continue
                urls_webcams.add(s_url)
            else:
                if s_url in urls: continue
            mg = re.search(r'group-title="([^"]*)"', l)
            go = mg.group(1).strip() if mg else ""
            nc = l.split(",")[-1].strip().lower()
            mi = re.search(r'tvg-id="([^"]*)"', l)
            tid = mi.group(1).lower() if mi else ""
            if tag == "PT":
                ep = bool(re.search(r'\b(s\d+e\d+|t\d+e\d+|ep\.?\s*\d+)\b', nc)) or any(k in go.lower() for k in ["programas","séries","series"])
                if "drm test" in go.lower() or "fallback" in go.lower(): grp = "Portugal - TV" if "rai news 24" in nc else "Portugal - DRM test"
                elif any(x in nc for x in DRM) or "rai news 24" in nc: grp = "Portugal - DRM test"
                elif "rádio" in go.lower() or "radio" in go.lower() or 'radio="true"' in l.lower():
                    grp = "Portugal - Radios"
                    nomes_radio_pt.add(re.sub(r'[^a-z0-9]', '', nc))
                elif "beachcam" in go.lower(): grp = "Portugal - Beachcam"
                else: grp = "Portugal" if ep else "Portugal - TV"
            elif tag == "Portugal - Radios":
                chave_r = re.sub(r'[^a-z0-9]', '', nc)
                if not chave_r or chave_r in nomes_radio_pt: continue
                nomes_radio_pt.add(chave_r)
                grp = "Portugal - Radios"
            else:
                if "[geo-blocked]" in l.lower(): continue
                mp = re.search(r'\.([a-z]{2})(?:@|$)', tid)
                pd = PAISES[mp.group(1)] if mp and mp.group(1) in PAISES else None
                if ("eurosport 1" in nc or "eurosport 2" in nc) and (".pt" in tid or "portugal" in nc or "pt" in nc.split()): grp = "Portugal - TV"
                elif "hype radio tv" in nc: grp = "Music"
                elif tag == "🌍 Webcams": grp = "🌍 Webcams"
                elif tag.startswith("📺") or tag in TEMAS: grp = tag
                elif tag == "AUTO": grp = pd or NORM.get(go) or (go if go in PAISES.values() else None)
                else: grp = pd or tag
                if not grp: continue
            if tag != "🌍 Webcams":
                urls.add(s_url)
            nl = re.sub(r'group-title="[^"]*"', f'group-title="{grp}"', l) if 'group-title="' in l else l.replace("#EXTINF:-1", f'#EXTINF:-1 group-title="{grp}"', 1)
            so = 21.1 if (grp=="Portugal - TV" and "canal 11" in nc) else (21.2 if (grp=="Portugal - TV" and "eurosport 1" in nc) else (21.3 if (grp=="Portugal - TV" and "eurosport 2" in nc) else ordem))
            canais.append((grp, so, nl, ex, s_url)); ordem += 1
        else: i += 1

def ord_p(g):
    if g == "Portugal - TV": return (0, g)
    if g == "Portugal - Radios": return (1, g)
    if g == "Portugal - Beachcam": return (2, g)
    if g == "Portugal - DRM test": return (3, g)
    if g == "Portugal": return (4, g)
    if not g.startswith("📺") and g not in TEMAS and g != "🌍 Webcams": return (5, g.lower())
    if g in TEMAS: return (6, g)
    if g.startswith("📺"): return (7, g)
    return (8, g)

canais.sort(key=lambda x: (ord_p(x[0]), x[1]))

totais = Counter(g for g, _, _, _, _ in canais)
contadores = Counter()

with open("ListaCompletaFinal.m3u", "w", encoding="utf-8") as f:
with open("ListaCompletaFinal.m3u", "w", encoding="utf-8") as f:
    f.write(cab + "\n")
    for g, _, ext, ex, u in canais:
        contadores[g] += 1
        if "," in ext:
            head, name = ext.rsplit(",", 1)
            ext = f"{head},{contadores[g]}/{totais[g]} - {name.strip()}"
        f.write(ext + "\n" + "".join(x + "\n" for x in ex) + u + "\n")
