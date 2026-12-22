"""About, journal, support, privacy policy and the SecretoBoot guide."""
import datetime
import core as C
from core import *
from pages.home import YEARS, bio, portrait
SL=["building-secretotools-tv","why-secreto-hub-uses-local-network-transfers","designing-remote-friendly-interfaces","testing-across-android-tv-devices","privacy-first-development","secretotools-product-roadmap"]
def paths(): return ["/about/","/journal/","/support/","/privacy-policy/","/products/secretoboot/guide/"]+[f"/journal/{s}/" for s in SL]
def render(p):
    if p.startswith("/journal/") and p!="/journal/": return article(p)
    return {"/about/":about,"/journal/":journal,"/support/":support,"/privacy-policy/":privacy,"/products/secretoboot/guide/":guide}[p](p)
MO={"en":"January February March April May June July August September October November December".split(),"fr":"janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),"ar":"يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split()}
def date(s):
    d=datetime.date.fromisoformat(s.strip()); m=MO[C.L][d.month-1]; return f'<time datetime="{d}">'+(f"{m} {d.day}, {d.year}" if C.L=="en" else f"{d.day} {m} {d.year}")+"</time>"
def about(p):
    _=C._; m=old(p); d=old("/developer/"); pc=m.all("div.policy-card"); B=bio()
    b=f'<section class="band on-dark aboutband"><i class="relief" aria-hidden="true"></i><div class="wrap">{crumbs((_("About","À propos","حول"),None))}<div class="founder">{portrait(True)}<div><h1 class="title">{m.one("h1").html()}</h1><p class="lead">{m.one("p.lead").html()}</p></div></div></div></section>'
    b+=sec("ivory",f'<div class="split founder2"><div class="founder" style="display:block"><h2 class="title"><bdi>Mohamed LALAH</bdi></h2><p class="role">{d.one("p.founder-role").html()}</p><p class="years">{YEARS()}</p></div><div>'+"".join(f'<p class="lead" style="margin-bottom:18px">{x}</p>' for x in B)+f'<p class="ra">{go(u("/developer/"),_("Developer Center","Centre développeur","مركز المطور"))}{go(u("/journal/"),_("Engineering Journal","Journal d’ingénierie","المجلة الهندسية"))}</p></div></div>')
    b+=sec("white",f'<div class="split"><div><h2 class="title">{pc[0].one("h2").html()}</h2><p class="para">{pc[0].one("p").html()}</p></div>{lines(pairs(m.one("div.values").all("article")),"pair")}</div>')
    b+=sec("ivory tight",f'<div class="rel two"><div><h2 class="h3">{pc[1].one("h2").html()}</h2><p>{pc[1].one("p").html()}</p></div><p class="ra">{go(u("/products/"),_("All products","Tous les produits","كل المنتجات"))}{go(u("/developer/"),_("Developer Center","Centre développeur","مركز المطور"))}</p></div>')
    pr=d.one("#principles"); wf=next(s for s in d.all("section.section") if len(s.all("h3"))==7)
    P=[(x.one("h3").html(),x.all("p")[-1].html()) for x in pr.all("article")]
    par=[(h.text(),q) for h,q in zip(wf.all("h3"),[n for n in wf.all("p") if n not in wf.one("div.section-intro").all("p")])]
    b+=sec("ivory",f'<div class="split"><h2 class="title">{pr.one("h2").html()}</h2>{lines(P,"two")}</div>')
    b+=sec("green on-dark",h2(wf.one("h2").html())+'<ol class="flow">'+"".join(f"<li><h3>{escape(t)}</h3><p>{q.html()}</p></li>" for t,q in par)+"</ol>")
    return doc(p,b,src=p,css=("inner",))
def cards():
    o=[]
    for a in old("/journal/").all("article.journal-card"):
        s=[x.text() for x in a.one("div.journal-meta").all("span")]; o.append(dict(h=a.one("a").a["href"],c=a.one("span.journal-category").html(),t=a.one("h3").html(),p=a.one("p").html(),d=s[0],r=s[1]))
    return o
def journal(p):
    _=C._; m=old(p); cs=cards(); f=cs[0]; mt=lambda c:f'<p class="jm"><span>{c["c"]}</span><span>{date(c["d"])}</span><span>{c["r"]}</span></p>'
    b=band(crumbs((_("Journal","Journal","المجلة"),None)),m.one("h1").html(),m.one("p.lead").html(),cls="on-dark")
    b+=sec("ivory jr",f'<a class="lead1" href="{f["h"]}"><div>{mt(f)}<h2 class="title">{f["t"]}</h2></div><p class="lead">{f["p"]}</p></a><ul>'+"".join(f'<li><a href="{c["h"]}">{mt(c)}<h3>{c["t"]}</h3><p>{c["p"]}</p></a></li>' for c in cs[1:])+"</ul>")
    return doc(p,b,src=p,css=("inner",))
