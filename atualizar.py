import os,re,urllib.request
from collections import Counter
GH="https://raw.githubusercontent."+"com/"
IO="https://iptv-org.github."+"io/iptv/"
AP="https://www.apsattv."+"com/"
TD="https://www.tdtchannels."+"com/"
RB="https://api.radio-browser."+"info/m3u/stations/bycountry/"
MJ="https://i.mjh."+"nz/"
ES="https://epgshare01."+"online/epgshare01/epg_ripper_"
OE="https://"+".".join(["www","open-epg","com"])+"/files/"
MEU_GH=GH+"Oense/minha-tv/main/"
FONTES=[("PT",GH+"LITUATUI/M3UPT/main/M3U/M3UPT.m3u"),("Portugal - Radios",GH+"AlonDrilich/radio-playlists/main/countries/pt.m3u"),("Portugal - Radios",GH+"junguler/m3u-radio-music-playlists/main/---county---/Portugal.m3u"),("Portugal - Radios",RB+"portugal"),("Kids",IO+"categories/kids.m3u"),("Movies",IO+"categories/movies.m3u"),("Movies",IO+"categories/documentary.m3u"),("Music",IO+"categories/music.m3u"),("Sports",IO+"categories/sports.m3u"),("Sports",IO+"categories/auto.m3u"),("AUTO",IO+"categories/news.m3u"),("AUTO",IO+"categories/entertainment.m3u"),("AUTO",GH+"Free-TV/IPTV/master/playlist.m3u8"),("AUTO",IO+"index.country.m3u"),("Spain",TD+"lists/tv.m3u"),("Spain",TD+"lists/tv_all.m3u"),("📺 Rakuten TV",AP+"rakuten_es.m3u"),("Italy",IO+"languages/ita.m3u"),("📺 Rakuten TV",AP+"rakuten_it.m3u"),("France",IO+"languages/fra.m3u"),("📺 Rakuten TV",AP+"rakuten_fr.m3u"),("AUTO",IO+"regions/eur.m3u"),("Brazil",IO+"countries/br.m3u"),("AUTO",IO+"regions/hispam.m3u"),("AUTO",IO+"languages/spa.m3u"),("Peru",IO+"countries/pe.m3u"),("Chile",IO+"countries/cl.m3u"),("United Kingdom",IO+"countries/uk.m3u"),("📺 Rakuten TV",AP+"rakuten_uk.m3u"),("United States",IO+"countries/us.m3u"),("Canada",IO+"countries/ca.m3u"),("Australia",IO+"countries/au.m3u"),("New Zealand",IO+"countries/nz.m3u"),("📺 Xumo",GH+"BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_playlist.m3u"),("📺 Roku",GH+"BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/roku_all.m3u"),("📺 Tubi",GH+"BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/tubi_all.m3u"),("📺 Pluto TV",GH+"BuddyChewChew/pluto/refs/heads/main/pluto_all.m3u"),("📺 Pluto TV",AP+"pluto_all.m3u"),("📺 Pluto TV",MJ+"PlutoTV/br.m3u8"),("📺 Pluto TV",MJ+"PlutoTV/es.m3u8"),("📺 Pluto TV",MJ+"PlutoTV/it.m3u8"),("📺 Pluto TV",MJ+"PlutoTV/fr.m3u8"),("📺 Pluto TV",MJ+"PlutoTV/de.m3u8"),("📺 Pluto TV",MJ+"PlutoTV/ca.m3u8"),("📺 Pluto TV",MJ+"PlutoTV/mx.m3u8"),("📺 Pluto TV",MJ+"PlutoTV/gb.m3u8"),("📺 Pluto TV",MJ+"PlutoTV/us.m3u8"),("📺 Samsung TV Plus",GH+"BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/samsungtvplus_all.m3u"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/br.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/es.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/it.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/fr.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/de.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/ca.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/mx.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/au.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/in.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/us.m3u8"),("📺 Samsung TV Plus",MJ+"SamsungTVPlus/gb.m3u8"),("📺 Samsung TV Plus",AP+"samsungtvplus_es.m3u"),("📺 Samsung TV Plus",AP+"samsungtvplus_uk.m3u"),("📺 Plex",GH+"BuddyChewChew/app-m3u-generator/refs/heads/main/playlists/plex_all.m3u"),("📺 Plex",MJ+"Plex/es.m3u8"),("📺 Plex",MJ+"Plex/it.m3u8"),("📺 Plex",MJ+"Plex/fr.m3u8"),("📺 Plex",MJ+"Plex/de.m3u8"),("📺 Plex",MJ+"Plex/ca.m3u8"),("📺 Plex",MJ+"Plex/au.m3u8"),("📺 Plex",MJ+"Plex/mx.m3u8"),("📺 Plex",MJ+"Plex/us.m3u8"),("📺 Plex",MJ+"Plex/gb.m3u8"),("📺 TCL",AP+"tcl.m3u"),("📺 LG Channels",AP+"lg.m3u"),("📺 Vizio",AP+"vizio.m3u"),("📺 Xiaomi TV+",AP+"xiaomi.m3u"),("📺 DistroTV",AP+"distro.m3u"),("📺 Redbox",AP+"redbox.m3u"),("🌍 Webcams",IO+"categories/travel.m3u"),("🌍 Webcams",IO+"categories/outdoor.m3u")]
PAISES={"af":"Afghanistan","al":"Albania","dz":"Algeria","ad":"Andorra","ao":"Angola","ar":"Argentina","am":"Armenia","au":"Australia","at":"Austria","az":"Azerbaijan","bh":"Bahrain","bd":"Bangladesh","by":"Belarus","be":"Belgium","bo":"Bolivia","ba":"Bosnia and Herzegovina","br":"Brazil","bg":"Bulgaria","kh":"Cambodia","cm":"Cameroon","ca":"Canada","cv":"Angola","cl":"Chile","cn":"China","co":"Colombia","cr":"Costa Rica","hr":"Croatia","cu":"Cuba","cy":"Cyprus","cz":"Czechia","dk":"Denmark","do":"Dominican Republic","ec":"Ecuador","eg":"Egypt","sv":"El Salvador","ee":"Estonia","et":"Ethiopia","fi":"Finland","fr":"France","ge":"Georgia","de":"Germany","gh":"Ghana","gr":"Greece","gt":"Guatemala","hn":"Honduras","hk":"China","hu":"Hungary","is":"Iceland","in":"India","id":"Indonesia","ir":"Iran","iq":"Iraq","ie":"Ireland","il":"Israel","it":"Italy","jm":"Jamaica","jp":"Japan","jo":"Jordan","kz":"Kazakhstan","ke":"Kenya","xk":"Albania","kw":"Kuwait","kg":"Kyrgyzstan","la":"Laos","lv":"Latvia","lb":"Lebanon","ly":"Libya","lt":"Lithuania","lu":"Luxembourg","mo":"China","my":"Malaysia","mt":"Malta","mx":"Mexico","md":"Moldova","mc":"Monaco","mn":"Mongolia","me":"Montenegro","ma":"Morocco","mz":"Mozambique","mm":"Myanmar","np":"Nepal","nl":"Netherlands","nz":"New Zealand","ni":"Nicaragua","ng":"Nigeria","kp":"Japan","mk":"North Macedonia","no":"Norway","om":"Oman","pk":"Pakistan","ps":"Palestine","pa":"Panama","py":"Paraguay","pe":"Peru","ph":"Philippines","pl":"Poland","pt":"Portugal - DRM test","pr":"Cuba","qa":"Qatar","ro":"Romania","ru":"Russia","sa":"Saudi Arabia","sn":"Senegal","rs":"Serbia","sg":"Singapore","sk":"Slovakia","si":"Slovenia","za":"South Africa","kr":"Japan","es":"Spain","lk":"Sri Lanka","se":"Sweden","ch":"Switzerland","sy":"Syria","tw":"Taiwan","th":"Thailand","tn":"Tunisia","tr":"Turkey","ua":"Ukraine","ae":"United Arab Emirates","uk":"United Kingdom","gb":"United Kingdom","us":"United States","uy":"Uruguay","uz":"Uzbekistan","ve":"Venezuela","vn":"Vietnam"}
NORM={"Cape Verde":"Angola","Cabo Verde":"Angola","Czech Republic":"Czechia","South Korea":"Japan","North Korea":"Japan","Puerto Rico":"Cuba","Kosovo":"Albania","Hong Kong":"China","Macao":"China","Portugal":"Portugal - DRM test"}
DRM=["fora tedio","fora tédio","shemaroo bollywood","4fun.tv","red bull tv"]
TEMAS=["Kids","Movies","Music","Sports"]
ESPELHOS_TOPO={"epg_xumo.xml.gz":GH+"BuddyChewChew/xumo-playlist-generator/refs/heads/main/playlists/xumo_epg.xml.gz","epg_tdt.xml.gz":TD+"epg/TV.xml.gz","epg_it1.xml.gz":ES+"IT1.xml.gz","epg_es1.xml.gz":ES+"ES1.xml.gz","epg_hu1.xml.gz":ES+"HU1.xml.gz","epg_pt.xml.gz":OE+"portugal.xml.gz","epg_es.xml.gz":OE+"spain.xml.gz","epg_de.xml.gz":OE+"germany.xml.gz","epg_pl.xml.gz":OE+"poland.xml.gz","epg_ro.xml.gz":OE+"romania.xml.gz","epg_in.xml.gz":OE+"india.xml.gz","epg_ar.xml.gz":OE+"argentina.xml.gz","epg_tr.xml.gz":OE+"turkey.xml.gz","epg_italy.xml.gz":OE+"italy.xml.gz","epg_unitedkingdom.xml.gz":OE+"unitedkingdom.xml.gz","epg_unitedstates.xml.gz":OE+"unitedstates.xml.gz","epg_france.xml.gz":OE+"france.xml.gz"}
ESPELHOS_GRANDES={"epg_pluto.xml.gz":MJ+"PlutoTV/all.xml.gz","epg_plex.xml.gz":MJ+"Plex/all.xml.gz","epg_samsung.xml.gz":MJ+"SamsungTVPlus/all.xml.gz"}
EPGS=[]
for dic in (ESPELHOS_TOPO,ESPELHOS_GRANDES):
    for ln,u_epg in dic.items():
        try:
            dados=urllib.request.urlopen(urllib.request.Request(u_epg,headers={'User-Agent':'Mozilla/5.0'}),timeout=35).read()
            if len(dados)>5000:open(ln,"wb").write(dados)
        except Exception:pass
        EPGS.append(MEU_GH+ln if (os.path.exists(ln) and os.path.getsize(ln)>5000) else u_epg)
    if dic is ESPELHOS_TOPO:EPGS.append(GH+"LITUATUI/M3UPT/main/EPG/epg-m3upt.xml.xz")


EPGS=[]

for dic in (ESPELHOS_TOPO,ESPELHOS_GRANDES):
    for ln,u_epg in dic.items():
        try:
            dados=urllib.request.urlopen(urllib.request.Request(u_epg,headers={'User-Agent':'Mozilla/5.0'}),timeout=35).read()
            if len(dados)>5000:open(ln,"wb").write(dados)
        except Exception:pass
        if os.path.exists(ln) and os.path.getsize(ln)>5000:EPGS.append(MEU_GH+ln)
    if dic is ESPELHOS_TOPO:EPGS.append(GH+"LITUATUI/M3UPT/main/EPG/epg-m3upt.xml.xz")
urls,urls_webcams,nomes_radio_pt,canais,ordem=set(),set(),set(),[],0
cab=f'#EXTM3U url-tvg="{",".join(EPGS)}"'
for tag,url in FONTES:
    try:linhas=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read().decode('utf-8',errors='ignore').splitlines()
    except Exception:continue
    i=0
    while i<len(linhas):
        l=linhas[i].strip()
        if l.startswith("#EXTINF"):
            ex,s_url,j=[],"",i+1
            while j<len(linhas):
                ln=linhas[j].strip()
                if ln.startswith("#EXTINF"):break
                elif ln.startswith("#") and not ln.startswith("#EXTM3U"):ex.append(ln)
                elif ln and not ln.startswith("#"):s_url=ln;break
                j+=1
            i=j
            if not s_url:continue
            if tag=="🌍 Webcams":
                if s_url in urls_webcams:continue
                urls_webcams.add(s_url)
            elif s_url in urls:continue
            mg=re.search(r'group-title="([^"]*)"',l)
            go=mg.group(1).strip() if mg else ""
            mt=re.search(r'tvg-id="([^"]*)"',l,re.I)
            tid=mt.group(1).strip().lower() if mt else ""
            nc=l.rsplit(",",1)[1].strip().lower() if "," in l else ""
            if tag=="PT":
                ep=bool(re.search(r'\b(t\d+\s*e\d+|ep\.?\s*\d+|epis[oó]dio\s*\d+)\b',nc)) or any(k in go.lower() for k in ["programas","séries","series"])
                if "drm test" in go.lower() or "fallback" in go.lower():grp="Portugal - TV" if "rai news 24" in nc else "Portugal - DRM test"
                elif any(x in nc for x in DRM) or "rai news 24" in nc:grp="Portugal - DRM test"
                elif "rádio" in go.lower() or "radio" in go.lower() or 'radio="true"' in l.lower():
                    grp="Portugal - Radios";nomes_radio_pt.add(re.sub(r'[^a-z0-9]','',nc))
                elif "beachcam" in go.lower():grp="Portugal - Beachcam"
                else:grp="Portugal" if ep else "Portugal - TV"
            elif tag=="Portugal - Radios":
                chave_r=re.sub(r'[^a-z0-9]','',nc)
                if not chave_r or chave_r in nomes_radio_pt:continue
                nomes_radio_pt.add(chave_r);grp="Portugal - Radios"
            else:
                if "[geo-blocked]" in l.lower():continue
                mp=re.search(r'\.([a-z]{2})(?:@|$)',tid)
                pd=PAISES[mp.group(1)] if mp and mp.group(1) in PAISES else None
                if ("eurosport 1" in nc or "eurosport 2" in nc) and (".pt" in tid or "portugal" in nc or "pt" in nc.split()):grp="Portugal - TV"
                elif "hype radio tv" in nc:grp="Music"
                elif tag=="🌍 Webcams":grp="🌍 Webcams"
                elif tag.startswith("📺") or tag in TEMAS:grp=tag
                elif tag=="AUTO":grp=pd or NORM.get(go) or (go if go in PAISES.values() else None)
                else:grp=pd or tag
            if not grp:continue
            if tag!="🌍 Webcams":urls.add(s_url)
            nl=re.sub(r'group-title="[^"]*"',f'group-title="{grp}"',l) if 'group-title="' in l else l.replace("#EXTINF:-1",f'#EXTINF:-1 group-title="{grp}"',1)
            so=21.1 if (grp=="Portugal - TV" and "canal 11" in nc) else (21.2 if (grp=="Portugal - TV" and "eurosport 1" in nc) else (21.3 if (grp=="Portugal - TV" and "eurosport 2" in nc) else ordem))
            canais.append((grp,so,nl,ex,s_url));ordem+=1
        else:i+=1
ORD_PT={"Portugal - TV":0,"Portugal - Radios":1,"Portugal - Beachcam":2,"Portugal - DRM test":3,"Portugal":4}
def ord_p(g):
    if g in ORD_PT:return (ORD_PT[g],g)
    if g in TEMAS:return (6,g)
    if g.startswith("📺"):return (7,g)
    if g=="🌍 Webcams":return (8,g)
    return (5,g.lower())
canais.sort(key=lambda item:(ord_p(item[0]),item[1]))
totais=Counter(g for g,_,_,_,_ in canais)
contadores=Counter()
with open("ListaCompletaFinal.m3u","w",encoding="utf-8") as out:
    out.write(cab+"\n")
    for g,_,ext,ex,u in canais:
        contadores[g]+=1
        if "," in ext:
            p1,p2=ext.rsplit(",",1)
            ext=f"{p1},{contadores[g]}/{totais[g]} - {p2.strip()}"
        out.write(ext+"\n")
        for x in ex:
            out.write(x+"\n")
        out.write(u+"\n")
