#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bandeau « Droits d'auteur » v1 - ajout idempotent sur tous les fichiers HTML du depot.

- Insere en bas de chaque page (avant </body>, sinon avant </html>, sinon a la fin)
  un bandeau complet : (c) 2026 Yann Merdy, contact yann.merdy@gmail.com,
  usage educatif libre, interdiction de toute commercialisation du code et du
  contenu, textes de loi (Code de la propriete intellectuelle).
- Les fichiers deja equipes d'un element « droits d'auteur » (marqueurs
  btnCopyright / showCopyright / « tous droits reserves ») recoivent AUSSI le
  bandeau complet (leur element d'origine est conserve) : ils sont listes dans
  RAPPORT_DROITS_AUTEUR.txt (racine du depot).
- Ne touche a rien d'autre (le snippet de suivi CountAPI est conserve tel quel).
- Idempotent : relancer ne change rien (marqueur DROITS_AUTEUR v1).
- Le bloc insere est en ASCII pur (entites HTML) : compatible tout encodage.
"""
import os
import datetime

MARK = "<!-- DROITS_AUTEUR"
SKIP = ["btncopyright", "showcopyright", "droits réserv", "droits r&eacute;serv"]
REPORT = "RAPPORT_DROITS_AUTEUR.txt"

BLOCK = '''<!-- DROITS_AUTEUR v1 : bandeau de droits d'auteur - ne pas supprimer (insertion automatique idempotente) -->
<style id="daStyle">
#daBand{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:.35em 1.1em;margin:0;padding:.6em 1em;background:#141a2e;color:#eef1fb;font-family:system-ui,"Segoe UI",Arial,sans-serif;font-size:13px;line-height:1.5;text-align:center;border-top:2px solid #2e3d6b}
#daBand *{box-sizing:border-box}
#daBand a{color:#a9c4ff;text-decoration:none}
#daBand a:hover{text-decoration:underline}
#daBand button{cursor:pointer;font:inherit;font-size:12.5px;color:#fff;background:#33479c;border:1px solid #6b83d9;border-radius:999px;padding:.3em 1em;margin:.15em 0}
#daBand button:hover{background:#4258b8}
#daModal{position:fixed;inset:0;z-index:2147483000;background:rgba(10,14,26,.6);display:flex;align-items:center;justify-content:center;padding:1em}
#daModal[hidden]{display:none}
#daCard{background:#fbfbf8;color:#181d31;max-width:660px;width:100%;max-height:84vh;overflow:auto;border-radius:12px;padding:1.3em 1.5em;font:14px/1.6 system-ui,"Segoe UI",Arial,sans-serif;box-shadow:0 14px 44px rgba(0,0,0,.4)}
#daCard h2{margin:0 0 .4em;font-size:1.15em}
#daCard h3{margin:1em 0 .3em;font-size:1em}
#daCard p,#daCard li{margin:.35em 0}
#daCard ul{margin:.3em 0;padding-left:1.25em}
#daCard .daClose{float:right;cursor:pointer;border:none;background:#e7e9f2;color:#181d31;border-radius:8px;padding:.28em .8em;font:inherit;font-size:.9em;margin:.1em .2em .6em 0}
#daCard .daClose:hover{background:#d9dcea}
#daCard .daLoi{font-size:.88em;color:#2c3247}
#daCard .daLoi li{margin:.45em 0}
</style>
<footer id="daBand">
 <span><strong>&copy; 2026 Yann Merdy</strong> &mdash; Tous droits r&eacute;serv&eacute;s</span>
 <span>Utilisation libre &agrave; des fins &eacute;ducatives uniquement &middot; toute commercialisation du code et du contenu, totale ou partielle, est interdite</span>
 <a href="mailto:yann.merdy@gmail.com">yann.merdy@gmail.com</a>
 <button type="button" id="daBtn">&copy; Droits d&#39;auteur &amp; textes de loi</button>
</footer>
<div id="daModal" hidden>
 <div id="daCard" role="dialog" aria-modal="true" aria-label="Droits d&#39;auteur et textes de loi">
  <button class="daClose" type="button" id="daClose">Fermer</button>
  <h2>&copy; 2026 Yann Merdy &mdash; Tous droits r&eacute;serv&eacute;s</h2>
  <p>Contact : <a href="mailto:yann.merdy@gmail.com">yann.merdy@gmail.com</a></p>
  <h3>Utilisation autoris&eacute;e</h3>
  <p>Seule l&#39;utilisation &agrave; des fins strictement &eacute;ducatives, p&eacute;dagogiques ou personnelles est autoris&eacute;e librement et gratuitement, dans le respect des licences de ce type (licence d&#39;usage non commercial avec attribution de l&#39;auteur, du type Creative Commons BY-NC).</p>
  <h3>Commercialisation interdite</h3>
  <p>Toute commercialisation, totale ou partielle, du code et du contenu, de quelque mani&egrave;re que ce soit (vente, location, abonnement, mon&eacute;tisation directe ou indirecte, incorporation dans un produit ou un service payant), est strictement interdite sans autorisation &eacute;crite pr&eacute;alable de l&#39;auteur : yann.merdy@gmail.com.</p>
  <h3>Textes de loi en vigueur (Code de la propri&eacute;t&eacute; intellectuelle fran&ccedil;ais)</h3>
  <ul class="daLoi">
   <li><strong>Article L.111-1</strong> : l&#39;auteur d&#39;une &oelig;uvre de l&#39;esprit jouit, du seul fait de sa cr&eacute;ation, d&#39;un droit de propri&eacute;t&eacute; incorporelle exclusif et opposable &agrave; tous.</li>
   <li><strong>Articles L.112-1 et L.112-2</strong> : les &oelig;uvres de l&#39;esprit sont prot&eacute;g&eacute;es, quel qu&#39;en soit le genre, la forme d&#39;expression, le m&eacute;rite ou la destination ; le code source est prot&eacute;g&eacute; au m&ecirc;me titre.</li>
   <li><strong>Article L.121-1</strong> : l&#39;auteur jouit perp&eacute;tuellement du droit au respect de son nom, de sa qualit&eacute; et de son &oelig;uvre (droit moral).</li>
   <li><strong>Article L.122-4</strong> : toute repr&eacute;sentation ou reproduction, int&eacute;grale ou partielle, faite sans le consentement de l&#39;auteur ou de ses ayants droit est illicite ; il en est de m&ecirc;me de la traduction, de l&#39;adaptation ou de la transformation, par un art ou un proc&eacute;d&eacute; quelconques.</li>
   <li><strong>Article L.123-1</strong> : les droits patrimoniaux durent soixante-dix ans apr&egrave;s le d&eacute;c&egrave;s de l&#39;auteur.</li>
   <li><strong>Articles L.335-2 et L.335-3</strong> : toute atteinte port&eacute;e aux droits d&#39;auteur constitue un d&eacute;lit de contrefa&ccedil;on, puni de trois ans d&#39;emprisonnement et de 300 000 euros d&#39;amende.</li>
  </ul>
 </div>
</div>
<script>
(function(){
 "use strict";
 var b=document.getElementById("daBtn"),m=document.getElementById("daModal"),c=document.getElementById("daClose");
 if(!b||!m||!c){return;}
 function open(e){if(e){e.preventDefault();}m.hidden=false;}
 function close(){m.hidden=true;}
 b.addEventListener("click",open);
 c.addEventListener("click",function(e){e.preventDefault();close();});
 m.addEventListener("click",function(e){if(e.target===m){close();}});
 document.addEventListener("keydown",function(e){if(e.key==="Escape"){close();}});
})();
</script>
<!-- /DROITS_AUTEUR -->'''


def process(path):
    """Traite un fichier HTML. Retourne (statut, equip, detail)."""
    try:
        with open(path, "r", encoding="utf-8", errors="surrogateescape") as f:
            src = f.read()
    except OSError as e:
        return ("erreur", False, str(e))
    if MARK in src:
        return ("deja", False, None)
    low = src.lower()
    equip = any(m in low for m in SKIP)
    i = low.rfind("</body>")
    if i >= 0:
        new = src[:i] + BLOCK + "\n" + src[i:]
    else:
        i = low.rfind("</html>")
        if i >= 0:
            new = src[:i] + BLOCK + "\n" + src[i:]
        else:
            new = src.rstrip() + "\n" + BLOCK + "\n"
    try:
        with open(path, "w", encoding="utf-8", errors="surrogateescape", newline="") as f:
            f.write(new)
    except OSError as e:
        return ("erreur", equip, str(e))
    return ("modif", equip, None)


def main():
    if not os.path.isdir(".git"):
        print("AVERTISSEMENT : .git absent, execution quand meme.")
    compteur = {"modif": 0, "deja": 0, "erreur": 0}
    modifies, equipes, erreurs = [], [], []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules", "__pycache__")]
        for name in sorted(files):
            if not name.lower().endswith((".html", ".htm")):
                continue
            p = os.path.join(root, name)
            if p.startswith(".\\"):
                p = p[2:]
            p = p.replace("\\", "/")
            if p.startswith("./"):
                p = p[2:]
            statut, equip, detail = process(p)
            compteur[statut] = compteur.get(statut, 0) + 1
            if statut == "modif":
                modifies.append(p)
                if equip:
                    equipes.append(p)
            elif statut == "erreur":
                erreurs.append(p + " (" + (detail or "?") + ")")
    # Rapport : contenu VOLONTAIREMENT sans horodatage (stable quand rien ne
    # change -> aucun commit quotidien inutile ; l'heure reste dans les logs).
    # EXCEPTION (battement de coeur) : dans le depot principal, seul a contenir
    # STATISTIQUES_GITHUB.html, la date du passage est inscrite -> 1 commit/jour
    # qui prouve que la verification quotidienne a bien eu lieu.
    lignes = []
    lignes.append("RAPPORT DROITS D'AUTEUR v1")
    if os.path.exists("STATISTIQUES_GITHUB.html"):
        lignes.append("Dernier passage quotidien : " + datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d") + " (horodatage de controle, depot principal)")
    lignes.append("Bandeau (c) 2026 Yann Merdy : usage educatif libre, commercialisation du code")
    lignes.append("et du contenu interdite, textes de loi (CPI). Insertion automatique idempotente.")
    lignes.append("")
    lignes.append("Fichiers modifies cette execution : " + str(len(modifies)))
    for p in modifies:
        lignes.append("  + " + p)
    lignes.append("")
    lignes.append("Fichiers deja traites (marqueur present, rien a faire) : " + str(compteur["deja"]))
    lignes.append("")
    lignes.append("Fichiers deja equipes d'un element droits d'auteur, completes par le")
    lignes.append("bandeau complet (element d'origine conserve) : " + str(len(equipes)))
    for p in equipes:
        lignes.append("  ? " + p)
    lignes.append("")
    lignes.append("Erreurs : " + str(len(erreurs)))
    for p in erreurs:
        lignes.append("  ! " + p)
    os.makedirs(os.path.dirname(REPORT), exist_ok=True) if os.path.dirname(REPORT) else None
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lignes) + "\n")
    print("\n".join(lignes))


if __name__ == "__main__":
    main()