def article(p):
    _=C._; m=old(p); hd=m.one("header.article-hero"); by=[x.text() for x in m.one("div.article-byline").all("span")]; B=m.one("div.article-body"); co=B.one("aside.article-callout")
    body=f'<p>{B.one("p.article-intro").html()}</p>'+"".join(f'<h2>{s.one("h2").html()}</h2>'+"".join(f"<p>{x.html()}</p>" for x in s.all("p"))+("".join("<ul>"+"".join(f"<li>{y.html()}</li>" for y in q.all("li"))+"</ul>" for q in s.all("ul"))) for s in B.all("section"))
    tail=[x for x in m.one("article").k if isinstance(x,N) and x.tag in("h2","p")]; body+="".join(f"<{x.tag}>{x.html()}</{x.tag}>" for x in tail)   # section added after the article body
    i=SL.index(p.split("/")[2]); cs={c["h"].rstrip("/").split("/")[-1]:c for c in cards()}; nx=[cs[SL[(i+k)%6]] for k in(1,2)]
    b=f'<article class="art white"><div class="wrap">{crumbs((_("Journal","Journal","المجلة"),u("/journal/")),(hd.one("span.journal-category").html(),None))}<h1 class="title">{hd.one("h1").html()}</h1><p class="lead">{hd.one("p.lead").html()}</p><div class="by"><span>{escape(by[0])}</span><span>{date(by[1])}</span><span>{escape(by[2])}</span></div><div class="prose">{body}</div><aside class="notice"><p class="h4">{co.one("strong").html()}</p><p>{co.one("p").html()}</p></aside></div></article>'
    b+=sec("ivory",h2(_("Read next","À lire ensuite","اقرأ أيضًا"))+'<div class="nx">'+"".join(f'<a href="{c["h"]}"><p class="jm"><span>{c["c"]}</span><span>{c["r"]}</span></p><h3>{c["t"]}</h3><p>{c["p"]}</p></a>' for c in nx)+"</div>")
    return doc(p,b,src=p,solid=True,css=("inner",))
def support(p):
    _=C._; m=old(p); pc=m.all("div.policy-card"); mail="support@secretotools.com"
    opt="".join(f'<option>{escape(APPS[i]["name"])}</option>' for k in("tv","mobile","pc") for i in FAMILY[k])+f'<option>{_("Website or other","Site web ou autre","الموقع أو غير ذلك")}</option>'
    er=_("Please fill in this field.","Veuillez remplir ce champ.","يرجى ملء هذا الحقل.")
    fd=lambda i,l,x,h="":f'<div class="field"><label for="{i}">{l}</label>{x}{f"<small id={i}-h>{h}</small>" if h else ""}<p class="err" id="{i}-e" hidden>{er}</p></div>'
    form=f'''<form id="mailform" novalidate data-u="support" data-d="secretotools.com">{fd("app",_("App","Application","التطبيق"),f'<select id="app" name="app" required>{opt}</select>')}<div class="f2">{fd("model",_("Device model","Modèle de l’appareil","طراز الجهاز"),'<input id="model" name="model" required autocomplete="off" aria-describedby="model-e">')}{fd("os",_("System version","Version du système","إصدار النظام"),'<input id="os" name="os" required autocomplete="off" aria-describedby="os-h os-e">',_("For example Android TV 11 or Windows 11","Par exemple Android TV 11 ou Windows 11","مثلًا Android TV 11 أو Windows 11"))}</div>{fd("what",_("What happens","Que se passe-t-il","ما الذي يحدث"),'<textarea id="what" name="what" required aria-describedby="what-e"></textarea>')}<button class="btn" type="submit">{_("Write the email","Rédiger l’e-mail","إعداد الرسالة")}</button><p class="note">{_("This opens your own email app with the message ready. Nothing is sent from this page.","Votre application d’e-mail s’ouvre avec le message prêt. Rien n’est envoyé depuis cette page.","سيُفتح تطبيق البريد لديك والرسالة جاهزة. لا يُرسل شيء من هذه الصفحة.")}</p><p class="notice" id="sent" role="status" hidden>{_("If no email app opened, write to the address on this page.","Si aucune application d’e-mail ne s’est ouverte, écrivez à l’adresse indiquée sur cette page.","إذا لم يُفتح أي تطبيق بريد، فراسلنا على العنوان الموجود في هذه الصفحة.")}</p></form>'''
    b=band(crumbs((_("Support","Assistance","الدعم"),None)),m.one("h1").html(),m.one("p.updated").html(),cls="on-dark")
    b+=sec("white",f'<div class="sup"><div><h2 class="title">{pc[0].one("h2").html()}</h2><p class="para">{pc[0].one("p").html()}</p>{form}</div><aside><h2 class="h3">{pc[1].one("h2").html()}</h2>{steps([f"<p>{x.html()}</p>" for x in pc[1].all("li")])}<h2 class="h3">{_("Email","E-mail","البريد الإلكتروني")}</h2><p><a id="mail" href="mailto:{mail}"><strong>{mail}</strong></a></p></aside></div>')
    fq=old("/downloads/").all("details")+old("/faq/").all("details")
    b+=sec("ivory",f'<div class="split"><h2 class="title">{_("Common questions","Questions fréquentes","أسئلة شائعة")}</h2>{faq(fq)}</div>')
    return doc(p,b,src=p,css=("inner",))
