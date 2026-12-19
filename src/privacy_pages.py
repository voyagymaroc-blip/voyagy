"""Politique de confidentialité et politique de cookies (fr, ar, en, es).

Ces textes décrivent ce que le site fait VRAIMENT. Si vous ajoutez un service (formulaire envoyé
à Google Sheets, assistant IA, nouvel outil de mesure…), mettez ces pages à jour en même temps.
Les paragraphes marqués api / ai ne s'affichent que si le service correspondant est activé.
"""
MISE_A_JOUR = {"fr": "19 décembre 2026", "ar": "19 دجنبر 2026", "en": "19 December 2026", "es": "19 de diciembre de 2026"}
COOKIES_FILE = "cookies.html"

# ---------------------------------------------------------------- confidentialité
PRIV = {
"fr": dict(title="Confidentialité", h1="Politique de confidentialité", upd="Dernière mise à jour :", s=[
 ("Qui est responsable de vos données ?", "<p>Le site voyaveo.com est publié par Voyaveo (voir les <a href=\"mentions-legales.html\">mentions légales</a>). Pour toute question sur vos données : <a data-contact=\"email\" href=\"#\"></a>.</p>"),
 ("En bref", "<ul><li>Pas de compte à créer, pas de paiement sur le site : vos réservations et vos paiements se font chez le partenaire que vous choisissez.</li><li>La mesure d'audience (Google Analytics) ne fonctionne que si vous l'acceptez.</li><li>Vos préférences (langue, devise, budget) restent dans votre navigateur.</li><li>Nous ne vendons jamais vos données.</li></ul>"),
 ("Les données utilisées et pourquoi", "<ul>"
  "<li><b>Affichage et sécurité du site.</b> Notre hébergeur, Cloudflare, reçoit les informations techniques de toute visite d'un site web (adresse IP, navigateur, page demandée) pour afficher les pages et protéger le site contre les attaques. Base : notre intérêt légitime à faire fonctionner un site sûr.</li>"
  "<li><b>Mesure d'audience, avec votre accord.</b> Si vous cliquez sur « Accepter », Google Analytics compte les pages vues, la durée de visite, le type d'appareil, le pays et les clics vers nos partenaires. L'adresse IP est anonymisée. Sans accord, Google Analytics n'est pas chargé. Base : votre consentement, que vous pouvez retirer à tout moment sur la page <a href=\"cookies.html\">Cookies</a>.</li>"
  "{api}"
  "<li><b>Lettre Voyaveo.</b> Si vous vous inscrivez, nous utilisons votre adresse e-mail (et, si vous les donnez, votre prénom, votre ville de départ et vos envies) uniquement pour vous envoyer la lettre. Chaque lettre contient un lien de désinscription. Base : votre consentement.</li>"
  "<li><b>Messages que vous nous envoyez</b> (e-mail, WhatsApp, réseaux sociaux) : nous les utilisons seulement pour vous répondre. Base : votre demande.</li>"
  "<li><b>Préférences enregistrées dans votre navigateur</b> : langue, devise, montants du calculateur de budget, dernière recherche. Elles ne nous sont pas envoyées.</li>"
  "<li><b>Taux de change.</b> Pour convertir les prix dans votre devise, votre navigateur télécharge les taux du jour depuis open.er-api.com. Comme pour toute connexion, ce service voit votre adresse IP ; aucune autre donnée ne lui est envoyée.</li>"
  "{ai}"
  "<li><b>Liens partenaires automatiques (Travelpayouts Drive).</b> Un petit script de notre partenaire Travelpayouts (tp-em.com) est chargé sur les pages. Il transforme certains liens de voyage en liens partenaires et compte les clics, pour que Voyaveo touche une commission si vous réservez. Il reçoit les informations techniques habituelles (adresse IP, navigateur, page visitée). Voyaveo ne lui transmet ni votre nom ni votre e-mail.</li>"
  "<li><b>Liens vers nos partenaires.</b> Quand vous cliquez sur un lien partenaire, vous arrivez sur son site, qui applique sa propre politique de confidentialité et peut déposer ses propres cookies pour savoir que vous venez de Voyaveo. Nous ne recevons ni votre nom, ni vos coordonnées, ni vos données de paiement : seulement, le cas échéant, l'information qu'une réservation a été faite, pour calculer notre commission.</li>"
  "<li><b>Réseaux sociaux.</b> Les icônes Instagram, TikTok, Facebook, LinkedIn et YouTube sont de simples liens : rien n'est chargé depuis ces réseaux tant que vous ne cliquez pas.</li>"
  "</ul>"),
 ("Combien de temps ?", "<ul><li>Google Analytics : cookies de 13 mois au maximum ; données de mesure conservées 14 mois au maximum.</li><li>Messages et demandes : le temps de vous répondre, puis 3 ans au maximum après notre dernier échange.</li><li>Lettre Voyaveo : jusqu'à votre désinscription.</li><li>Préférences du navigateur : jusqu'à ce que vous les effaciez.</li></ul>"),
 ("Qui peut y accéder ?", "<p>Seulement Voyaveo et les prestataires techniques nécessaires : Cloudflare (hébergement), Travelpayouts (liens partenaires), Google (Google Analytics si vous l'acceptez, messagerie Gmail){api_who}{ai_who}. Certains de ces prestataires sont situés hors de votre pays, notamment aux États-Unis ; ils s'engagent à protéger les données selon des garanties reconnues (clauses contractuelles types, Data Privacy Framework).</p>"),
 ("Vos droits", "<p>Vous pouvez demander à consulter, corriger ou supprimer vos données, vous opposer à leur utilisation ou retirer votre accord à tout moment, en nous écrivant à <a data-contact=\"email\" href=\"#\"></a>. Nous répondons sous 30 jours. Vous pouvez aussi saisir l'autorité de protection des données de votre pays : la CNDP au Maroc (cndp.ma), la CNIL en France (cnil.fr) ou l'autorité de votre pays dans l'Union européenne.</p>"),
 ("Enfants", "<p>Voyaveo s'adresse aux adultes qui préparent un voyage. Le site n'est pas destiné aux enfants de moins de 16 ans et nous ne collectons pas sciemment leurs données. Si vous pensez qu'un enfant nous a transmis des informations, écrivez-nous : nous les supprimerons.</p>"),
 ("Modifications", "<p>Nous mettons cette page à jour quand le site change. La date de dernière mise à jour figure ci-dessous.</p>"),
], api="<li><b>Formulaire de demande et statistiques anonymes.</b> Les informations envoyées avec un formulaire (nom, téléphone, e-mail facultatif, projet) sont enregistrées dans le fichier de suivi de Voyaveo (Google Sheets) uniquement pour vous répondre. Voyaveo compte aussi, sans cookie et sans adresse IP, les pages vues et les clics vers les partenaires. Base : votre demande et notre intérêt légitime.</li>",
 ai="<li><b>Assistant voyage.</b> Si vous l'utilisez, vos messages sont transmis à Anthropic (modèle d'IA Claude) pour générer les réponses. Voyaveo ne les enregistre pas et la discussion s'efface à la fermeture de l'onglet. N'y écrivez pas de données sensibles.</li>",
 api_who=", Google Sheets (fichier de suivi)", ai_who=", Anthropic (assistant voyage)"),

"en": dict(title="Privacy", h1="Privacy policy", upd="Last updated:", s=[
 ("Who is responsible for your data?", "<p>voyaveo.com is published by Voyaveo (see the <a href=\"mentions-legales.html\">legal notice</a>). For any question about your data: <a data-contact=\"email\" href=\"#\"></a>.</p>"),
 ("In short", "<ul><li>No account to create and no payment on the site: you book and pay with the partner you choose.</li><li>Audience measurement (Google Analytics) only runs if you accept it.</li><li>Your preferences (language, currency, budget) stay in your browser.</li><li>We never sell your data.</li></ul>"),
 ("What data is used and why", "<ul>"
  "<li><b>Displaying and securing the site.</b> Our host, Cloudflare, receives the technical information of any website visit (IP address, browser, requested page) to serve pages and protect the site from attacks. Basis: our legitimate interest in running a safe site.</li>"
  "<li><b>Audience measurement, with your consent.</b> If you click \"Accept\", Google Analytics counts page views, visit length, device type, country and clicks to our partners. The IP address is anonymised. Without consent, Google Analytics is not loaded. Basis: your consent, which you can withdraw at any time on the <a href=\"cookies.html\">Cookies</a> page.</li>"
  "{api}"
  "<li><b>Voyaveo newsletter.</b> If you sign up, we use your e-mail address (and, if you give them, your first name, departure city and interests) only to send you the newsletter. Every issue contains an unsubscribe link. Basis: your consent.</li>"
  "<li><b>Messages you send us</b> (e-mail, WhatsApp, social media): we use them only to reply to you. Basis: your request.</li>"
  "<li><b>Preferences saved in your browser</b>: language, currency, budget calculator amounts, last search. They are not sent to us.</li>"
  "<li><b>Exchange rates.</b> To convert prices into your currency, your browser downloads today's rates from open.er-api.com. As with any connection, this service sees your IP address; no other data is sent to it.</li>"
  "{ai}"
  "<li><b>Automatic partner links (Travelpayouts Drive).</b> A small script from our partner Travelpayouts (tp-em.com) is loaded on the pages. It turns some travel links into partner links and counts clicks, so that Voyaveo earns a commission if you book. It receives the usual technical information (IP address, browser, page visited). Voyaveo never gives it your name or e-mail.</li>"
  "<li><b>Links to our partners.</b> When you click a partner link, you go to their site, which applies its own privacy policy and may set its own cookies to know you came from Voyaveo. We do not receive your name, contact details or payment data: at most, the information that a booking was made, so our commission can be calculated.</li>"
  "<li><b>Social media.</b> The Instagram, TikTok, Facebook, LinkedIn and YouTube icons are plain links: nothing is loaded from these networks unless you click.</li>"
  "</ul>"),
 ("How long?", "<ul><li>Google Analytics: cookies last 13 months at most; measurement data is kept 14 months at most.</li><li>Messages and requests: as long as needed to reply, then 3 years at most after our last exchange.</li><li>Newsletter: until you unsubscribe.</li><li>Browser preferences: until you clear them.</li></ul>"),
 ("Who can access it?", "<p>Only Voyaveo and the technical providers we need: Cloudflare (hosting), Travelpayouts (partner links), Google (Google Analytics if you accept it, Gmail){api_who}{ai_who}. Some of these providers are outside your country, notably in the United States; they commit to protecting data under recognised safeguards (standard contractual clauses, Data Privacy Framework).</p>"),
 ("Your rights", "<p>You can ask to access, correct or delete your data, object to its use or withdraw your consent at any time by writing to <a data-contact=\"email\" href=\"#\"></a>. We reply within 30 days. You can also contact the data protection authority of your country: the CNDP in Morocco (cndp.ma), the CNIL in France (cnil.fr), the ICO in the United Kingdom or your national authority in the European Union.</p>"),
 ("Children", "<p>Voyaveo is for adults planning a trip. The site is not intended for children under 16 and we do not knowingly collect their data. If you think a child has sent us information, write to us and we will delete it.</p>"),
 ("Changes", "<p>We update this page when the site changes. The date of the last update is shown below.</p>"),
], api="<li><b>Request form and anonymous statistics.</b> Information sent with a form (name, phone, optional e-mail, trip details) is stored in Voyaveo's tracking file (Google Sheets) only to reply to you. Voyaveo also counts page views and partner clicks without cookies and without IP addresses. Basis: your request and our legitimate interest.</li>",
 ai="<li><b>Travel assistant.</b> If you use it, your messages are sent to Anthropic (Claude AI model) to generate the answers. Voyaveo does not store them and the chat is cleared when you close the tab. Do not write sensitive data in it.</li>",
 api_who=", Google Sheets (tracking file)", ai_who=", Anthropic (travel assistant)"),

"es": dict(title="Privacidad", h1="Política de privacidad", upd="Última actualización:", s=[
 ("¿Quién es responsable de sus datos?", "<p>voyaveo.com es publicado por Voyaveo (véase el <a href=\"mentions-legales.html\">aviso legal</a>). Para cualquier pregunta sobre sus datos: <a data-contact=\"email\" href=\"#\"></a>.</p>"),
 ("En resumen", "<ul><li>Sin cuenta que crear y sin pagos en el sitio: reserva y paga con el socio que elija.</li><li>La medición de audiencia (Google Analytics) solo funciona si la acepta.</li><li>Sus preferencias (idioma, moneda, presupuesto) se quedan en su navegador.</li><li>Nunca vendemos sus datos.</li></ul>"),
 ("Qué datos se usan y para qué", "<ul>"
  "<li><b>Mostrar y proteger el sitio.</b> Nuestro alojamiento, Cloudflare, recibe la información técnica de cualquier visita a un sitio web (dirección IP, navegador, página solicitada) para mostrar las páginas y proteger el sitio contra ataques. Base: nuestro interés legítimo en mantener un sitio seguro.</li>"
  "<li><b>Medición de audiencia, con su consentimiento.</b> Si hace clic en «Aceptar», Google Analytics cuenta las páginas vistas, la duración de la visita, el tipo de dispositivo, el país y los clics hacia nuestros socios. La dirección IP se anonimiza. Sin consentimiento, Google Analytics no se carga. Base: su consentimiento, que puede retirar en cualquier momento en la página <a href=\"cookies.html\">Cookies</a>.</li>"
  "{api}"
  "<li><b>Carta Voyaveo.</b> Si se suscribe, usamos su correo electrónico (y, si los indica, su nombre, ciudad de salida e intereses) solo para enviarle la carta. Cada carta incluye un enlace para darse de baja. Base: su consentimiento.</li>"
  "<li><b>Mensajes que nos envía</b> (correo, WhatsApp, redes sociales): solo los usamos para responderle. Base: su solicitud.</li>"
  "<li><b>Preferencias guardadas en su navegador</b>: idioma, moneda, importes de la calculadora de presupuesto, última búsqueda. No se nos envían.</li>"
  "<li><b>Tipos de cambio.</b> Para convertir los precios a su moneda, su navegador descarga los tipos del día desde open.er-api.com. Como en cualquier conexión, este servicio ve su dirección IP; no se le envía ningún otro dato.</li>"
  "{ai}"
  "<li><b>Enlaces de socios automáticos (Travelpayouts Drive).</b> Un pequeño script de nuestro socio Travelpayouts (tp-em.com) se carga en las páginas. Convierte algunos enlaces de viaje en enlaces de socios y cuenta los clics, para que Voyaveo cobre una comisión si usted reserva. Recibe la información técnica habitual (dirección IP, navegador, página visitada). Voyaveo nunca le da su nombre ni su e-mail.</li>"
  "<li><b>Enlaces a nuestros socios.</b> Al hacer clic en un enlace de un socio, llega a su sitio, que aplica su propia política de privacidad y puede instalar sus propias cookies para saber que viene de Voyaveo. No recibimos su nombre, sus datos de contacto ni sus datos de pago: como mucho, la información de que se hizo una reserva, para calcular nuestra comisión.</li>"
  "<li><b>Redes sociales.</b> Los iconos de Instagram, TikTok, Facebook, LinkedIn y YouTube son simples enlaces: no se carga nada de estas redes si no hace clic.</li>"
  "</ul>"),
 ("¿Durante cuánto tiempo?", "<ul><li>Google Analytics: cookies de 13 meses como máximo; datos de medición conservados 14 meses como máximo.</li><li>Mensajes y solicitudes: el tiempo necesario para responder y, después, 3 años como máximo desde nuestro último intercambio.</li><li>Carta Voyaveo: hasta que se dé de baja.</li><li>Preferencias del navegador: hasta que las borre.</li></ul>"),
 ("¿Quién puede acceder?", "<p>Solo Voyaveo y los proveedores técnicos necesarios: Cloudflare (alojamiento), Travelpayouts (enlaces de socios), Google (Google Analytics si lo acepta, Gmail){api_who}{ai_who}. Algunos de estos proveedores están fuera de su país, en particular en Estados Unidos; se comprometen a proteger los datos con garantías reconocidas (cláusulas contractuales tipo, Data Privacy Framework).</p>"),
 ("Sus derechos", "<p>Puede pedir acceder, corregir o suprimir sus datos, oponerse a su uso o retirar su consentimiento en cualquier momento escribiendo a <a data-contact=\"email\" href=\"#\"></a>. Respondemos en un plazo de 30 días. También puede dirigirse a la autoridad de protección de datos de su país: la CNDP en Marruecos (cndp.ma), la AEPD en España (aepd.es) o la autoridad de su país en la Unión Europea.</p>"),
 ("Menores", "<p>Voyaveo se dirige a adultos que preparan un viaje. El sitio no está destinado a menores de 16 años y no recogemos sus datos a sabiendas. Si cree que un menor nos ha enviado información, escríbanos y la eliminaremos.</p>"),
 ("Cambios", "<p>Actualizamos esta página cuando cambia el sitio. La fecha de la última actualización figura abajo.</p>"),
], api="<li><b>Formulario de solicitud y estadísticas anónimas.</b> La información enviada con un formulario (nombre, teléfono, correo opcional, proyecto) se guarda en el archivo de seguimiento de Voyaveo (Google Sheets) solo para responderle. Voyaveo también cuenta, sin cookies y sin dirección IP, las páginas vistas y los clics hacia los socios. Base: su solicitud y nuestro interés legítimo.</li>",
 ai="<li><b>Asistente de viaje.</b> Si lo usa, sus mensajes se envían a Anthropic (modelo de IA Claude) para generar las respuestas. Voyaveo no los guarda y la conversación se borra al cerrar la pestaña. No escriba datos sensibles.</li>",
 api_who=", Google Sheets (archivo de seguimiento)", ai_who=", Anthropic (asistente de viaje)"),

"ar": dict(title="الخصوصية", h1="سياسة الخصوصية", upd="آخر تحديث:", s=[
 ("من المسؤول عن معطياتك؟", "<p>ينشر الموقع voyaveo.com من طرف Voyaveo (انظر <a href=\"mentions-legales.html\">الإشعارات القانونية</a>). لأي سؤال حول معطياتك: <a data-contact=\"email\" href=\"#\"></a>.</p>"),
 ("باختصار", "<ul><li>لا حاجة لإنشاء حساب ولا يوجد أي دفع على الموقع: تحجز وتدفع لدى الشريك الذي تختاره.</li><li>قياس الزيارات (Google Analytics) لا يعمل إلا إذا وافقت عليه.</li><li>تفضيلاتك (اللغة، العملة، الميزانية) تبقى في متصفحك.</li><li>لا نبيع معطياتك أبداً.</li></ul>"),
 ("المعطيات المستعملة ولماذا", "<ul>"
  "<li><b>عرض الموقع وحمايته.</b> تتلقى شركة الاستضافة Cloudflare المعلومات التقنية لأي زيارة لموقع ويب (عنوان IP، المتصفح، الصفحة المطلوبة) لعرض الصفحات وحماية الموقع من الهجمات. الأساس: مصلحتنا المشروعة في تشغيل موقع آمن.</li>"
  "<li><b>قياس الزيارات بموافقتك.</b> إذا نقرت على «قبول»، يحسب Google Analytics الصفحات المعروضة ومدة الزيارة ونوع الجهاز والبلد والنقرات نحو شركائنا، مع إخفاء جزء من عنوان IP. بدون موافقتك لا يتم تحميل Google Analytics. الأساس: موافقتك، ويمكنك سحبها في أي وقت من صفحة <a href=\"cookies.html\">ملفات تعريف الارتباط</a>.</li>"
  "{api}"
  "<li><b>رسالة Voyaveo.</b> إذا اشتركت، نستعمل بريدك الإلكتروني (واسمك ومدينة سفرك واهتماماتك إن ذكرتها) فقط لإرسال الرسالة إليك. كل رسالة تتضمن رابطاً لإلغاء الاشتراك. الأساس: موافقتك.</li>"
  "<li><b>الرسائل التي ترسلها إلينا</b> (البريد، واتساب، الشبكات الاجتماعية): نستعملها فقط للرد عليك. الأساس: طلبك.</li>"
  "<li><b>التفضيلات المحفوظة في متصفحك</b>: اللغة، العملة، مبالغ حاسبة الميزانية، آخر بحث. لا تُرسل إلينا.</li>"
  "<li><b>أسعار الصرف.</b> لتحويل الأسعار إلى عملتك، يحمّل متصفحك أسعار اليوم من open.er-api.com. وكما في أي اتصال، يرى هذا الموقع عنوان IP الخاص بك، دون إرسال أي معطيات أخرى.</li>"
  "{ai}"
  "<li><b>روابط الشركاء التلقائية (Travelpayouts Drive).</b> يُحمَّل في الصفحات برنامج صغير من شريكنا Travelpayouts ‏(tp-em.com). يحوّل بعض روابط السفر إلى روابط شركاء ويحسب النقرات، لكي تحصل Voyaveo على عمولة إذا حجزت. يتلقى المعلومات التقنية المعتادة (عنوان IP، المتصفح، الصفحة التي تزورها). لا تعطيه Voyaveo اسمك ولا بريدك الإلكتروني.</li>"
  "<li><b>روابط شركائنا.</b> عند النقر على رابط شريك تنتقل إلى موقعه، الذي يطبق سياسة الخصوصية الخاصة به وقد يضع ملفات تعريف ارتباط ليعرف أنك قادم من Voyaveo. لا نتلقى اسمك ولا معلومات الاتصال بك ولا معطيات الدفع، بل فقط، عند الاقتضاء، معلومة أن حجزاً قد تم لحساب عمولتنا.</li>"
  "<li><b>الشبكات الاجتماعية.</b> أيقونات Instagram وTikTok وFacebook وLinkedIn وYouTube مجرد روابط: لا يتم تحميل أي شيء من هذه الشبكات ما لم تنقر عليها.</li>"
  "</ul>"),
 ("مدة الحفظ", "<ul><li>Google Analytics: ملفات تعريف الارتباط 13 شهراً كحد أقصى، ومعطيات القياس 14 شهراً كحد أقصى.</li><li>الرسائل والطلبات: المدة اللازمة للرد، ثم 3 سنوات كحد أقصى بعد آخر تواصل.</li><li>رسالة Voyaveo: إلى أن تلغي اشتراكك.</li><li>تفضيلات المتصفح: إلى أن تمسحها.</li></ul>"),
 ("من يمكنه الاطلاع عليها؟", "<p>Voyaveo فقط ومقدمو الخدمات التقنية الضروريون: Cloudflare (الاستضافة)، Travelpayouts (روابط الشركاء)، Google (Google Analytics إذا وافقت عليه، والبريد Gmail){api_who}{ai_who}. بعض هؤلاء يوجدون خارج بلدك، خاصة في الولايات المتحدة، ويلتزمون بحماية المعطيات وفق ضمانات معترف بها (البنود التعاقدية النموذجية، إطار Data Privacy Framework).</p>"),
 ("حقوقك", "<p>يمكنك طلب الاطلاع على معطياتك أو تصحيحها أو حذفها، أو الاعتراض على استعمالها، أو سحب موافقتك في أي وقت، بمراسلتنا على <a data-contact=\"email\" href=\"#\"></a>. نرد خلال 30 يوماً. ويمكنك أيضاً اللجوء إلى سلطة حماية المعطيات في بلدك: اللجنة الوطنية لمراقبة حماية المعطيات ذات الطابع الشخصي (CNDP) في المغرب (cndp.ma)، أو السلطة المختصة في بلدك.</p>"),
 ("الأطفال", "<p>يتوجه Voyaveo إلى البالغين الذين يحضّرون لسفر. الموقع غير موجه للأطفال دون 16 سنة، ولا نجمع معطياتهم عن علم. إذا كنت تعتقد أن طفلاً أرسل إلينا معلومات، راسلنا وسنحذفها.</p>"),
 ("التعديلات", "<p>نحدّث هذه الصفحة عندما يتغير الموقع. تاريخ آخر تحديث مذكور أدناه.</p>"),
], api="<li><b>استمارة الطلب والإحصاءات المجهولة.</b> المعلومات المرسلة عبر استمارة (الاسم، الهاتف، البريد الاختياري، المشروع) تُحفظ في ملف متابعة Voyaveo (Google Sheets) فقط للرد عليك. كما تحسب Voyaveo، دون ملفات تعريف ارتباط ودون عنوان IP، الصفحات المعروضة والنقرات نحو الشركاء. الأساس: طلبك ومصلحتنا المشروعة.</li>",
 ai="<li><b>مساعد السفر.</b> إذا استعملته، تُرسل رسائلك إلى Anthropic (نموذج الذكاء الاصطناعي Claude) لتوليد الإجابات. لا تحفظها Voyaveo، وتُمحى المحادثة عند إغلاق الصفحة. لا تكتب فيها معطيات حساسة.</li>",
 api_who="، Google Sheets (ملف المتابعة)", ai_who="، Anthropic (مساعد السفر)"),
}

