"""Developer Center, timeline, changelog, Press Kit, beta portal, contact, FAQ, terms and the 404 page."""
import re
import core as C
from core import *
from pages.home import portrait, YEARS, bio
import brand
from pages.tvapps import split, three, flow, mail, MAIL
P={"/developer/":"developer","/timeline/":"timeline","/changelog/":"changelog","/press/":"press","/beta":"beta","/contact/":"contact","/faq/":"faqpage","/terms/":"terms","/404":"missing"}
def paths(): return list(P)
def render(p): return globals()[P[p]](p)
H=lambda s:s.one("h2").html()
def _l(*t): return C._(*t)
def soft(t): return re.sub(r"^[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F▶→←\s]+","",t)
def nums(items): return '<dl class="nums">'+"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in items)+"</dl>"
def released():
    t={"google-play":"Google Play","github-apk":_l("signed APK on GitHub Releases","APK signé sur GitHub Releases","ملف APK موقّع على GitHub Releases"),"github-windows":_l("ZIP for Windows on GitHub Releases","ZIP pour Windows sur GitHub Releases","ملف ZIP لنظام Windows على GitHub Releases")}
    return ticks([f'{name(a)} <bdi>{a["version"]}</bdi> <span class="q">{t[a["channel"]]}</span>' for a in RELEASED])
def developer(p):
    _=C._; m=old(p); S=m.all("section"); fd=m.one("div.founder-copy"); bh=m.one("aside.behind-panel"); pr=m.one("#principles"); wf=next(s for s in S if s.all("ol.workflow-track")); tech=next(s for s in S if s.all("div.tech-grid")); qa=m.one("div.qa-layout"); sg=m.one("div.security-grid").all("article"); fb=m.one("div.split-card"); si=m.one("section.developer-signature"); hero_=m.one("div.developer-hero-grid")
    cnt=[len(RELEASED),len(PENDING)]; bg=[(f'{x.one("span").html()}<small>{x.one("small").html()}</small>',cnt[n] if n<2 else x.one("strong").html()) for n,x in enumerate(bh.one("div.behind-grid").all("div"))]
    b=band(crumbs((_("Developer Center","Centre développeur","مركز المطور"),None)),m.one("h1").html(),hero_.one("p.lead").html(),'<ul class="jump">'+"".join(f"<li><span class=tag>{x.html()}</span></li>" for x in [y.one("span") for y in m.one("aside.engineering-console").all("div")])+f'</ul><p class="ra">{go(u("/products/"),_("Explore products","Découvrir les produits","استكشف المنتجات"),"btn")}{go("#principles",pr.one("span.badge").html())}</p>',cls="on-dark")
    b+=sec("ivory",f'<div class="founder">{portrait(True)}<div><h2 class="title">{fd.one("h2").html()}</h2><p class="role">{fd.one("p.founder-role").html()}</p><p class="years">{YEARS()}</p>'+"".join(f'<p class="para">{x.html()}</p>' for x in fd.all("p") if "founder-role" not in x.a.get("class",""))+f'<p class="ra">{go(u("/about/"),_("About SecretoTools","À propos de SecretoTools","حول SecretoTools"))}{go(u("/contact/"),_("Contact","Contact","اتصل بنا"))}</p></div></div>')
    b+=sec("white",split(H(bh),nums(bg)))
    b+=sec("ivory",split(H(pr),lines(pairs(pr.all("article")),"two").replace("<p>","<p>"),pr.one("p.lead").html()),"principles")
    b+=sec("green on-dark",h2(H(wf),wf.one("p.lead").html())+flow([(x.one("h3").html(),x.one("p").html()) for x in wf.one("ol").all("li")]))
    b+=sec("white",split(H(tech),'<ul class="techs">'+"".join(f"<li><strong>{x.one('strong').html()}</strong><span>{x.one('small').html()}</span></li>" for x in tech.all("article"))+"</ul>"))
    b+=sec("ivory",f'<div class="halves"><div><h2 class="title">{H(qa)}</h2><p class="para">{qa.one("p.lead").html()}</p>{ticks([x.html() for x in qa.all("li")])}</div><dl class="rowsd">{"".join(f"<div><dt>{x.one('span').html()}</dt><dd>{x.one('b').html()}</dd></div>" for x in qa.one("div.qa-matrix").all("div"))}</dl></div>')
    b+=sec("deep on-dark",'<div class="halves">'+"".join(f'<div><h2 class="title">{H(x)}</h2><p class="para">{x.one("p").html()}</p>{ticks([y.html() for y in x.one("div.privacy-points").all("span")])}<p>{go(x.one("a").a["href"],x.one("a").html())}</p></div>' for x in sg)+"</div>")
    b+=sec("white",f'<div class="rel two"><div><h2 class="title">{H(fb)}</h2><p>{fb.one("p.lead").html()}</p></div><p class="ra">{"".join(go(x.a["href"],x.html(),"btn" if n==0 else "more") for n,x in enumerate(fb.all("a")))}</p></div><p class="sign">{STAR}<strong>{si.one("strong").html()}</strong> {si.one("p").html()}</p>')
    return doc(p,b,src=p,css=("inner",))