def privacy(p):
    _=C._; m=old(p); intro=""; S=[]
    for c in m.all("div.policy-card"):
        x="".join(f"<{n.tag}>{n.html()}</{n.tag}>" for n in c.k if isinstance(n,N) and n.tag!="h2")
        if c.all("h2"): S.append((c.one("h2").html(),x))
        else: intro+=x
    return document(p,crumbs((_("Privacy","Confidentialité","الخصوصية"),None)),m.one("h1").html(),m.one("p.updated").html(),S,src=p,intro=intro)
def guide(p):
    from pages.apps import boot_req, boot_steps
    _=C._; a=APPS["secretoboot"]; P=lambda *t:f"<p>{_(*t)}</p>"
    S=[(_("What SecretoBoot does","À quoi sert SecretoBoot","ما الذي يفعله SecretoBoot"),P("SecretoBoot provides a simple Windows interface for discovering supported installed operating systems and deploying a branded rEFInd-based UEFI boot menu.","SecretoBoot fournit une interface Windows simple pour détecter les systèmes d’exploitation pris en charge et déployer un menu de démarrage UEFI basé sur rEFInd avec l’identité visuelle SecretoBoot.","يساعد SecretoBoot على اكتشاف أنظمة التشغيل المدعومة الموجودة على الحاسوب، ثم إنشاء قائمة إقلاع UEFI مبنية على rEFInd بواجهة وهوية SecretoBoot.")),
     (_("Requirements","Prérequis","المتطلبات"),"<ul>"+"".join(f"<li>{x}</li>" for x in boot_req())+"</ul>"),
     (_("Recommended installation","Procédure recommandée","طريقة التثبيت الموصى بها"),steps([f"<p>{x}</p>" for x in boot_steps()])+P("Windows remains the automatic default selection inside SecretoBoot, with a 10-second timeout.","Windows reste le choix automatique dans SecretoBoot, avec un délai de 10 secondes.","يبقى Windows هو النظام الافتراضي داخل SecretoBoot، ويبدأ تلقائيًا بعد 10 ثوانٍ إذا لم تختر نظامًا آخر.")),
     (_("Recovery","Récupération","الاسترجاع"),P("Recovery actions are separated from the normal workflow. Use them only when needed. The package also includes an emergency tool that restores native Windows startup.","Les actions de réparation sont séparées du parcours normal. Utilisez-les uniquement si nécessaire. Un outil de restauration d’urgence du démarrage Windows natif est également fourni.","أدوات الإصلاح والاسترجاع موجودة في قسم منفصل. استعملها فقط عند الحاجة. وتوجد أيضًا أداة طوارئ لاسترجاع مسار Windows الأصلي.")),
     (_("Removing an operating system","Suppression d’un système","حذف نظام تشغيل"),P("After an operating system is removed, run Scan Systems again. Stale entries may still appear in Advanced Diagnostics.","Après avoir supprimé un système d’exploitation, relancez Scan Systems. Les traces anciennes peuvent rester visibles dans Advanced Diagnostics.","بعد حذف نظام تشغيل، شغّل Scan Systems من جديد. وقد تبقى الآثار القديمة ظاهرة في Advanced Diagnostics.")),
     (_("Compatibility","Compatibilité","التوافق"),P("SecretoBoot has been tested on a real development machine, but PC firmware varies significantly.","SecretoBoot a été testé sur la machine de développement réelle, mais les firmwares diffèrent selon les fabricants.","تم اختبار SecretoBoot فعليًا على جهاز التطوير، لكن Firmware يختلف من شركة إلى أخرى.")+f"<p>{note(a)}</p>")]
    return document(p,crumbs((_("Products","Produits","المنتجات"),u("/products/")),(name(a),page(a)),(_("Guide","Guide","الدليل"),None)),_("SecretoBoot guide","Guide SecretoBoot","دليل SecretoBoot"),version(a)+" · "+plat(a),S,title=_("SecretoBoot guide | SecretoTools","Guide SecretoBoot | SecretoTools","دليل SecretoBoot | SecretoTools"),description=_("How to install, test and remove SecretoBoot on a compatible Windows PC.","Installer, tester et supprimer SecretoBoot sur un PC Windows compatible.","كيفية تثبيت SecretoBoot واختباره وإزالته على حاسوب Windows متوافق."),image="/assets/img/secretoboot/icon.webp",data={"@context":"https://schema.org",**crumbdata((_("Products","Produits","المنتجات"),u("/products/")),("SecretoBoot",u("/products/secretoboot/")),(_("Guide","Guide","الدليل"),u(p)))})
