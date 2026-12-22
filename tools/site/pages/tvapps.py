"""Product pages: Hub, Shortcuts, Screen Test, Cleaner, Prayer Clock, and their policy, support and guide pages."""
import re
import core as C
from core import *
P={"/products/secreto-hub/":"hub","/products/secreto-tv-shortcuts/":"shortcuts","/products/secreto-tv-screen-test/":"screentest","/products/secreto-tv-cleaner/":"cleaner","/products/secreto-prayer-clock/":"prayer","/products/secreto-prayer-clock/screensaver/":"screensaver","/products/secreto-prayer-clock/privacy/":"policy","/products/secreto-tv-screen-test/privacy/":"policy","/products/secreto-tv-shortcuts/privacy/":"policy","/products/secreto-tv-screen-test/support/":"appsupport"}
MAIL="support@secretotools.com"
def paths(): return list(P)
def render(p): return globals()[P[p]](p)
def split(h,inner,lead="",id=""): return f'<div class="split"><div><h2 class="title">{h}</h2>{f"<p class=para>{lead}</p>" if lead else ""}</div>{inner}</div>'
def three(items): return '<ul class="three">'+"".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t,p in items)+"</ul>"
def flow(items): return '<ol class="flow">'+"".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t,p in items)+"</ol>"
def mail(subject,label): return f'<a class="btn" href="mailto:{MAIL}{"?subject="+subject if subject else ""}">{label}</a>'
def privacy_link(i): return go(u(f"/products/{i}/privacy/"),_l("Privacy policy","Politique de confidentialité","سياسة الخصوصية"))
def _l(*t): return C._(*t)
def github(m): return "".join(go(x.a["href"],"GitHub") for x in m.all("a.gh"))
def heads(m,q): return next(s for s in m.all("section") if any(q(x) for x in s.walk()))
def hub(p):
    _=C._; a=APPS["secreto-hub"]; m=old(p); S=m.all("section"); H=lambda s:s.one("h2").html(); X=lambda s:pairs(s.all("article"))
    idea=m.one("div.principle-grid"); how=m.one("#how-it-works"); fs=[s for s in S if s.all("div.features")]; core=fs[0]; safe=fs[-1]; req=m.one("div.requirements"); pf=heads(m,lambda x:x.match("div.privacy-flow")); rel=next(s for s in S if s.all("div.split-card")); rc=m.one("article.related-card")
    cur=m.all("section")[-1]; tl=[x.html() for x in m.one("ul.trust-list").all("li")]; idsec=heads(m,lambda x:x is idea); site="https://hub.secretotools.com/"
    side=f'<div class="duo">{tv(shot("hub-run",_("Secreto Hub receiving files on a television","Secreto Hub reçoit des fichiers sur un téléviseur","Secreto Hub يستقبل الملفات على التلفاز"),"(min-width:1000px) 640px, 92vw",True))}{phone("hub-progress",_("Secreto Hub sender page in a phone browser","Page d’envoi de Secreto Hub dans le navigateur d’un téléphone","صفحة الإرسال في Secreto Hub داخل متصفح الهاتف"),eager=True)}</div>'
    b=hero(a,name(a),m.one("p.lead").html(),side,"hubh",go(site,_("Secreto Hub website","Site de Secreto Hub","موقع Secreto Hub")))
    b+=sec("ivory",split(H(idsec),lines([(x.one("strong").html(),x.one("p").html()) for x in idea.all("article")],"pair"),idsec.one("p.lead").html()))
    b+=sec("green on-dark",h2(H(how))+flow(X(how)),"how-it-works")
    b+=sec("white",split(H(core),lines(X(core),"two")))
    b+=sec("ivory",h2(_("Secure multi-file transfer from your browser.","Transfert sécurisé de plusieurs fichiers depuis votre navigateur.","نقل آمن لعدة ملفات من متصفحك."),fs[1].one("p.lead").html() if C.L=="en" else _("","L’interface d’envoi montre la sélection de plusieurs fichiers, la progression du transfert chiffré et la fin de l’envoi.","تعرض صفحة الإرسال اختيار عدة ملفات وتقدّم النقل المشفّر واكتمال العملية."))
        +gallery([("hub-ready",_("Choose multiple files","Choisir plusieurs fichiers","اختيار عدة ملفات"),"p"),("hub-progress",_("Encrypted sequential transfer","Transfert chiffré, fichier par fichier","نقل مشفّر، ملفًا بعد ملف"),"p"),("hub-complete",_("Clear completion status","Fin de transfert clairement indiquée","حالة اكتمال واضحة"),"p")],"even phones"))
    b+=sec("white",h2(H(safe))+three(X(safe))+f'<div class="notice wide"><h3 class="h4">{H(pf)}</h3><p>{pf.one("p.privacy-note").html()}</p></div>')
    b+=sec("deep on-dark",h2(H(cur),cur.all("p")[0].html())+gallery([("hub-run",_("Receiver running","Récepteur actif","الاستقبال قيد التشغيل"),"tv"),("hub-home",_("Home screen","Écran d’accueil","الشاشة الرئيسية"),"tv"),("hub-history",_("Transfer history","Historique des transferts","سجل النقل"),"tv")]),"current-hub-screenshots")
    b+=sec("ivory",f'<div class="halves"><div><h2 class="title">{H(req)}</h2>{ticks([x.html() for x in req.all("li")])}</div><div><h2 class="title">{H(rel)}</h2><p class="para">{rel.one("p.lead").html()}</p><p class="ra">{btn(a)}{go(site,_("Product website","Site du produit","موقع المنتج"))}</p></div></div>')
    b+=release(a)+sec("white",split(_("Questions","Questions","أسئلة شائعة"),faq(m.all("details"))))
    b+=sec("ivory tight",f'<div class="rel">{icon(APPS["secretotools-tv"],64)}<div><h2 class="h3">{H(rc)}</h2><p>{rc.one("p").html()}</p></div>{more(APPS["secretotools-tv"])}</div>')
    return doc(p,b,src=p,css=("inner",))