# ---------------------------------------------------------------- cookies
# (nom, fournisseur, rôle, durée, avec accord ?)
CK = {
"fr": dict(title="Cookies", h1="Politique de cookies", upd="Dernière mise à jour :",
 intro="<p>Un cookie (ou « stockage local ») est un petit fichier que le site enregistre dans votre navigateur. Voyaveo en utilise très peu : ceux qui sont nécessaires au fonctionnement du site, et ceux de Google Analytics <b>uniquement si vous l'acceptez</b>.</p>",
 cols=("Nom", "Fournisseur", "À quoi il sert", "Durée"),
 need_h="Nécessaires au site (sans accord)", need_p="Ils restent dans votre navigateur et ne sont envoyés à personne.",
 rows_need=[("voyaveo-consent", "Voyaveo", "Mémoriser votre choix sur la mesure d'audience", "Jusqu'à ce que vous le changiez"),
            ("voyaveo-lang, voyaveo-cur", "Voyaveo", "Mémoriser votre langue et votre devise", "Jusqu'à ce que vous les effaciez"),
            ("voyaveo-rates", "Voyaveo", "Garder les taux de change du jour", "24 heures (mis à jour)"),
            ("voyaveo-budget, voyaveo_last_search", "Voyaveo", "Garder vos montants du calculateur et votre dernière recherche", "Jusqu'à ce que vous les effaciez"),
            ("voyaveo-plan, voyaveo_ho", "Voyaveo", "Garder une recherche pendant la visite", "Jusqu'à la fermeture de l'onglet"),
            ("__cf_bm (éventuel)", "Cloudflare", "Protéger le site contre les robots", "30 minutes")],
 opt_h="Mesure d'audience (seulement avec votre accord)", opt_p="Déposés seulement si vous cliquez sur « Accepter ».",
 rows_opt=[("_ga, _ga_NJN69WMPJN", "Google Analytics (Google)", "Compter les visites de façon anonymisée", "13 mois")],
 part_h="Sites de nos partenaires", part_p="Quand vous cliquez sur un lien partenaire (vols, hôtels, activités…), vous quittez Voyaveo. Le partenaire peut alors déposer ses propres cookies sur son site, notamment pour savoir que vous venez de Voyaveo. Consultez sa politique de cookies. Sur nos pages, le script Travelpayouts Drive (tp-em.com) sert à créer les liens partenaires et à compter les clics ; il peut enregistrer un identifiant technique dans votre navigateur pour attribuer une réservation à Voyaveo.",
 ch_h="Changer d'avis", ch_p="Vous pouvez accepter ou refuser la mesure d'audience à tout moment. Si vous refusez, les cookies Google Analytics sont supprimés.",
 btn="Modifier mon choix sur les cookies", state=("Votre choix actuel :", "accepté", "refusé", "pas encore choisi"),
 browser="<p>Vous pouvez aussi effacer les cookies et le stockage local dans les réglages de votre navigateur.</p>"),
"en": dict(title="Cookies", h1="Cookie policy", upd="Last updated:",
 intro="<p>A cookie (or \"local storage\") is a small file the site saves in your browser. Voyaveo uses very few: those needed for the site to work, and Google Analytics cookies <b>only if you accept them</b>.</p>",
 cols=("Name", "Provider", "Purpose", "Duration"),
 need_h="Needed for the site (no consent required)", need_p="They stay in your browser and are not sent to anyone.",
 rows_need=[("voyaveo-consent", "Voyaveo", "Remember your audience-measurement choice", "Until you change it"),
            ("voyaveo-lang, voyaveo-cur", "Voyaveo", "Remember your language and currency", "Until you clear them"),
            ("voyaveo-rates", "Voyaveo", "Keep today's exchange rates", "24 hours (refreshed)"),
            ("voyaveo-budget, voyaveo_last_search", "Voyaveo", "Keep your calculator amounts and last search", "Until you clear them"),
            ("voyaveo-plan, voyaveo_ho", "Voyaveo", "Keep a search during your visit", "Until you close the tab"),
            ("__cf_bm (possible)", "Cloudflare", "Protect the site from bots", "30 minutes")],
 opt_h="Audience measurement (only with your consent)", opt_p="Set only if you click \"Accept\".",
 rows_opt=[("_ga, _ga_NJN69WMPJN", "Google Analytics (Google)", "Count visits in anonymised form", "13 months")],
 part_h="Our partners' sites", part_p="When you click a partner link (flights, hotels, activities…), you leave Voyaveo. The partner may then set its own cookies on its site, in particular to know you came from Voyaveo. See its cookie policy. On our pages, the Travelpayouts Drive script (tp-em.com) creates partner links and counts clicks; it may store a technical identifier in your browser to credit a booking to Voyaveo.",
 ch_h="Change your mind", ch_p="You can accept or refuse audience measurement at any time. If you refuse, Google Analytics cookies are deleted.",
 btn="Change my cookie choice", state=("Your current choice:", "accepted", "refused", "not chosen yet"),
 browser="<p>You can also clear cookies and local storage in your browser settings.</p>"),
"es": dict(title="Cookies", h1="Política de cookies", upd="Última actualización:",
 intro="<p>Una cookie (o «almacenamiento local») es un pequeño archivo que el sitio guarda en su navegador. Voyaveo usa muy pocas: las necesarias para que el sitio funcione y las de Google Analytics <b>solo si las acepta</b>.</p>",
 cols=("Nombre", "Proveedor", "Para qué sirve", "Duración"),
 need_h="Necesarias para el sitio (sin consentimiento)", need_p="Se quedan en su navegador y no se envían a nadie.",
 rows_need=[("voyaveo-consent", "Voyaveo", "Recordar su elección sobre la medición de audiencia", "Hasta que la cambie"),
            ("voyaveo-lang, voyaveo-cur", "Voyaveo", "Recordar su idioma y su moneda", "Hasta que las borre"),
            ("voyaveo-rates", "Voyaveo", "Guardar los tipos de cambio del día", "24 horas (se actualiza)"),
            ("voyaveo-budget, voyaveo_last_search", "Voyaveo", "Guardar sus importes de la calculadora y su última búsqueda", "Hasta que las borre"),
            ("voyaveo-plan, voyaveo_ho", "Voyaveo", "Guardar una búsqueda durante la visita", "Hasta cerrar la pestaña"),
            ("__cf_bm (posible)", "Cloudflare", "Proteger el sitio contra robots", "30 minutos")],
 opt_h="Medición de audiencia (solo con su consentimiento)", opt_p="Solo se instalan si hace clic en «Aceptar».",
 rows_opt=[("_ga, _ga_NJN69WMPJN", "Google Analytics (Google)", "Contar las visitas de forma anonimizada", "13 meses")],
 part_h="Sitios de nuestros socios", part_p="Al hacer clic en un enlace de un socio (vuelos, hoteles, actividades…), sale de Voyaveo. El socio puede instalar sus propias cookies en su sitio, en particular para saber que viene de Voyaveo. Consulte su política de cookies. En nuestras páginas, el script Travelpayouts Drive (tp-em.com) crea los enlaces de socios y cuenta los clics; puede guardar un identificador técnico en su navegador para atribuir una reserva a Voyaveo.",
 ch_h="Cambiar de opinión", ch_p="Puede aceptar o rechazar la medición de audiencia en cualquier momento. Si la rechaza, se eliminan las cookies de Google Analytics.",
 btn="Cambiar mi elección de cookies", state=("Su elección actual:", "aceptada", "rechazada", "todavía sin elegir"),
 browser="<p>También puede borrar las cookies y el almacenamiento local en los ajustes de su navegador.</p>"),
"ar": dict(title="ملفات تعريف الارتباط", h1="سياسة ملفات تعريف الارتباط", upd="آخر تحديث:",
 intro="<p>ملف تعريف الارتباط (أو «التخزين المحلي») ملف صغير يحفظه الموقع في متصفحك. يستعمل Voyaveo عدداً قليلاً جداً منها: الضرورية لعمل الموقع، وملفات Google Analytics <b>فقط إذا وافقت عليها</b>.</p>",
 cols=("الاسم", "المزوّد", "الغرض", "المدة"),
 need_h="ضرورية للموقع (دون موافقة)", need_p="تبقى في متصفحك ولا تُرسل إلى أي جهة.",
 rows_need=[("voyaveo-consent", "Voyaveo", "حفظ اختيارك بشأن قياس الزيارات", "إلى أن تغيّره"),
            ("voyaveo-lang, voyaveo-cur", "Voyaveo", "حفظ لغتك وعملتك", "إلى أن تمسحها"),
            ("voyaveo-rates", "Voyaveo", "حفظ أسعار الصرف لليوم", "24 ساعة (تُحدَّث)"),
            ("voyaveo-budget, voyaveo_last_search", "Voyaveo", "حفظ مبالغ الحاسبة وآخر بحث", "إلى أن تمسحها"),
            ("voyaveo-plan, voyaveo_ho", "Voyaveo", "حفظ بحث خلال الزيارة", "إلى إغلاق الصفحة"),
            ("__cf_bm (محتمل)", "Cloudflare", "حماية الموقع من الروبوتات", "30 دقيقة")],
 opt_h="قياس الزيارات (فقط بموافقتك)", opt_p="لا تُوضع إلا إذا نقرت على «قبول».",
 rows_opt=[("_ga, _ga_NJN69WMPJN", "Google Analytics (Google)", "حساب الزيارات بشكل مجهول", "13 شهراً")],
 part_h="مواقع شركائنا", part_p="عند النقر على رابط شريك (طيران، فنادق، أنشطة…) تغادر Voyaveo. وقد يضع الشريك ملفاته الخاصة على موقعه، خاصة ليعرف أنك قادم من Voyaveo. اطلع على سياسته الخاصة. في صفحاتنا، يُنشئ برنامج Travelpayouts Drive ‏(tp-em.com) روابط الشركاء ويحسب النقرات، وقد يحفظ معرّفًا تقنيًا في متصفحك لنسب الحجز إلى Voyaveo.",
 ch_h="تغيير رأيك", ch_p="يمكنك قبول قياس الزيارات أو رفضه في أي وقت. إذا رفضت، تُحذف ملفات Google Analytics.",
 btn="تعديل اختياري بشأن ملفات تعريف الارتباط", state=("اختيارك الحالي:", "مقبول", "مرفوض", "لم يُحدَّد بعد"),
 browser="<p>يمكنك أيضاً مسح ملفات تعريف الارتباط والتخزين المحلي من إعدادات متصفحك.</p>"),
}


