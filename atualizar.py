import os, re, urllib.request

MEU_GH = "https://raw.githubusercontent." + "com/Oense/minha-tv/main/"
GH = "https://raw.githubusercontent." + "com/"
IO = "https://iptv-org.github." + "io/iptv/"
TD = "https://www.tdtchannels." + "com/"
AP = "https://www.apsattv." + "com/"
MJ = "https://i.mjh." + "nz/"
ES = "https://epgshare01." + "online/epgshare01/epg_ripper_"
OE = "https://" + ".".join(["www", "open-epg", "com"]) + "/files/"
RB = "https://api.radio-browser." + "info/m3u/stations/bycountry/"

ESPELHOS_TOPO = {"epg_xumo.xml.gz": GH + "BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_epg.xml.gz", "epg_tdt.xml.gz": TD + "epg/TV.xml.gz", "epg_it1.xml.gz": ES + "IT1.xml.gz", "epg_es1.xml.gz": ES + "ES1.xml.gz", "epg_hu1.xml.gz": ES + "HU1.xml.gz", "epg_pt.xml.gz": OE + "portugal.xml.gz", "epg_es.xml.gz": OE + "spain.xml.gz", "epg_de.xml.gz": OE + "germany.xml.gz", "epg_pl.xml.gz": OE + "poland.xml.gz", "epg_ro.xml.gz": OE + "romania.xml.gz", "epg_in.xml.gz": OE + "india.xml.gz", "epg_ar.xml.gz": OE + "argentina.xml.gz", "epg_tr.xml.gz": OE + "turkey.xml.gz", "epg_italy.xml.gz": OE + "italy.xml.gz", "epg_unitedkingdom.xml.gz": OE + "unitedkingdom.xml.gz", "epg_unitedstates.xml.gz": OE + "unitedstates.xml.gz", "epg_france.xml.gz": OE + "france.xml.gz"}
ESPELHOS_GRANDES = {"epg_pluto.xml.gz": MJ + "PlutoTV/all.xml.gz", "epg_plex.xml.gz": MJ + "Plex/all.xml.gz", "epg_samsung.xml.gz": MJ + "SamsungTVPlus/all.xml.gz"}

EPGS = []
for dic in (ESPELHOS_TOPO, ESPELHOS_GRANDES):
    for ln, u_epg in dic.items():
        try:
            dados = urllib.request.urlopen(urllib.request.Request(u_epg, headers={"User-Agent": "Mozilla/5.0"}), timeout=35).read()
            if len(dados) > 5000: open(ln, "wb").write(dados)
        except Exception: pass
        EPGS.append(MEU_GH + ln if (os.path.exists(ln) and os.path.getsize(ln) > 5000) else u_epg)
    if dic is ESPELHOS_TOPO: EPGS.append(GH + "LITUATUI/M3UPT/main/EPG/epg-m3upt.xml.xz")