def timeline(p):
    _=C._; m=old(p); S=m.all("section"); st=S[1]; cu=m.one("#current"); how=S[3]; end=S[4]; sn=m.one("aside.roadmap-snapshot").all("div"); cn=[len(RELEASED),len(PENDING)]
    b=band(crumbs((_("Timeline","Feuille de route","الخط الزمني"),None)),m.one("h1").html(),m.one("p.lead").html(),nums([(x.one("span").html(),cn[n] if n<2 else x.one("strong").html()) for n,x in enumerate(sn)])+f'<p class="ra">{"".join(go(x.a["href"],x.html(),"btn" if n==0 else "more") for n,x in enumerate(m.one("div.cta").all("a")))}</p>',cls="on-dark")
    b+=sec("white",h2(H(st),st.one("p.lead").html())+three(pairs(st.all("article"))),"status")
    ic=["secretotools-tv","secreto-hub",None,"secreto-prayer-clock",None]; o=""
    for n,li in enumerate([x for x in cu.one("ol").k if isinstance(x,N)]):
        c=li.one("article"); pill=[x for x in c.walk() if "status-pill" in x.a.get("class","")][0].html(); ps=[x for x in c.all("p") if "roadmap-note" not in x.a.get("class","")]; x=""
        if n==2: x=f"<h4>{c.one('h4').html()}</h4>{released()}"
        elif c.all("ul"): x=f"<h4>{c.one('h4').html()}</h4>{ticks([y.html() for y in c.one('ul').all('li')])}"
        if c.all("div.validation-grid"): x+=ticks([y.html() for y in c.one("div.validation-grid").all("span")])
        if c.all("p.roadmap-note"): x+=f'<p class="note">{c.one("p.roadmap-note").html()}</p>'
        if c.all("div.milestone-facts"): x+='<dl class="facts in">'+"".join(f"<div><dt>{y.one('b').html()}</dt><dd>{''.join(escape(k) if isinstance(k,str) else '' for k in y.k).strip()}</dd></div>" for y in c.one("div.milestone-facts").all("span"))+"</dl>"
        ct=c.all("div.cta"); x+='<p class="ra">'+"".join(go(k.a["href"],k.html()) for k in ct[0].all("a"))+"</p>" if ct else ""
        o+=f'<li><div class="mt"><p class="jm"><span>{c.one("span.timeline-year").html()}</span><span>{c.one("span.milestone-kicker").html()}</span></p><p class="pill">{pill}</p></div><div class="mb"><div class="mh">{icon(APPS[ic[n]],64) if ic[n] else ""}<h3>{c.one("h3").html()}</h3></div><p>{ps[0].html()}</p>{x}</div></li>'
    b+=sec("ivory",h2(H(cu),cu.one("p.lead").html())+f'<ol class="miles">{o}</ol>',"current")
    b+=sec("green on-dark",h2(H(how))+flow(pairs(how.all("article"))))
    b+=sec("white",f'<div class="rel two"><div><h2 class="title">{H(end)}</h2><p>{end.one("p.lead").html()}</p></div><p class="ra">{"".join(go(x.a["href"],x.html(),"btn" if n==0 else "more") for n,x in enumerate(end.all("a")))}</p></div>')
    return doc(p,b,src=p,css=("inner",))