def shortcuts(p):
    _=C._; a=APPS["secreto-tv-shortcuts"]; m=old(p); F=pairs(m.all("article"),"h2"); rq=heads(m,lambda x:x.match("div.policy-card")); c=m.one("div.policy-card"); sp=m.all("section")[-1]; intro="".join(x.html() for x in m.all("p.intro")); ps=[x for x in sp.all("p")]
    b=hero(a,name(a),m.one("p.lead").html(),tv(shot("shortcuts","Secreto TV Shortcuts","(min-width:1000px) 700px, 92vw",True)),"",privacy_link(a["id"]))
    b+=sec("ivory",split(_("Settings, one press away.","Vos réglages, à un appui.","إعداداتك بضغطة واحدة."),lines(F,"pair"),intro or desc(a)))
    b+=sec("white",f'<div class="halves"><div><h2 class="title">{rq.one("h2").html()}</h2>{ticks([x.html() for x in rq.all("li")])}<div class="notice"><h3 class="h4">{c.one("h3").html()}</h3><p>{c.one("p").html()}</p></div></div><div><h2 class="title">{sp.one("h2").html()}</h2><p class="para">{ps[0].html()}</p><p class="para">{ps[1].html()}</p><p class="ra">{mail("Secreto%20TV%20Shortcuts%20Support",_("Email support","Écrire à l’assistance","مراسلة الدعم"))}{privacy_link(a["id"])}</p></div></div>')
    return doc(p,b+release(a,github(m)),src=p,css=("inner",))
def screentest(p):
    _=C._; a=APPS["secreto-tv-screen-test"]; m=old(p); S=m.all("section"); H=lambda s:s.one("h2").html(); ov=S[1]; ft=m.one("#features"); sh=m.one("#screenshots"); rq=heads(m,lambda x:x.match("div.policy-card")); c=m.one("div.policy-card"); i=S.index(rq); pr=S[i+1]; dv=S[-1]; cap=[x.html() for x in sh.all("figcaption")]; g=u("/products/secreto-tv-screen-test/support/")
    b=hero(a,name(a),m.one("p.lead").html(),tv(shot("screentest-home","Secreto TV Screen Test","(min-width:1000px) 700px, 92vw",True)),"",go("#screenshots",_("Screenshots","Captures d’écran","لقطات الشاشة"))+f'</p><p class="note sub">{m.one("p.subtitle").html()}')
    b+=sec("ivory",split(H(ov),'<dl class="nums">'+"".join(f"<div><dt>{x.one('span').html()}</dt><dd>{x.one('strong').html()}</dd></div>" for x in ov.one("div.metric-strip").all("div"))+"</dl>",ov.one("p.lead").html()))
    b+=sec("white",split(H(ft),lines(pairs(ft.all("article")),"two")),"features")
    b+=sec("deep on-dark",h2(H(sh),sh.one("p.lead").html())+gallery([(n,t,"tv") for n,t in zip(["screentest-home","screentest-info","screentest-overscan","screentest-gradient"],cap)]),"screenshots")
    b+=sec("ivory",f'<div class="halves"><div><h2 class="title">{H(rq)}</h2>{ticks([x.html() for x in rq.all("li")])}<div class="notice"><h3 class="h4">{c.one("h3").html()}</h3><p>{c.one("p").html()}</p></div></div><div><h2 class="title">{H(pr)}</h2><p class="para">{pr.one("p.lead").html()}</p>{ticks([x.html() for x in m.one("ul.trust-list").all("li")])}<p class="ra">{privacy_link(a["id"])}{go(g,_("Screen Test support","Assistance Screen Test","دعم Screen Test"))}</p></div></div>')
    b+=release(a,github(m))+sec("white",split(_("Questions","Questions","أسئلة شائعة"),faq(m.all("details"))))
    b+=sec("ivory tight",f'<div class="rel two"><div><h2 class="h3">{H(dv)}</h2><p>{dv.one("p.lead").html()}</p></div>{mail("",_("Email support","Écrire à l’assistance","مراسلة الدعم"))}</div>')
    return doc(p,b,src=p,css=("inner",))