FONTES = [
    ("PT", GH + "LITUATUI/M3UPT/main/M3U/M3UPT.m3u"),
    ("Portugal - Radios", GH + "AlonDrilich/radio-playlists/main/countries/pt.m3u"),
    ("Portugal - Radios", GH + "junguler/m3u-radio-music-playlists/main/---county---/Portugal.m3u"),
    ("Portugal - Radios", RB + "portugal"),
    ("Brazil", IO + "countries/br.m3u"),
    ("Angola", IO + "countries/ao.m3u"),
    ("Angola", IO + "countries/mz.m3u"),
    ("Angola", IO + "countries/cv.m3u"),
    ("Angola", IO + "countries/gw.m3u"),
    ("Angola", IO + "countries/st.m3u"),
    ("Angola", IO + "countries/tl.m3u"),
    ("Brazil", IO + "languages/por.m3u"),
    ("Spain", TD + "lists/tv.m3u"),
    ("Spain", TD + "lists/tv_all.m3u"),
    ("Spain", IO + "countries/es.m3u"),
    ("Argentina", IO + "countries/ar.m3u"),
    ("Chile", IO + "countries/cl.m3u"),
    ("Colombia", IO + "countries/co.m3u"),
    ("Mexico", IO + "countries/mx.m3u"),
    ("Peru", IO + "countries/pe.m3u"),
    ("AUTO", IO + "regions/hispam.m3u"),
    ("AUTO", IO + "languages/spa.m3u"),
    ("Italy", IO + "countries/it.m3u"),
    ("Italy", IO + "languages/ita.m3u"),
    ("France", IO + "countries/fr.m3u"),
    ("France", IO + "languages/fra.m3u"),
    ("United States", IO + "countries/us.m3u"),
    ("United Kingdom", IO + "countries/uk.m3u"),
    ("Canada", IO + "countries/ca.m3u"),
    ("Australia", IO + "countries/au.m3u"),
    ("New Zealand", IO + "countries/nz.m3u"),
    ("Ireland", IO + "countries/ie.m3u"),
    ("KR", IO + "countries/kr.m3u"),
    ("Kids", IO + "categories/kids.m3u"),
    ("Movies", IO + "categories/movies.m3u"),
    ("Movies", IO + "categories/documentary.m3u"),
    ("Music", IO + "categories/music.m3u"),
    ("Sports", IO + "categories/sports.m3u"),
    ("Sports", IO + "categories/auto.m3u"),
    ("News", IO + "categories/news.m3u"),
    ("AUTO", GH + "Free-TV/IPTV/master/playlist.m3u8"),
    ("AUTO", IO + "index.country.m3u"),
    ("📺 Rakuten TV", AP + "rakuten_es.m3u"),
    ("📺 Rakuten TV", AP + "rakuten_it.m3u"),
    ("📺 Rakuten TV", AP + "rakuten_fr.m3u"),
    ("📺 Rakuten TV", AP + "rakuten_uk.m3u"),
    ("📺 Xumo", GH + "BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_playlist.m3u"),
    ("📺 Xumo", AP + "xumo.m3u"),
    ("📺 Roku", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/roku_all.m3u"),
    ("📺 Tubi", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/tubi_all.m3u"),
    ("📺 Pluto TV", GH + "BuddyChewChew/pluto/refs/heads/main/pluto_all.m3u"),
    ("📺 Pluto TV", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plutotv_all.m3u"),
    ("📺 Pluto TV", AP + "pluto_all.m3u"),
    ("📺 Samsung TV Plus", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/samsungtvplus_all.m3u"),
    ("📺 Samsung TV Plus", AP + "samsungtvplus_es.m3u"),
    ("📺 Samsung TV Plus", AP + "samsungtvplus_uk.m3u"),
    ("📺 Plex", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plex_all.m3u"),
    ("📺 TCL", AP + "tcl.m3u"),
    ("📺 LG Channels", AP + "lg.m3u"),
    ("📺 Vizio", AP + "vizio.m3u"),
    ("📺 Xiaomi TV+", AP + "xiaomi.m3u"),
    ("📺 DistroTV", AP + "distro.m3u"),
    ("📺 Redbox", AP + "redbox.m3u"),
    ("📺 LocalNow", AP + "localnow.m3u"),
    ("🌍 Webcams", IO + "categories/travel.m3u"),
    ("🌍 Webcams", IO + "categories/outdoor.m3u"),
]
BLOCOS = {
    "mz": ("Angola", "PT", 11), "cv": ("Angola", "PT", 11), "gw": ("Angola", "PT", 11), "st": ("Angola", "PT", 11), "tl": ("Angola", "PT", 11), "ao": ("Angola", "PT", 11),
    "br": ("Brazil", "PT", 10),
    "es": ("Spain", "ES", 20), "ar": ("Argentina", "ES", 21), "cl": ("Chile", "ES", 22), "co": ("Colombia", "ES", 23), "mx": ("Mexico", "ES", 24), "pe": ("Peru", "ES", 25), "ve": ("Venezuela", "ES", 26), "uy": ("Uruguay", "ES", 27), "ec": ("Ecuador", "ES", 28), "cr": ("Costa Rica", "ES", 29), "do": ("Dominican Republic", "ES", 30), "pa": ("Panama", "ES", 31), "py": ("Paraguay", "ES", 32), "bo": ("Bolivia", "ES", 33), "gt": ("Guatemala", "ES", 34), "hn": ("Honduras", "ES", 35), "sv": ("El Salvador", "ES", 36), "ni": ("Nicaragua", "ES", 37), "cu": ("Cuba", "ES", 38),
    "it": ("Italy", "IT", 40), "sm": ("San Marino", "IT", 41), "va": ("Vatican City", "IT", 42),
    "fr": ("France", "FR", 50), "be": ("Belgium", "FR", 51), "ch": ("Switzerland", "FR", 52),
    "us": ("United States", "US", 60), "pr": ("Puerto Rico", "US", 61), "gu": ("Guam", "US", 62), "vi": ("US Virgin Islands", "US", 63),
    "uk": ("United Kingdom", "UK", 70), "gb": ("United Kingdom", "UK", 71), "ca": ("Canada", "UK", 72), "nz": ("Australia", "UK", 73), "ie": ("Australia", "UK", 73), "au": ("Australia", "UK", 73), "za": ("South Africa", "UK", 76), "in": ("India", "UK", 77), "sg": ("Singapore", "UK", 78),
    "kr": ("KR", "KR", 90)
}
NOME_PARA_COD = {v[0].lower(): k for k, v in BLOCOS.items()}
LANG_PARA_SUF = {"por": "PT", "pt": "PT", "spa": "ES", "es": "ES", "ita": "IT", "it": "IT", "fra": "FR", "fre": "FR", "fr": "FR", "eng": "UK", "en": "UK", "kor": "KR", "ko": "KR"}
FUSAO_TEMAS = {"kids": "Kids", "animation": "Kids", "family": "Kids", "movies": "Movies", "comedy": "Movies", "series": "Movies", "classic": "Movies", "documentary": "Movies", "music": "Music", "sports": "Sports", "sport": "Sports", "auto": "Sports", "news": "News"}
ORD_PT = {"Movies - TV": 0, "Music - Radios": 1, "Sports - Beachcam": 2, "News - DRM test": 3, "Portugal": 4}
ORD_SUF = {"PT": 15, "ES": 39, "IT": 45, "FR": 55, "US": 65, "UK": 80, "KR": 95}
ORD_TEMA = {"Kids": 0, "Movies": 1, "Music": 2, "Sports": 3, "News": 4}

canais, urls, nomes_radio_pt = [], set(), set()

for tag, u_lista in FONTES:
    try:
        linhas = urllib.request.urlopen(urllib.request.Request(u_lista, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", errors="ignore").splitlines()
    except Exception: continue
    i = 0
    while i < len(linhas):
        l = linhas[i].strip()
        if l.startswith("#EXTINF"):
            s_url, extras = "", []
            j = i + 1
            while j < len(linhas):
                lj = linhas[j].strip()
                if not lj: j += 1; continue
                if lj.startswith("#EXTVLCOPT") or lj.startswith("#KODIPROP"): extras.append(lj); j += 1
                elif lj.startswith("#"): break
                else: s_url = lj; break
            i = j
            if not s_url or s_url in urls: continue
            urls.add(s_url)
            nc = l.rsplit(",", 1)[1].strip().lower() if "," in l else ""
            mg = re.search(r'group-title="([^"]*)"', l)
            go = mg.group(1).strip() if mg else ""
            g0 = go.split(";")[0].strip().lower() if go else ""
            mc = re.search(r'tvg-country="([^"]*)"', l, re.I)
            cod = mc.group(1).split(";")[0].strip().lower() if mc else ""
            ml = re.search(r'tvg-language="([^"]*)"', l, re.I)
            lng = ml.group(1).split(";")[0].strip().lower() if ml else ""

            if tag == "PT":
                ep = bool(re.search(r'\b([st]\d+\s*e\d+|ep\.?\s*\d+|epis[oó]dio\s*\d+)\b', nc)) or any(k in go.lower() for k in ["programas", "séries", "series", "vod", "filme", "filmes"])
                if "drm test" in go.lower() or "fallback" in go.lower(): grp = "Movies - TV" if "rai news 24" in nc else "News - DRM test"
                elif "rai news 24" in nc: grp = "News - DRM test"
                elif "rádio" in go.lower() or "radio" in go.lower() or 'radio="true"' in l.lower(): grp = "Music - Radios"; nomes_radio_pt.add(re.sub(r'[^a-z0-9]', '', nc))
                elif "beachcam" in go.lower(): grp = "Sports - Beachcam"
                else: grp = "Portugal" if ep else "Movies - TV"
            elif tag == "Portugal - Radios":
                if re.sub(r'[^a-z0-9]', '', nc) in nomes_radio_pt: continue
                grp = "Music - Radios"
            elif tag.startswith("📺") or tag == "🌍 Webcams":
                grp = tag
            else:
                if cod == "pt" or g0 == "portugal":
                    grp = "News - DRM test"
                else:
                    if not cod:
                        if tag.lower() in NOME_PARA_COD: cod = NOME_PARA_COD[tag.lower()]
                        elif g0 in NOME_PARA_COD: cod = NOME_PARA_COD[g0]
                    tema = FUSAO_TEMAS.get(tag.lower()) or FUSAO_TEMAS.get(g0)
                    suf = BLOCOS[cod][1] if cod in BLOCOS else LANG_PARA_SUF.get(lng)
                    if "kpop" in nc or "k-pop" in nc:
                        tema, suf = "Music", "KR"
                    if tema and suf:
                        grp = tema + " (" + suf + ")"
                    elif tema:
                        grp = tema
                    elif cod in BLOCOS:
                        grp = BLOCOS[cod][0]
                    else:
                        if "[offline]" in nc or "[not 24/7]" in nc: continue
                        grp = "TV"

            l_nova = re.sub(r'group-title="[^"]*"', 'group-title="' + grp + '"', l, count=1) if mg else (l.replace("#EXTINF:", '#EXTINF:-1 group-title="' + grp + '" ', 1) if l.startswith("#EXTINF:") else l)
            canais.append((grp, nc, l_nova, extras, s_url))
        i += 1

PAIS_PARA_ORD = {v[0]: v[2] for v in BLOCOS.values()}

def chave_ordem(item):
    grp = item[0]
    if grp in ORD_PT: return (0, ORD_PT[grp], "")
    if grp in PAIS_PARA_ORD: return (1, PAIS_PARA_ORD[grp], grp)
    m = re.match(r'^(Kids|Movies|Music|Sports|News) \((PT|ES|IT|FR|US|UK|KR)\)$', grp)
    if m: return (1, ORD_SUF[m.group(2)], str(ORD_TEMA[m.group(1)]))
    if grp == "TV": return (2, 0, "")
    if grp in ORD_TEMA: return (2, 1, str(ORD_TEMA[grp]))
    if grp.startswith("📺"): return (3, 0, grp.lower())
    return (4, 0, grp.lower())

canais.sort(key=chave_ordem)

pt_tv = [c for c in canais if c[0] == "Movies - TV"]
especiais = [c for c in pt_tv if any(k in c[1] for k in ["canal 11", "eurosport 1", "eurosport 2"])]
pt_tv_base = [c for c in pt_tv if c not in especiais]
idx_porto = next((i + 1 for i, c in enumerate(pt_tv_base) if "porto canal" in c[1]), len(pt_tv_base))
pt_tv_final = pt_tv_base[:idx_porto] + especiais + pt_tv_base[idx_porto:]

canais_finais = pt_tv_final + [c for c in canais if c[0] != "Movies - TV"]

with open("ListaCompletaFinal.m3u", "w", encoding="utf-8") as out:
    out.write('#EXTM3U url-tvg="' + ",".join(EPGS) + '"\n')
    for idx, (_, _, l_nova, extras, s_url) in enumerate(canais_finais, 1):
        if 'tvg-chno="' not in l_nova:
            l_nova = l_nova.replace("#EXTINF:-1", f'#EXTINF:-1 tvg-chno="{idx}"', 1)
        out.write(l_nova + "\n")
        for ex in extras: out.write(ex + "\n")
        out.write(s_url + "\n")
 + [c for c in canais if c[0] != "Movies - TV"]

with open("ListaCompletaFinal.m3u", "w", encoding="utf-8") as out:
    out.write('#EXTM3U url-tvg="' + ",".join(EPGS) + '"\n')
    for _, _, l_nova, extras, s_url in canais_finais:
        out.write(l_nova + "\n")
        for ex in extras: out.write(ex + "\n")
        out.write(s_url + "\n")