def changelog(p):
    _=C._; m=old(p); out=[(c.one("h2").html(),"<ul>"+"".join(f"<li>{x.html()}</li>" for x in c.all("li"))+"</ul>") for c in m.all("div.policy-card")+m.all("article.release")]
    return document(p,crumbs((_("Changelog","Journal des modifications","سجل التغييرات"),None)),m.one("h1").html(),_("What changed on this website and in our apps, newest first.","Les changements du site et des applications, du plus récent au plus ancien.","ما تغيّر في الموقع والتطبيقات، من الأحدث إلى الأقدم."),out,src=p)
def terms(p):
    m=old(p); out=[(c.one("h2").html(),"".join(f"<{n.tag}>{n.html()}</{n.tag}>" for n in c.k if isinstance(n,N) and n.tag!="h2")) for c in m.all("div.policy-card")]
    return document(p,crumbs((_l("Terms","Conditions","الشروط"),None)),m.one("h1").html(),m.one("p.updated").html(),out,src=p)
def contact(p):
    _=C._; m=old(p); c=m.all("div.policy-card")
    b=band(crumbs((_("Contact","Contact","اتصل بنا"),None)),m.one("h1").html(),m.one("p.updated").html(),cls="on-dark")
    b+=sec("white",f'<div class="halves"><div><h2 class="title">{H(c[0])}</h2><p class="para">{c[0].one("p").html()}</p><p class="big"><a href="mailto:{MAIL}">{MAIL}</a></p></div><div><h2 class="title">{H(c[1])}</h2><p class="para">{c[1].one("p").html()}</p></div></div>')
    b+=sec("ivory tight",f'<div class="rel two"><div><h2 class="h3">{_("Reporting a problem?","Un problème à signaler ?","تريد الإبلاغ عن مشكلة؟")}</h2><p>{_("The support page helps you write a complete message.","La page d’assistance vous aide à rédiger un message complet.","تساعدك صفحة الدعم على كتابة رسالة كاملة.")}</p></div><p class="ra">{go(u("/support/"),_("Go to support","Aller à l’assistance","انتقل إلى الدعم"))}{go(u("/press/"),_("Press Kit","Kit presse","الحزمة الصحفية"))}</p></div>')
    return doc(p,b,src=p,css=("inner",))
def faqpage(p):
    _=C._; m=old(p)
    b=band(crumbs((_("FAQ","FAQ","الأسئلة الشائعة"),None)),m.one("h1").html(),"",cls="on-dark")+sec("ivory",split("SecretoTools TV",faq(m.all("details"))))
    b+=sec("white",split(_("Downloads","Téléchargements","التنزيلات"),faq(old("/downloads/").all("details"))))+sec("ivory tight",f'<div class="rel two"><div><h2 class="h3">{_("Still need help?","Encore besoin d’aide ?","ما زلت بحاجة إلى مساعدة؟")}</h2></div><p class="ra">{go(u("/support/"),_("Go to support","Aller à l’assistance","انتقل إلى الدعم"))}</p></div>')
    return doc(p,b,src=p,css=("inner",))
def missing(p):
    _=C._; m=old(p)
    return doc(p,f'<section class="band on-dark lost"><i class="relief" aria-hidden="true"></i><div class="wrap"><div class="code404" aria-hidden="true">{medallion()}<span>404</span></div><div><h1 class="title">{m.one("h1").html()}</h1><p class="lead">{m.one("p.lead").html()}</p><p class="ra">{go(u("/"),m.one("a").html(),"btn")}{go(u("/downloads/"),_("Downloads","Téléchargements","التنزيلات"))}{go(u("/support/"),_("Support","Assistance","الدعم"))}</p></div></div></section>',src=p,css=("inner",))
