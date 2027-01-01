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

FONTES = [("PT", GH + "LITUATUI/M3UPT/main/M3U/M3UPT.m3u"), ("Portugal - Radios", GH + "AlonDrilich/radio-playlists/main/countries/pt.m3u"), ("Portugal - Radios", GH + "junguler/m3u-radio-music-playlists/main/---county---/Portugal.m3u"), ("Portugal - Radios", RB + "portugal"), ("Kids", IO + "categories/kids.m3u"), ("Movies", IO + "categories/movies.m3u"), ("Movies", IO + "categories/documentary.m3u"), ("Music", IO + "categories/music.m3u"), ("Sports", IO + "categories/sports.m3u"), ("Sports", IO + "categories/auto.m3u"), ("AUTO", IO + "categories/news.m3u"), ("AUTO", IO + "categories/entertainment.m3u"), ("AUTO", GH + "Free-TV/IPTV/master/playlist.m3u8"), ("AUTO", IO + "index.country.m3u"), ("AUTO", IO + "index.m3u"), ("Spain", TD + "lists/tv.m3u"), ("Spain", TD + "lists/tv_all.m3u"), ("📺 Rakuten TV", AP + "rakuten_es.m3u"), ("Italy", IO + "languages/ita.m3u"), ("📺 Rakuten TV", AP + "rakuten_it.m3u"), ("France", IO + "languages/fra.m3u"), ("📺 Rakuten TV", AP + "rakuten_fr.m3u"), ("AUTO", IO + "regions/eur.m3u"), ("Brazil", IO + "countries/br.m3u"), ("AUTO", IO + "regions/hispam.m3u"), ("AUTO", IO + "languages/spa.m3u"), ("Peru", IO + "countries/pe.m3u"), ("Chile", IO + "countries/cl.m3u"), ("United Kingdom", IO + "countries/uk.m3u"), ("📺 Rakuten TV", AP + "rakuten_uk.m3u"), ("United States", IO + "countries/us.m3u"), ("Canada", IO + "countries/ca.m3u"), ("Australia", IO + "countries/au.m3u"), ("New Zealand", IO + "countries/nz.m3u"), ("📺 Xumo", GH + "BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_playlist.m3u"), ("📺 Xumo", AP + "xumo.m3u"), ("📺 Roku", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/roku_all.m3u"), ("📺 Tubi", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/tubi_all.m3u"), ("📺 Pluto TV", GH + "BuddyChewChew/pluto/refs/heads/main/pluto_all.m3u"), ("📺 Pluto TV", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plutotv_all.m3u"), ("📺 Pluto TV", AP + "pluto_all.m3u"), ("📺 Samsung TV Plus", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/samsungtvplus_all.m3u"), ("📺 Samsung TV Plus", AP + "samsungtvplus_es.m3u"), ("📺 Samsung TV Plus", AP + "samsungtvplus_uk.m3u"), ("📺 Plex", GH + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plex_all.m3u"), ("📺 TCL", AP + "tcl.m3u"), ("📺 LG Channels", AP + "lg.m3u"), ("📺 Vizio", AP + "vizio.m3u"), ("📺 Xiaomi TV+", AP + "xiaomi.m3u"), ("📺 DistroTV", AP + "distro.m3u"), ("📺 Redbox", AP + "redbox.m3u"), ("📺 LocalNow", AP + "localnow.m3u"), ("🌍 Webcams", IO + "categories/travel.m3u"), ("🌍 Webcams", IO + "categories/outdoor.m3u")]

PAISES = {"pt": "Portugal - TV", "es": "Spain", "fr": "France", "it": "Italy", "de": "Germany", "uk": "United Kingdom", "gb": "United Kingdom", "us": "United States", "br": "Brazil", "ca": "Canada", "au": "Australia", "nz": "New Zealand", "mx": "Mexico", "ar": "Argentina", "cl": "Chile", "co": "Colombia", "pe": "Peru", "ve": "Venezuela", "uy": "Uruguay", "py": "Paraguay", "bo": "Bolivia", "ec": "Ecuador", "cr": "Costa Rica", "pa": "Panama", "do": "Dominican Republic", "cu": "Cuba", "gt": "Guatemala", "hn": "Honduras", "sv": "El Salvador", "ni": "Nicaragua", "pr": "Puerto Rico", "nl": "Netherlands", "be": "Belgium", "ch": "Switzerland", "at": "Austria", "pl": "Poland", "ro": "Romania", "gr": "Greece", "tr": "Turkey", "ru": "Russia", "ua": "Ukraine", "se": "Sweden", "no": "Norway", "dk": "Denmark", "fi": "Finland", "ie": "Ireland", "cz": "Czech Republic", "hu": "Hungary", "bg": "Bulgaria", "hr": "Croatia", "rs": "Serbia", "sk": "Slovakia", "si": "Slovenia", "al": "Albania", "ad": "Andorra", "af": "Afghanistan", "dz": "Algeria", "ao": "Angola", "mz": "Mozambique", "cv": "Cabo Verde", "jp": "Japan", "kr": "South Korea", "cn": "China", "in": "India", "sg": "Singapore", "za": "South Africa", "eg": "Egypt", "ma": "Morocco", "ae": "United Arab Emirates", "sa": "Saudi Arabia", "il": "Israel"}
TEMAS = {"Kids", "Movies", "Music", "Sports", "🌍 Webcams"}
DRM = ["sport tv", "eleven", "dazn", "btv", "benfica tv", "sporting tv", "porto canal", "tvi ficção", "tvi reality", "cnn portugal", "sic notícias", "sic radical", "sic mulher", "sic caras", "sic k", "globo", "axn", "fox", "star channel", "syfy", "amc", "hollywood", "cinemundo", "tvcine", "discovery", "national geographic", "nat geo", "odisseia", "história", "history", "disney", "cartoon", "nickelodeon", "panda", "biggs", "eurosport", "canal 11", "cmtv", "now"]
ORD_PT = {"Portugal - TV": 0, "Portugal - Radios": 1, "Portugal - Beachcam": 2, "Portugal - DRM test": 3, "Portugal": 4}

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
            if tag == "PT":
                ep = bool(re.search(r'\b([st]\d+\s*e\d+|ep\.?\s*\d+|epis[oó]dio\s*\d+)\b', nc)) or any(k in go.lower() for k in ["programas", "séries", "series", "vod", "filme", "filmes"])
                if "drm test" in go.lower() or "fallback" in go.lower(): grp = "Portugal - TV" if "rai news 24" in nc else "Portugal - DRM test"
                elif any(x in nc for x in DRM) or "rai news 24" in nc: grp = "Portugal - DRM test"
                elif "rádio" in go.lower() or "radio" in go.lower() or 'radio="true"' in l.lower(): grp = "Portugal - Radios"; nomes_radio_pt.add(re.sub(r'[^a-z0-9]', '', nc))
                elif "beachcam" in go.lower(): grp = "Portugal - Beachcam"
                else: grp = "Portugal" if ep else "Portugal - TV"
            elif tag == "Portugal - Radios":
                if re.sub(r'[^a-z0-9]', '', nc) in nomes_radio_pt: continue
                grp = "Portugal - Radios"
            elif tag.startswith("📺") or tag in TEMAS: grp = tag
            elif tag == "AUTO":
                mc = re.search(r'tvg-country="([^"]*)"', l, re.I)
                cod = mc.group(1).split(";")[0].strip().lower() if mc else ""
                if cod in PAISES: grp = PAISES[cod]
                elif go and go.lower() not in ("undefined", "general", "other", "misc", "auto"): grp = "Portugal - TV" if go.split(";")[0].strip().lower() == "portugal" else go.split(";")[0].strip()
                else: grp = "International"
            else: grp = tag
            l_nova = re.sub(r'group-title="[^"]*"', f'group-title="{grp}"', l, count=1) if mg else (l.replace("#EXTINF:", f'#EXTINF:-1 group-title="{grp}" ', 1) if l.startswith("#EXTINF:") else l)
            canais.append((grp, nc, l_nova, extras, s_url))
        i += 1

def chave_ordem(item):
    grp = item[0]
    if grp in ORD_PT: return (0, ORD_PT[grp])
    if grp.startswith("📺"): return (2, grp.lower())
    if grp in TEMAS: return (3, grp.lower())
    return (1, grp.lower())

canais.sort(key=chave_ordem)

with open("ListaCompletaFinal.m3u", "w", encoding="utf-8") as out:
    out.write('#EXTM3U url-tvg="' + ",".join(EPGS) + '"\n')
    for _, _, l_nova, extras, s_url in canais:
        out.write(l_nova + "\n")
        for ex in extras: out.write(ex + "\n")
        out.write(s_url + "\n")

print(f"Concluido! Total de canais gravados: {len(canais)}")