def cleaner(p):
    _=C._; a=APPS["secreto-tv-cleaner"]; m=old(p); ps=[x.html() for x in m.all("p") if not x.all("strong")]; rels=next(x for x in m.all("a") if x.a["href"].endswith("/releases"))
    caps=[("cleaner-dashboard",_("Connected dashboard","Tableau de bord, appareil connecté","لوحة التحكم بعد الاتصال")),("cleaner-connect",_("Connection method","Méthode de connexion","طريقة الاتصال")),("cleaner-scan",_("Smart Scan results","Résultats de Smart Scan","نتائج Smart Scan")),("cleaner-apps",_("Applications list","Liste des applications","قائمة التطبيقات")),("cleaner-adb",_("Legacy ADB","ADB classique","ADB التقليدي")),("cleaner-banner",_("Secreto TV Cleaner banner","Bannière de Secreto TV Cleaner","بانر Secreto TV Cleaner"))]
    from pages.home import catalog
    b=hero(a,name(a),ps[0],tv(shot("cleaner-dashboard",caps[0][1],"(min-width:1000px) 700px, 92vw",True)))
    b+=sec("ivory",split(_("You review. You decide.","Vous vérifiez. Vous décidez.","أنت تراجع، وأنت تقرّر."),ticks([x.html() for x in catalog(a["id"]).all("li")]),ps[1])+f'<p class="notice wide">{ps[-1]}</p>')
    b+=sec("deep on-dark",h2(_("Screens from the app.","Les écrans de l’application.","شاشات من التطبيق."))+gallery([(n,t,"tv") for n,t in caps]),"screenshots")
    return doc(p,b+release(a,go(rels.a["href"],rels.html())),src=p,css=("inner",))
def prayer(p):
    _=C._; a=APPS["secreto-prayer-clock"]; m=old(p); S=m.all("section"); H=lambda s:s.one("h2").html(); ft,gl,rq,tr,sp=S[1:6]; ar=C.L=="ar"; cap=[x.html() for x in gl.all("figcaption")]; c=rq.one("div.policy-card"); od=tr.one("div.policy-card"); ps=sp.all("p"); sv=u("/products/secreto-prayer-clock/screensaver/")
    b=hero(a,name(a),m.one("p.lead").html(),tv(shot("prayer-ar" if ar else "prayer-en",cap[0 if ar else 1],"(min-width:1000px) 700px, 92vw",True)),"",go(sv,_("Screensaver guide","Guide de l’économiseur d’écran","دليل شاشة التوقف"))+privacy_link(a["id"]))
    b+=sec("ivory",split(H(ft),lines(pairs(ft.all("article")),"two")))
    b+=sec("deep on-dark",h2(H(gl))+gallery([(n,t,"tv") for n,t in zip(["prayer-ar","prayer-en","prayer-arabesque","prayer-minimal","prayer-moment","prayer-settings"],cap)]),"screenshots")
    b+=sec("white",f'<div class="halves"><div><h2 class="title">{H(rq)}</h2>{ticks([x.html() for x in rq.all("li")]+[_("Interface in four languages","Interface en quatre langues","واجهة بأربع لغات")])}<div class="notice"><h3 class="h4">{c.one("h3").html()}</h3><p>{c.one("p").html()}</p></div></div><div><h2 class="title">{H(tr)}</h2><p class="para">{tr.one("p.notice").html()}</p><h3 class="h4 gap">{od.one("h3").html()}</h3>{ticks([x.html() for x in od.all("li")])}</div></div>')
    b+=sec("green on-dark",f'<div class="rel two"><div><h2 class="title">{H(sp)}</h2><p>{ps[0].html()}</p><p>{ps[1].html()}</p></div>{mail("Secreto%20Prayer%20Clock%20Support",_("Email support","Écrire à l’assistance","مراسلة الدعم"))}</div>')
    return doc(p,b,src=p,css=("inner",))