def press(p):
    _=C._; m=old(p); S=m.all("section"); hd=m.one("div.press-hero-grid"); sm=m.one("aside.press-summary"); cp=m.one("div.press-copy-grid"); s1=S[1]; fc=next(s for s in S if s.all("div.fact-grid")); br=m.one("#brand-assets"); pd=next(s for s in S if s.all("div.press-product-grid")); gl=next(s for s in S if s.all("div.press-gallery")); hn=m.one("div.hub-media-note"); fo=m.one("div.founder-press"); mc=m.one("article.media-contact"); dl=m.one("article.download-card"); fq=S[-1]
    b=band(crumbs((_("Press Kit","Kit presse","الحزمة الصحفية"),None)),hd.one("h1").html(),hd.one("p.lead").html(),f'<p class="ra">{"".join(go(x.a["href"],x.html(),"btn" if n==0 else "more") for n,x in enumerate(hd.all("a")))}</p><p class="note sub">{sm.one("span").html()} · {sm.one("strong").html()}. {sm.one("p").html()}</p>',cls="on-dark")
    b+=sec("white",split(H(s1),"<div>"+"".join(f'<article class="copyb"><h3>{x.one("h3").html()}</h3>'+"".join(f"<p>{y.html()}</p>" for y in x.all("p"))+"</article>" for x in cp.all("article"))+"</div>",s1.one("p.lead").html()))
    b+=sec("ivory",split(H(fc),nums([(x.one("span").html(),x.one("strong").html()) for x in fc.all("article")])))
    lg=lambda n,t,bg:f'<li><div class="logo {bg}"><img src="{brand.DIR}/logos/{n}.svg" alt="SecretoTools: {t}" loading="lazy" decoding="async"></div><h3>{t}</h3><p class="ra">'+"".join(f'<a class="more" href="{brand.DIR}/logos/{n}.{x}" download>{x.upper()}</a>' for x in("svg","png"))+"</p></li>"
    A="".join(lg(*x) for x in[("secretotools-wordmark-on-dark",_("Wordmark for dark backgrounds","Logotype pour fond sombre","الشعار النصي للخلفيات الداكنة"),"dk"),("secretotools-wordmark-on-light",_("Wordmark for light backgrounds","Logotype pour fond clair","الشعار النصي للخلفيات الفاتحة"),"lt"),("secretotools-wordmark-ivory",_("One colour, light","Monochrome clair","لون واحد فاتح"),"gn"),("secretotools-wordmark-deep",_("One colour, dark","Monochrome foncé","لون واحد داكن"),"lt")])
    B="".join(lg(*x) for x in[("secretotools-mark-gold",_("Star, gold","Étoile, or","النجمة بالذهبي"),"dk"),("secretotools-mark-green",_("Star, green","Étoile, verte","النجمة بالأخضر"),"lt"),("secretotools-mark-ivory",_("Star, ivory","Étoile, ivoire","النجمة بالعاجي"),"gn"),("secretotools-mark-tile",_("Star on a square","Étoile sur un carré","النجمة داخل مربع"),"lt")])
    G="".join(f'<div class="notice"><p class="h4">{x.one("h3").html()}</p>{ticks(r)}</div>' for x,r in zip(br.one("div.brand-guides").all("article"),brand.rules()))
    K="".join(f'<li><i style="background:{h}"></i><strong>{n}</strong><code dir="ltr">{h}</code><span>{t}</span></li>' for h,n,t in brand.palette())
    F="".join(f'<li><p class="{c}" aria-hidden="true">{x}</p><h3><bdi>{n}</bdi></h3><p>{t}</p></li>' for n,t,x,c in brand.typefaces())
    O="".join(f'<li><i style="background:{x.one("code").text().strip()}"></i><strong>{x.one("strong").html()}</strong><code dir="ltr">{x.one("code").html()}</code></li>' for x in br.one("div.color-row").k if isinstance(x,N))
    old_=f'<details class="former"><summary>{_("Former identity and earlier press kits","Ancienne identité et anciens kits presse","الهوية السابقة والحزم الصحفية الأقدم")}</summary><p>{_("Kept as history. Please use the current logo for new publications.","Conservés pour mémoire. Merci d’utiliser le logo actuel pour toute nouvelle publication.","محفوظة للتوثيق. يُرجى استخدام الشعار الحالي في المنشورات الجديدة.")}</p><p class="ra">'+"".join(f'<a class="more" href="/assets/{h}" download>{t}</a>' for h,t in(("downloads/secretotools-press-assets-v3.7.zip","Press Kit v3.7 (ZIP)"),("downloads/secretotools-press-assets-v3.6.zip","Press Kit v3.6 (ZIP)"),("press-kit/logos/secretotools-wordmark.svg",_("Former wordmark (SVG)","Ancien logotype (SVG)","الشعار النصي السابق (SVG)")),("press-kit/logos/secretotools-icon.png",_("SecretoTools TV icon (PNG)","Icône SecretoTools TV (PNG)","أيقونة SecretoTools TV (PNG)")),("press-kit/logos/secreto-hub-icon.webp",_("Secreto Hub icon (WebP)","Icône Secreto Hub (WebP)","أيقونة Secreto Hub (WebP)"))))+f'</p><ul class="swatches sm">{O}</ul></details>'
    b+=sec("white",h2(H(br),br.one("p.lead").html())+f'<ul class="logos l2">{A}</ul><ul class="logos l4">{B}</ul><div class="halves gap">{G}</div>',"brand-assets")
    b+=sec("ivory",h2(_("Colours and typefaces.","Couleurs et typographie.","الألوان والخطوط."))+f'<ul class="swatches">{K}</ul><ul class="faces">{F}</ul>{old_}',"colours")
    R="".join(f'<li>{icon(a,56)}<div><h3>{name(a)}</h3><p>{desc(a)}</p>{f"<p class=warn>{note(a)}</p>" if note(a) else ""}</div><dl>{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in((_("Version","Version","الإصدار"),"<bdi>"+a["version"]+"</bdi>"),(_("Category","Catégorie","التصنيف"),escape(a["category"][C.L])),(_("Platform","Plateforme","المنصة"),plat(a)),(_("Distribution","Distribution","التوزيع"),"Google Play" if a["playUrl"] else "GitHub Releases")))}</dl>{more(a)}</li>' for a in RELEASED)
    b+=sec("white",h2(H(pd),f'{_("Official icons, unchanged. The SVG, PNG or WebP files are in the media kit.","Icônes officielles, non modifiées. Les fichiers SVG, PNG ou WebP sont dans le kit presse.","أيقونات رسمية دون تعديل. ملفات SVG أو PNG أو WebP موجودة في الحزمة الصحفية.")}')+f'<ul class="ptable">{R}</ul>',"products")
    im=["home","scan","device","network","storage","apps","streaming","status","about"]; lab=[x.one("span").html() for x in gl.one("div.press-gallery").all("a")]
    b+=sec("deep on-dark",h2(H(gl),gl.one("p.lead").html())+gallery([("tools-"+i,l,"tv") for i,l in zip(im,lab)],"even small")+f'<p class="ra full">{_("Full-size files:","Fichiers en taille réelle :","الملفات بالحجم الكامل:")} '+"".join(f'<a href="/assets/img/{i}.webp">{l}</a>' for i,l in zip(im,lab))+f'</p><div class="notice wide"><p class="h4">{hn.one("h3").html()}</p><p>{hn.one("p").html()}</p>{go(hn.one("a").a["href"],hn.one("a").html())}</div>',"screenshots")
    b+=sec("white",f'<div class="founder">{portrait()}<div><h2 class="title">{H(fo)}</h2><p class="role">{fo.one("p.founder-role").html()}</p><p class="years">{YEARS()}</p><p class="lead">{fo.one("p.lead").html()}</p>{"".join(f"<p class=para>{escape(x)}</p>" for x in bio())}<p class="ra">{"".join(go(x.a["href"],x.html()) for x in fo.all("a"))}</p></div></div>')
    b+=sec("green on-dark",f'<div class="halves"><div><h2 class="title">{H(mc)}</h2><p class="para">{mc.one("p").html()}</p><p class="big"><a href="mailto:{MAIL}">{MAIL}</a></p><p class="ra">{go(mc.one("div.cta").one("a").a["href"],mc.one("div.cta").one("a").html(),"btn")}</p></div><div><h2 class="title">{H(dl)}</h2><p class="para">{dl.one("p").html()}</p>{ticks([x.html() for x in dl.all("li")])}<p class="ra">{go(dl.all("a")[-1].a["href"],dl.all("a")[-1].html(),"btn")}</p></div></div>')
    return doc(p,b+sec("white",split(H(fq),faq(fq.all("details")))),src=p,css=("inner",))
