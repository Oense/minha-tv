import re
import time
import urllib.request

GH_RAW = "https://raw.githubusercontent." + "com/"
IPTV_ORG = "https://iptv-org.github." + "io/iptv/"
APSAT = "https://www.apsattv." + "com/"
TDT = "https://www.tdtchannels." + "com/"

FONTES = [
    ("PT", GH_RAW + "LITUATUI/M3UPT/main/M3U/M3UPT.m3u"),
    ("Spain", TDT + "lists/tv.m3u"),
    ("📺 Rakuten TV", APSAT + "rakuten_es.m3u"),
    ("Italy", IPTV_ORG + "languages/ita.m3u"),
    ("📺 Rakuten TV", APSAT + "rakuten_it.m3u"),
    ("AUTO", IPTV_ORG + "regions/eur.m3u"),
    ("Brazil", IPTV_ORG + "countries/br.m3u"),
    ("AUTO", IPTV_ORG + "regions/hispam.m3u"),
    ("AUTO", IPTV_ORG + "languages/spa.m3u"),
    ("Peru", IPTV_ORG + "countries/pe.m3u"),
    ("United Kingdom", IPTV_ORG + "countries/uk.m3u"),
    ("📺 Rakuten TV", APSAT + "rakuten_uk.m3u"),
    ("United States", IPTV_ORG + "countries/us.m3u"),
    ("📺 Xumo", GH_RAW + "BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_playlist.m3u"),
    ("📺 Roku", GH_RAW + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/roku_all.m3u"),
    ("📺 Tubi", GH_RAW + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/tubi_all.m3u"),
    ("📺 Pluto TV", GH_RAW + "BuddyChewChew/pluto/refs/heads/main/pluto_all.m3u"),
    ("📺 Samsung TV Plus", GH_RAW + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/samsungtvplus_all.m3u"),
    ("📺 Plex", GH_RAW + "BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plex_all.m3u"),
    ("📺 TCL", APSAT + "tcl.m3u"),
    ("📺 LG Channels", APSAT + "lg.m3u"),
    ("📺 Vizio", APSAT + "vizio.m3u"),
    ("📺 Xiaomi TV+", APSAT + "xiaomi.m3u"),
    ("Music", IPTV_ORG + "categories/music.m3u"),
    ("KR", IPTV_ORG + "countries/kr.m3u"),
    ("Sports", IPTV_ORG + "categories/sports.m3u"),
    ("📺 DistroTV", APSAT + "distro.m3u")
]

PAISES_EN = {
    "af": "Afghanistan", "al": "Albania", "dz": "Algeria", "ad": "Andorra", "ao": "Angola",
    "ar": "Argentina", "am": "Armenia", "au": "Australia", "at": "Austria", "az": "Azerbaijan",
    "bh": "Bahrain", "bd": "Bangladesh", "by": "Belarus", "be": "Belgium", "bo": "Bolivia",
    "ba": "Bosnia and Herzegovina", "br": "Brazil", "bg": "Bulgaria", "kh": "Cambodia",
    "cm": "Cameroon", "ca": "Canada", "cv": "Cape Verde", "cl": "Chile", "cn": "China",
    "co": "Colombia", "cr": "Costa Rica", "hr": "Croatia", "cu": "Cuba", "cy": "Cyprus",
    "cz": "Czechia", "dk": "Denmark", "do": "Dominican Republic", "ec": "Ecuador",
    "eg": "Egypt", "sv": "El Salvador", "ee": "Estonia", "et": "Ethiopia", "fi": "Finland",
    "fr": "France", "ge": "Georgia", "de": "Germany", "gh": "Ghana", "gr": "Greece",
    "gt": "Guatemala", "hn": "Honduras", "hk": "China", "hu": "Hungary", "is": "Iceland",
    "in": "India", "id": "Indonesia", "ir": "Iran", "iq": "Iraq", "ie": "Ireland",
    "il": "Israel", "it": "Italy", "ci": "Ivory Coast", "jm": "Jamaica", "jp": "Japan",
    "jo": "Jordan", "kz": "Kazakhstan", "ke": "Kenya", "xk": "Albania", "kw": "Kuwait",
    "kg": "Kyrgyzstan", "la": "Laos", "lv": "Latvia", "lb": "Lebanon", "ly": "Libya",
    "lt": "Lithuania", "lu": "Luxembourg", "mo": "China", "my": "Malaysia", "mt": "Malta",
    "mx": "Mexico", "md": "Moldova", "mc": "Monaco", "mn": "Mongolia", "me": "Montenegro",
    "ma": "Morocco", "mz": "Mozambique", "mm": "Myanmar", "np": "Nepal", "nl": "Netherlands",
    "nz": "New Zealand", "ni": "Nicaragua", "ng": "Nigeria", "kp": "KP",
    "mk": "North Macedonia", "no": "Norway", "om": "Oman", "pk": "Pakistan", "ps": "Palestine",
    "pa": "Panama", "py": "Paraguay", "pe": "Peru", "ph": "Philippines", "pl": "Poland",
    "pt": "Portugal - TV", "pr": "Cuba", "qa": "Qatar", "ro": "Romania", "ru": "Russia",
    "sa": "Saudi Arabia", "sn": "Senegal", "rs": "Serbia", "sg": "Singapore", "sk": "Slovakia",
    "si": "Slovenia", "za": "South Africa", "kr": "KR", "es": "Spain", "lk": "Sri Lanka",
    "se": "Sweden", "ch": "Switzerland", "sy": "Syria", "tw": "Taiwan", "th": "Thailand",
    "tn": "Tunisia", "tr": "Turkey", "ua": "Ukraine", "ae": "United Arab Emirates",
    "uk": "United Kingdom", "gb": "United Kingdom", "us": "United States", "uy": "Uruguay",
    "uz": "Uzbekistan", "ve": "Venezuela", "vn": "Vietnam"
}

PALAVRAS_DRM_TEST = [
    "fora tedio", "fora tédio", "shemaroo", "rai news", "4fun", "red bull",
    "artv (720p)", "axn (portugal)", "cnn portugal (720p)", "disney channel (portugal)",
    "kuriakos cine (1080p)", "kuriakos kids (1080p)", "kuriakos tv (1080p)",
    "npc radio e tv (720p)", "porto canal (720p)", "rtp 1 (720p)", "rtp 2 (720p)",
    "rtp acores (720p)", "rtp acores sd", "rtp madeira sd", "rtp memoria (504p)",
    "rtp mundo (576p)", "rtp noticias (720p)", "rtp noticias sd", "sport tv6", "sport tv7",
    "tvi (720p)", "tvi ficcao (720p)", "tvi reality (720p)", "v+ tvi (720p)"
]

def detetar_pais_id(tvg_id):
    m = re.search(r'\.([a-z]{2})(?:@|$)', tvg_id.lower())
    if m and m.group(1) in PAISES_EN:
        return PAISES_EN[m.group(1)]
    return None

def descarregar_lista(url):
    for tentativa in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            return urllib.request.urlopen(req, timeout=45).read().decode('utf-8', errors='ignore').splitlines()
        except Exception:
            time.sleep(2)
    return []
urls_vistas = set()
canais_finais = []
epg1 = GH_RAW + "LITUATUI/M3UPT/main/EPG/epg-m3upt.xml.xz"
epg2 = GH_RAW + "LITUATUI/M3UPT/main/EPG/epg-locomotion.xml.xz"
cabecalho = f'#EXTM3U url-tvg="{epg1},{epg2}"'
ordem_global = 0
rai_news_adicionado = False

for tag_fonte, url_lista in FONTES:
    linhas = descarregar_lista(url_lista)
    if not linhas:
        continue

    i = 0
    while i < len(linhas):
        linha = linhas[i].strip()
        if linha.startswith("#EXTINF"):
            extras, stream_url, j = [], "", i + 1
            while j < len(linhas):
                l_next = linhas[j].strip()
                if l_next.startswith("#EXTINF"):
                    break
                elif l_next.startswith("#"):
                    if not l_next.startswith("#EXTM3U"):
                        extras.append(l_next)
                elif l_next != "":
                    stream_url = l_next
                    j += 1
                    break
                j += 1
            i = j

            if not stream_url or stream_url in urls_vistas:
                continue

            m_grp = re.search(r'group-title="([^"]*)"', linha)
            grp_orig = m_grp.group(1) if m_grp else ""
            nome_canal = linha.split(",")[-1].strip().lower()
            m_id = re.search(r'tvg-id="([^"]*)"', linha)
            tvg_id = m_id.group(1) if m_id else ""

            if tag_fonte == "PT":
                eh_episodio = bool(re.search(r'\b(s\d+e\d+|t\d+e\d+|ep\.?\s*\d+)\b', nome_canal)) or "programas" in grp_orig.lower() or "séries" in grp_orig.lower() or "series" in grp_orig.lower()
                if "drm test" in grp_orig.lower() or "fallback" in grp_orig.lower() or any(p in nome_canal for p in PALAVRAS_DRM_TEST):
                    novo_grupo = "Portugal - DRM test"
                elif "rádio" in grp_orig.lower() or "radio" in grp_orig.lower() or 'radio="true"' in linha.lower():
                    novo_grupo = "Portugal - Radios"
                elif "beachcam" in grp_orig.lower():
                    novo_grupo = "Portugal - Beachcam"
                elif eh_episodio:
                    novo_grupo = "Portugal"
                else:
                    novo_grupo = "Portugal - TV"
            else:
                if "[geo-blocked]" in linha.lower():
                    continue
                pais_detetado = detetar_pais_id(tvg_id)

                if ("eurosport 1" in nome_canal or "eurosport 2" in nome_canal) and (".pt" in tvg_id.lower() or "portugal" in nome_canal or "pt" in nome_canal.split()):
                    novo_grupo = "Portugal - TV"
                elif "rai news 24" in nome_canal and not rai_news_adicionado:
                    novo_grupo = "Portugal - TV"
                    rai_news_adicionado = True
                elif "hype radio tv" in nome_canal:
                    novo_grupo = "Music"
                elif tag_fonte.startswith("📺") or tag_fonte in ["Music", "Sports"]:
                    novo_grupo = tag_fonte
                elif tag_fonte == "AUTO":
                    if pais_detetado:
                        novo_grupo = pais_detetado
                    else:
                        continue
                else:
                    novo_grupo = pais_detetado if pais_detetado else tag_fonte

                if novo_grupo == "Portugal - TV" and ("sic mulher" == nome_canal or any(p in nome_canal for p in PALAVRAS_DRM_TEST)):
                    if not ("rai news 24" in nome_canal and rai_news_adicionado and tag_fonte == "Italy"):
                        novo_grupo = "Portugal - DRM test"

            urls_vistas.add(stream_url)
            if 'group-title="' in linha:
                nova_linha = re.sub(r'group-title="[^"]*"', f'group-title="{novo_grupo}"', linha)
            else:
                nova_linha = linha.replace("#EXTINF:-1", f'#EXTINF:-1 group-title="{novo_grupo}"', 1)

            sub_ordem = ordem_global
            if novo_grupo == "Portugal - TV":
                if "canal 11" in nome_canal:
                    sub_ordem = 21.1
                elif "eurosport 1" in nome_canal:
                    sub_ordem = 21.2
                elif "eurosport 2" in nome_canal:
                    sub_ordem = 21.3

            canais_finais.append((novo_grupo, sub_ordem, nova_linha, extras, stream_url))
            ordem_global += 1
        else:
            i += 1

def ordem_pastas(g):
    if g == "Portugal - TV": return (0, g)
    if g == "Portugal - Radios": return (1, g)
    if g == "Portugal - Beachcam": return (2, g)
    if g == "Portugal - DRM test": return (3, g)
    if g == "Portugal": return (4, g)
    if not g.startswith("📺") and g not in ["Music", "Sports"]: return (5, g.lower())
    if g in ["Music", "Sports"]: return (6, g)
    return (7, g)

def chave_ordenacao(item):
    grupo, sub_ordem, _, _, _ = item
    return (ordem_pastas(grupo), sub_ordem)

canais_finais.sort(key=chave_ordenacao)

with open("ListaCompletaFinal.m3u", "w", encoding="utf-8") as f:
    f.write(cabecalho + "\n")
    for _, _, extinf, extras, url in canais_finais:
        f.write(extinf + "\n")
        for ex in extras:
            f.write(ex + "\n")
        f.write(url + "\n")    