def privacy_page(lang, api=False, ai=False):
    t = PRIV[lang]
    body = ""
    for h, p in t["s"]:
        p = p.replace("{api}", t["api"] if api else "").replace("{ai}", t["ai"] if ai else "")
        p = p.replace("{api_who}", t["api_who"] if api else "").replace("{ai_who}", t["ai_who"] if ai else "")
        body += f"<h2>{h}</h2>{p}"
    body += f'<p class="small">{t["upd"]} {MISE_A_JOUR[lang]}</p>'
    return (t["title"], t["h1"], body)


def cookies_page(lang):
    t = CK[lang]
    def table(rows):
        head = "".join(f'<th scope="col">{c}</th>' for c in t["cols"])
        trs = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
        return f'<div class="tblwrap"><table class="ck"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>'
    st = t["state"]
    body = (t["intro"]
            + f'<h2>{t["need_h"]}</h2><p>{t["need_p"]}</p>' + table(t["rows_need"])
            + f'<h2>{t["opt_h"]}</h2><p>{t["opt_p"]}</p>' + table(t["rows_opt"])
            + f'<h2>{t["part_h"]}</h2><p>{t["part_p"]}</p>'
            + f'<h2>{t["ch_h"]}</h2><p>{t["ch_p"]}</p>'
            + f'<p>{st[0]} <b data-consent-state data-yes="{st[1]}" data-no="{st[2]}" data-none="{st[3]}">{st[3]}</b></p>'
            + f'<p><button type="button" class="btn" data-consent-reset>{t["btn"]}</button></p>'
            + t["browser"]
            + f'<p class="small">{t["upd"]} {MISE_A_JOUR[lang]}</p>')
    return (t["title"], t["h1"], body)