def beta(p):
    _=C._; m=old(p); S=m.all("section"); hr=S[0]; h=hr.one("h1"); acts=hr.one("div.actions").all("a"); tk=S[1].all("h3"); st=S[2]; wh=S[3]; dv=S[4]; vd=m.one("#video"); fb=S[6]; ch=S[7]; fq=S[8]; pub=m.one("div.card"); lead=hr.one("p").html()
    cards=S[1].all("div.card"); form=acts[0].a["href"]; test=acts[1].a["href"]; back=acts[2].a["href"]
    b=band(crumbs((_("Beta portal","Portail bêta","بوابة الاختبار"),None)),soft(h.html()) if not h.all("span") else re.sub(r"<span>(.*?)</span>",r"\1",h.html()),lead,f'<p class="ra">{go(form,soft(acts[0].html()),"btn")}{go(test,soft(acts[1].html()))}{go(back,soft(acts[2].html()))}{go("#video",soft(acts[3].html()))}</p><p class="note sub">{soft(hr.one("div.alert").html())}</p>',cls="on-dark")
    a=APPS["secretotools-tv"]
    b+=f'<section class="caution"><div class="wrap"><h2 class="title">{name(a)}</h2><div><p>{re.sub("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]+ *","",pub.one("p").html())}</p><p class="ra">{btn(a)}</p></div></div></section>'
    b+=sec("ivory",h2(H(S[1]))+f'<div class="halves three3"><div><h3>{soft(tk[0].html())}</h3><p>{cards[0].one("p.muted").html()}</p>{released()}<p>{go(u("/downloads/"),_("Open Downloads","Ouvrir les téléchargements","فتح صفحة التنزيلات"))}</p></div><div>'+"".join(f'<div class="notice"><h3>{soft(tk[n].html())}</h3><p>{cards[n].one("p.muted").html()}</p></div>' for n in(1,2))+"</div></div>")
    b+=sec("white",split(H(st),steps([f'<h3 class="h4">{x.one("h3").html()}</h3><p>{x.one("p").html()}</p>' for x in st.all("div.step")]),st.one("p.muted").html()))
    b+=sec("ivory",h2(H(wh),wh.one("p.muted").html())+three([(soft(x.one("h3").html()),x.one("p").html()) for x in wh.all("div.card")]))
    b+=sec("white",'<div class="cols3">'+"".join(f'<div><h2 class="h3">{soft(H(x))}</h2>{ticks([y.html() for y in x.all("li")])}</div>' for x in dv.all("div.card"))+"</div>")
    f=vd.one("iframe"); b+=sec("deep on-dark",h2(H(vd),vd.one("p").html())+f'<div class="vid"><iframe src="{escape(f.a["src"])}" title="{escape(f.a.get("title") or vd.one("h2").text())}" loading="lazy" allow="{escape(f.a.get("allow",""))}" allowfullscreen></iframe></div>',"video")
    b+=sec("ivory",f'<div class="rel two"><div><h2 class="title">{soft(H(fb))}</h2><p>{fb.one("p.muted").html()}</p></div><p class="ra">{go(back,soft(fb.one("a").html()),"btn")}</p></div>')
    b+=sec("white",split(H(ch),lines(pairs(ch.all("div.changelog-item")),"pair"),ch.one("p.muted").html()))+sec("ivory",split(H(fq),faq(fq.all("details"))))
    return doc(p,b,src=p,css=("inner",))
