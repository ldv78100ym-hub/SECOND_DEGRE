#!/usr/bin/env python3
# Suivi d'usage v4 : remplace les blocs de suivi v1/v2/v3 par la version v4 (datation des visites par poste et par document).
# Idempotent : les fichiers deja en v4 ne sont pas retouches.
import os

REPO_ID = 'r24'
DOCS = {"COURS/index.html": "h143", "COURS/partie1.html": "h144", "COURS/partie2.html": "h145", "COURS/partie3.html": "h146", "COURS/partie4.html": "h147", "COURS/partie5.html": "h148", "COURS/partie6.html": "h149", "DERIVATION_FONCTIONS_ETUDES.html": "h150", "QUADRATIQUE.html": "h151", "QUADRATIQUE_EXERCICES_GUIDES.html": "h152", "SECOND_DEGRE_EXERCICE_APPLICATION.html": "h153", "fonction_carree.html": "h154", "index.html": "h155", "index1.html": "h156", "index2.html": "h157", "index_jeux.html": "h158", "quest_1_canonical_to_developed.html": "h159", "quest_2_developed_to_canonical.html": "h160", "quest_3_equation_solving.html": "h161"}
MARK = b"/* Suivi d'usage anonyme"
V4SIG = b"invisible v4 (compteurs publics CountAPI"
TEMPLATE = b'<script>\n/* Suivi d\'usage anonyme et invisible v4 (compteurs publics CountAPI, aucune donnee personnelle, aucune inscription).\n   Incremente 15 compteurs d\'usage : document, depot et global, chacun sur 5 periodes (total, annee, mois, semaine ISO, jour).\n   Ajoute 6 compteurs de dispersion : un identifiant aleatoire LOCAL (localStorage, jamais transmis) range anonymement\n   dans 1 panier parmi 64 (total, annee, mois, jour) et, par document, le cumul et le jour du panier,\n   pour estimer le nombre de postes distincts et dater leurs visites par document, sans donnee personnelle.\n   v4 : 2 compteurs supplementaires par document et par panier (cumul, jour) pour dater les visites de chaque poste.\n   v3 : exclusion du poste de l\'auteur. Ouvrir une fois une page avec ?nocount (ou #nocount) installe un marqueur local\n   qui desactive le comptage pour ce navigateur ; ?recompte le reactive. Effet futur uniquement, par navigateur.\n   Page d\'analyse : STATISTIQUES_GITHUB.html a la racine de SEPT2026-JUIN2027. Rien ne s\'affiche sur la page. */\n(function(){\n  try{\n    var B="ymc7k2x9";\n    var q=(location.search+"#"+location.hash).toLowerCase();\n    var msg="";\n    if(q.indexOf("nocount")>-1){\n      try{localStorage.setItem(B+"_off","1")}catch(e2){}\n      msg="Comptage d\\xE9sactiv\\xE9 sur ce navigateur : vos futures visites ne compteront plus. R\\xE9activation : ?recompte.";\n    }else if(q.indexOf("recompte")>-1){\n      try{localStorage.removeItem(B+"_off")}catch(e2){}\n      msg="Comptage r\\xE9activ\\xE9 sur ce navigateur.";\n    }\n    if(msg){\n      try{\n        var nb=document.createElement("div");\n        nb.textContent=msg;\n        nb.setAttribute("style","position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:2147483647;background:#101632;color:#fff;padding:10px 16px;border-radius:10px;font:13px/1.45 system-ui,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.35);max-width:90vw;text-align:center");\n        (document.body||document.documentElement).appendChild(nb);\n        setTimeout(function(){if(nb.parentNode)nb.parentNode.removeChild(nb)},9000);\n      }catch(e2){}\n    }\n    var off=false;\n    try{off=localStorage.getItem(B+"_off")==="1"}catch(e2){}\n    if(off)return;\n    var IDS=["__DOC__","__REPO__","GLOBAL"];\n    var seen=B+"_v_"+IDS[0];\n    if(sessionStorage.getItem(seen))return;\n    sessionStorage.setItem(seen,"1");\n    var d=new Date();\n    var y=d.getFullYear(),m=String(d.getMonth()+1).padStart(2,"0"),j=String(d.getDate()).padStart(2,"0");\n    var t=new Date(Date.UTC(y,d.getMonth(),d.getDate()));\n    t.setUTCDate(t.getUTCDate()+4-(t.getUTCDay()||7));\n    var ys=new Date(Date.UTC(t.getUTCFullYear(),0,1));\n    var w=Math.ceil(((t-ys)/86400000+1)/7);\n    var P=["total",String(y),y+"-"+m,y+"-W"+String(w).padStart(2,"0"),y+"-"+m+"-"+j];\n    var U="https://countapi.mileshilliard.com/api/v1/hit/";\n    for(var a=0;a<3;a++)for(var b2=0;b2<5;b2++)\n      fetch(U+B+"_"+IDS[a]+"_"+P[b2]).catch(function(){});\n    try{\n      var L=window.localStorage;\n      var did=L.getItem(B+"_did");\n      if(!did){\n        var h=function(){try{var o=new Uint8Array(1);crypto.getRandomValues(o);return String("0"+o[0].toString(16)).slice(-2);}catch(e){return String("0"+Math.floor(Math.random()*256).toString(16)).slice(-2);}};\n        did=h()+h();\n        L.setItem(B+"_did",did);\n      }\n      var bk="D"+String(parseInt(did.slice(0,2),16)%64).padStart(2,"0");\n      fetch(U+B+"_"+bk).catch(function(){});\n      fetch(U+B+"_"+bk+"_"+y).catch(function(){});\n      fetch(U+B+"_"+bk+"_"+y+"-"+m).catch(function(){});\n      fetch(U+B+"_"+bk+"_"+y+"-"+m+"-"+j).catch(function(){});\n      fetch(U+B+"_"+IDS[0]+"_"+bk).catch(function(){});\n      fetch(U+B+"_"+IDS[0]+"_"+bk+"_"+y+"-"+m+"-"+j).catch(function(){});\n    }catch(e){}\n  }catch(e){}\n})();\n</script>\n'

patched = 0
for path, doc_id in sorted(DOCS.items()):
    if not os.path.exists(path):
        print(path, "ABSENT")
        continue
    data = open(path, "rb").read()
    if V4SIG in data:
        continue
    mi = data.find(MARK)
    if mi >= 0:
        start = data.rfind(b"<script>", 0, mi)
        end = data.find(b"</script>", mi)
        if start >= 0 and end >= 0:
            data = data[:start] + data[end+9:]
            if data[start:start+1] == b"\n":
                data = data[:start] + data[start+1:]
    snip = TEMPLATE.replace(b"__DOC__", doc_id.encode()).replace(b"__REPO__", REPO_ID.encode())
    low = data.lower()
    i = low.rfind(b"</body>")
    if i < 0:
        i = low.rfind(b"</html>")
        if i < 0:
            data = data + snip
        else:
            data = data[:i] + snip + data[i:]
    else:
        data = data[:i] + snip + data[i:]
    open(path, "wb").write(data)
    patched += 1
    print(path, "OK v4")
print("Total patches :", patched)
