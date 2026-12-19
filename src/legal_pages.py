"""Page « Mentions légales et conditions d'utilisation » (fr, ar, en, es).

À REMPLIR quand vous les avez (laissez vide sinon : la ligne ne s'affiche pas) :
"""
EDITEUR = ""        # nom de la personne ou de la société qui publie le site, ex. « Voyaveo SARL » ou votre nom
RESPONSABLE = ""    # directeur de la publication (souvent la même personne)
ADRESSE = ""        # adresse postale, ex. « 12 rue …, Casablanca, Maroc »
IDENTIFIANT = ""    # ICE, RC ou identifiant fiscal, si vous en avez un
MISE_A_JOUR = {"fr": "17 décembre 2026", "ar": "17 دجنبر 2026", "en": "17 December 2026", "es": "17 de diciembre de 2026"}

# Hébergeur du site (Cloudflare Pages)
HEBERGEUR = "Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, USA – cloudflare.com"

FILE = "mentions-legales.html"

T = {
"fr": dict(link="Mentions légales", h1="Mentions légales et conditions d'utilisation",
  lab=("Éditeur", "Directeur de la publication", "Adresse", "Identifiant", "Contact", "Site", "Hébergeur"),
  s=[("1. Qui publie le site", None),
     ("2. Objet du site", "Voyaveo est un guide de voyage personnel. Le site propose des articles, des idées de destinations et des outils gratuits (recherche, calculateur de budget, informations visa) pour aider chaque voyageur à comparer et à choisir lui-même. Les réservations et les paiements se font directement sur le site du partenaire choisi par le visiteur."),
     ("3. Utilisation du site", "Le site est gratuit et accessible sans compte. Vous pouvez le consulter et partager ses pages librement pour un usage personnel. Toute reproduction des textes, du logo ou des outils à des fins commerciales demande l'accord écrit de Voyaveo."),
     ("4. Liens vers nos partenaires", "Certains liens mènent vers des partenaires de réservation (vols, hôtels, activités, croisières, eSIM, assurance…). Les prix, les disponibilités et les conditions affichés sont ceux du partenaire au moment de votre visite : ils peuvent changer. Le contrat de réservation est conclu entre vous et le partenaire, qui gère le paiement, la confirmation, les modifications et le service client. Voyaveo peut recevoir une commission, sans frais pour vous : voir <a href=\"affiliation.html\">Liens affiliés</a>."),
     ("5. Informations pratiques", "Nous rédigeons nos guides avec soin et les mettons à jour régulièrement. Les règles de visa, de santé, de douane ou de change peuvent évoluer : vérifiez-les auprès des sources officielles (consulats, compagnies, administrations) avant de partir. Les montants du calculateur de budget sont des estimations."),
     ("6. Propriété intellectuelle", "Les textes, le logo, la charte graphique et les outils de Voyaveo sont protégés. Les photos appartiennent à leurs auteurs et sont utilisées selon leur licence : voir la page <a href=\"credits-photos.html\">Crédits photos</a>."),
     ("7. Données personnelles", "Voyaveo collecte le minimum de données. Tout est expliqué dans la <a href=\"confidentialite.html\">politique de confidentialité</a>."),
     ("8. Droit applicable", "Les présentes conditions sont régies par le droit marocain. Pour toute question ou réclamation, écrivez-nous d'abord : nous cherchons toujours une solution simple et rapide."),
  ],
  upd="Dernière mise à jour :"),
"ar": dict(link="الإشعارات القانونية", h1="الإشعارات القانونية وشروط الاستخدام",
  lab=("الناشر", "مدير النشر", "العنوان", "المعرّف", "التواصل", "الموقع", "الاستضافة"),
  s=[("1. من ينشر الموقع", None),
     ("2. هدف الموقع", "Voyaveo دليل سفر شخصي. يقدّم الموقع مقالات وأفكاراً للوجهات وأدوات مجانية (البحث، حاسبة الميزانية، معلومات التأشيرة) لمساعدة كل مسافر على المقارنة والاختيار بنفسه. تتم الحجوزات والمدفوعات مباشرة على موقع الشريك الذي يختاره الزائر."),
     ("3. استخدام الموقع", "الموقع مجاني ولا يتطلب إنشاء حساب. يمكنك تصفحه ومشاركة صفحاته بحرية للاستخدام الشخصي. أي نسخ للنصوص أو الشعار أو الأدوات لأغراض تجارية يتطلب موافقة كتابية من Voyaveo."),
     ("4. روابط شركائنا", "تقود بعض الروابط إلى شركاء الحجز (طيران، فنادق، أنشطة، رحلات بحرية، eSIM، تأمين…). الأسعار والتوفر والشروط المعروضة هي تلك الخاصة بالشريك وقت زيارتك، وقد تتغير. يُبرم عقد الحجز بينك وبين الشريك الذي يتولى الدفع والتأكيد والتعديلات وخدمة العملاء. قد يحصل Voyaveo على عمولة دون أي تكلفة عليك: انظر <a href=\"affiliation.html\">الروابط التابعة</a>."),
     ("5. المعلومات العملية", "نكتب أدلتنا بعناية ونحدّثها باستمرار. قد تتغير قواعد التأشيرة والصحة والجمارك والصرف: تحقق منها لدى المصادر الرسمية (القنصليات، الشركات، الإدارات) قبل السفر. مبالغ حاسبة الميزانية تقديرية."),
     ("6. الملكية الفكرية", "النصوص والشعار والهوية البصرية وأدوات Voyaveo محمية. الصور ملك لأصحابها وتُستخدم وفق تراخيصها: انظر صفحة <a href=\"credits-photos.html\">حقوق الصور</a>."),
     ("7. المعطيات الشخصية", "يجمع Voyaveo أقل قدر ممكن من المعطيات. كل شيء مشروح في <a href=\"confidentialite.html\">سياسة الخصوصية</a>."),
     ("8. القانون المطبّق", "تخضع هذه الشروط للقانون المغربي. لأي سؤال أو شكوى، راسلنا أولاً: نبحث دائماً عن حل بسيط وسريع."),
  ],
  upd="آخر تحديث:"),
"en": dict(link="Legal notice", h1="Legal notice and terms of use",
  lab=("Publisher", "Publication director", "Address", "Registration", "Contact", "Website", "Hosting"),
  s=[("1. Who publishes the site", None),
     ("2. Purpose of the site", "Voyaveo is a personal travel guide. The site offers articles, destination ideas and free tools (search, budget calculator, visa information) to help every traveller compare and choose for themselves. Bookings and payments are made directly on the website of the partner chosen by the visitor."),
     ("3. Using the site", "The site is free and needs no account. You may browse it and share its pages freely for personal use. Any reproduction of the texts, logo or tools for commercial purposes requires Voyaveo's written consent."),
     ("4. Links to our partners", "Some links lead to booking partners (flights, hotels, activities, cruises, eSIMs, insurance…). Prices, availability and terms shown are the partner's at the time of your visit and may change. The booking contract is between you and the partner, who handles payment, confirmation, changes and customer service. Voyaveo may receive a commission at no cost to you: see <a href=\"affiliation.html\">Affiliate links</a>."),
     ("5. Practical information", "We write our guides with care and update them regularly. Visa, health, customs and currency rules can change: check them with official sources (consulates, airlines, authorities) before you travel. Budget calculator amounts are estimates."),
     ("6. Intellectual property", "Voyaveo's texts, logo, design and tools are protected. Photos belong to their authors and are used under their licences: see the <a href=\"credits-photos.html\">Photo credits</a> page."),
     ("7. Personal data", "Voyaveo collects as little data as possible. Everything is explained in the <a href=\"confidentialite.html\">privacy policy</a>."),
     ("8. Governing law", "These terms are governed by Moroccan law. For any question or complaint, please write to us first: we always look for a simple, quick solution."),
  ],
  upd="Last updated:"),
"es": dict(link="Aviso legal", h1="Aviso legal y condiciones de uso",
  lab=("Editor", "Director de la publicación", "Dirección", "Identificación", "Contacto", "Sitio", "Alojamiento"),
  s=[("1. Quién publica el sitio", None),
     ("2. Objeto del sitio", "Voyaveo es una guía de viaje personal. El sitio ofrece artículos, ideas de destinos y herramientas gratuitas (búsqueda, calculadora de presupuesto, información de visados) para ayudar a cada viajero a comparar y elegir por sí mismo. Las reservas y los pagos se realizan directamente en el sitio del socio que elija el visitante."),
     ("3. Uso del sitio", "El sitio es gratuito y no requiere cuenta. Puede consultarlo y compartir sus páginas libremente para uso personal. Cualquier reproducción de los textos, el logotipo o las herramientas con fines comerciales requiere el acuerdo escrito de Voyaveo."),
     ("4. Enlaces a nuestros socios", "Algunos enlaces llevan a socios de reserva (vuelos, hoteles, actividades, cruceros, eSIM, seguros…). Los precios, la disponibilidad y las condiciones mostrados son los del socio en el momento de su visita y pueden cambiar. El contrato de reserva se celebra entre usted y el socio, que gestiona el pago, la confirmación, los cambios y la atención al cliente. Voyaveo puede recibir una comisión sin coste para usted: vea <a href=\"affiliation.html\">Enlaces de afiliado</a>."),
     ("5. Información práctica", "Redactamos nuestras guías con cuidado y las actualizamos con regularidad. Las normas de visado, salud, aduanas y cambio pueden variar: compruébelas en las fuentes oficiales (consulados, compañías, administraciones) antes de viajar. Los importes de la calculadora de presupuesto son estimaciones."),
     ("6. Propiedad intelectual", "Los textos, el logotipo, el diseño y las herramientas de Voyaveo están protegidos. Las fotos pertenecen a sus autores y se usan según su licencia: vea la página <a href=\"credits-photos.html\">Créditos fotográficos</a>."),
     ("7. Datos personales", "Voyaveo recoge el mínimo de datos. Todo se explica en la <a href=\"confidentialite.html\">política de privacidad</a>."),
     ("8. Ley aplicable", "Estas condiciones se rigen por el derecho marroquí. Para cualquier pregunta o reclamación, escríbanos primero: siempre buscamos una solución sencilla y rápida."),
  ],
  upd="Última actualización:"),
}


def legal_page(lang, domain):
    t = T[lang]
    lab = t["lab"]
    rows = [(lab[0], EDITEUR or "Voyaveo"), (lab[1], RESPONSABLE), (lab[2], ADRESSE), (lab[3], IDENTIFIANT),
            (lab[4], '<a data-contact="email" href="#"></a>'), (lab[5], domain.replace("https://", "")), (lab[6], HEBERGEUR)]
    who = "<ul>" + "".join(f"<li><b>{k} :</b> {v}</li>" if lang != "ar" else f"<li><b>{k}:</b> {v}</li>" for k, v in rows if v) + "</ul>"
    body = "".join(f"<h2>{h}</h2>" + (who if p is None else f"<p>{p}</p>") for h, p in t["s"])
    body += f'<p class="small">{t["upd"]} {MISE_A_JOUR[lang]}</p>'
    return (t["link"], t["h1"], body)