def cmd(v): return f'<div class="sha cmd"><code dir="ltr">{escape(v)}</code><button type="button" class="copy" data-copy="{escape(v)}">{ICON["copy"]}<span>{C._("Copy","Copier","نسخ")}</span></button></div>'
def chain(i,last): return crumbs((_l("Products","Produits","المنتجات"),u("/products/")),(name(APPS[i]),u(f"/products/{i}/")),(last,None))
def links(m):
    x=m.all("div.inline-links"); return f'<nav class="after" aria-label="{_l("Related pages","Pages liées","صفحات ذات صلة")}"><div class="wrap ra">'+"".join(go(k.a["href"],k.html()) for k in x[-1].all("a"))+"</div></nav>" if x else ""
def screensaver(p):
    m=old(p); S=m.all("section"); out=[]
    def st(s): return steps([f'<h3 class="h4">{l.one("strong").html()}</h3><p>{l.one("p").html()}</p>'+"".join(cmd(c.text()) for c in l.all("div.pc-cmd") for c in [c.one("code")]) for l in s.one("ol").all("li")])
    for s in S[1:3]:
        t=s.one("h2").html(); x=f"<p>{s.one('p.lead').html()}</p>"+st(s)+"".join(f'<p class="notice">{n.html()}</p>' for n in s.all("p.notice"))
        if s.all("div.cta"): x+='<p class="ra">'+"".join(go(k.a["href"],k.html()) for k in s.one("div.cta").all("a"))+"</p>"
        out.append((t,x))
    r=S[3]; c=r.one("div.policy-card"); pp=c.all("p"); out.append((c.one("h2").html(),f"<p>{pp[0].html()}</p>{cmd(c.one('code').text())}<p>{pp[1].html()}</p><p class=notice>{r.one('p.notice').html()}</p>"))
    return document(p,chain("secreto-prayer-clock",_l("Screensaver","Économiseur d’écran","شاشة التوقف")),m.one("h1").html(),m.one("p.lead").html(),out,src=p,after=links(m))
def policy(p):
    i=p.split("/")[2]; m=old(p); S=m.all("section"); I=m.one("div.section-intro"); ps=I.all("p"); up=S[2]; q=S[3]; a=q.one("a")
    out=[(x.one("h2").html(),"".join(f"<p>{y.html()}</p>" for y in x.all("p"))) for x in m.all("article")]+[(up.one("h2").html(),f"<p>{up.one('p.lead').html()}</p>"),(q.one("h2").html(),"".join(f"<p>{y.html()}</p>" for y in q.all("p"))+f'<p><a href="{a.a["href"]}">{MAIL}</a></p>')]
    return document(p,chain(i,_l("Privacy","Confidentialité","الخصوصية")),f'{I.one("h1").html()}<br><span class="h1s">{_l("Privacy policy","Politique de confidentialité","سياسة الخصوصية")}</span>',ps[1].html(),out,src=p,intro=f"<p>{ps[0].html()}</p>",after=links(m))
def appsupport(p):
    m=old(p); r=m.one("div.requirements"); c=r.one("div.policy-card"); s=m.one("div.split-card"); I=m.one("div.section-intro")
    out=[(r.one("h2").html(),"<ul>"+"".join(f"<li>{x.html()}</li>" for x in r.all("li"))+"</ul>"),(c.one("h3").html(),f"<p>{c.one('p').html()}</p>"),(_l("Frequently asked questions","Questions fréquentes","أسئلة شائعة"),faq(m.all("details"))),(s.one("h2").html(),"".join(f"<p>{x.html()}</p>" for x in s.all("p"))+f'<p class="ra">{mail("Secreto%20TV%20Screen%20Test%20Support",_l("Email support","Écrire à l’assistance","مراسلة الدعم"))}</p>')]
    return document(p,chain("secreto-tv-screen-test",_l("Support","Assistance","الدعم")),I.one("h1").html(),I.one("p.lead").html(),out,src=p,after=links(m))
