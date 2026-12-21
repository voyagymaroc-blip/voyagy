# Pages Vols et Hôtels (inspirées de Tyara.ma et Hotelo.ma), même moteur de recherche en carte que la page Croisières
import json
from travel_data import DEST, COUNTRY
from content_tools import T
import os as _os
_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "img")
def has_img(n):
    return bool(n) and _os.path.exists(_os.path.join(_IMG, n + ".jpg"))

LI = {"fr": 0, "ar": 1, "en": 2, "es": 3}

X = {
    # ---------- Vols
    "v_crumb": ("Vols", "رحلات الطيران", "Flights", "Vuelos"),
    "v_h1": ("Billets d'avion vers le monde entier", "تذاكر الطيران إلى كل أنحاء العالم", "Flights worldwide", "Vuelos a todo el mundo"),
    "v_sub": ("Comparez compagnies régulières et low cost, au départ du Maroc ou de n'importe quelle ville, puis réservez chez le partenaire de votre choix.",
              "قارن بين الشركات النظامية والمنخفضة التكلفة، انطلاقاً من المغرب أو من أي مدينة أخرى، ثم احجز لدى الشريك الذي تختاره.",
              "Compare full-service and low-cost airlines, from Morocco or any other city, then book with the partner of your choice.",
              "Compare aerolíneas regulares y low cost, desde Marruecos o desde cualquier otra ciudad, y reserve con el socio que prefiera."),
    "v_card": ("Trouvez votre vol", "اعثر على رحلتك", "Find your flight", "Encuentre su vuelo"),
    "v_st": (["aéroports marocains", "destinations suggérées", "itinéraires populaires", "DH de frais Voyaveo"],
             ["مطارات مغربية", "وجهة مقترحة", "مسارات شائعة", "درهم رسوم Voyaveo"],
             ["Moroccan airports", "suggested destinations", "popular routes", "MAD in Voyaveo fees"],
             ["aeropuertos marroquíes", "destinos sugeridos", "rutas populares", "MAD de comisión Voyaveo"]),
    "v_nav": (["Vols populaires", "Par aéroport", "Conseils", "FAQ"], ["رحلات شائعة", "حسب المطار", "نصائح", "أسئلة"],
              ["Popular flights", "By airport", "Tips", "FAQ"], ["Vuelos populares", "Por aeropuerto", "Consejos", "FAQ"]),
    "v_pop_p": ("Quelques recherches fréquentes du moment. Horaires et prix du moment chez notre partenaire Aviasales.",
                "بعض عمليات البحث الشائعة حالياً. المواعيد والأسعار الحالية لدى شريكنا Aviasales.",
                "Some of the most searched routes right now. Current times and prices with our partner Aviasales.",
                "Algunas de las búsquedas más frecuentes del momento. Horarios y precios actuales con nuestro socio Aviasales."),
    "v_airhelp": (("Vol retardé, annulé ou surbooké ? Selon votre trajet, vous avez peut-être droit à une indemnité. AirHelp vérifie votre dossier et s'occupe des démarches.", "Vérifier mon vol sur AirHelp"), ("رحلتك تأخرت أو أُلغيت أو بيعت مقاعدها بالزيادة؟ حسب مسارك، قد يحق لك تعويض. يتحقق AirHelp من ملفك ويتولى الإجراءات.", "تحقق من رحلتي على AirHelp"), ("Flight delayed, cancelled or overbooked? Depending on your route, you may be entitled to compensation. AirHelp checks your case and handles the paperwork.", "Check my flight on AirHelp"), ("¿Vuelo retrasado, cancelado o con overbooking? Según su trayecto, quizá tenga derecho a una compensación. AirHelp revisa su caso y se ocupa de los trámites.", "Comprobar mi vuelo en AirHelp")),
    "v_kiwi": (("Envie d'une autre idée de trajet ? Kiwi.com combine plusieurs compagnies pour des itinéraires originaux.", "Comparer aussi sur Kiwi.com"),
               ("تبحث عن فكرة مسار أخرى؟ يجمع Kiwi.com بين عدة شركات طيران لمسارات مبتكرة.", "قارن أيضاً على Kiwi.com"),
               ("Looking for another route idea? Kiwi.com combines several airlines into creative itineraries.", "Also compare on Kiwi.com"),
               ("¿Busca otra idea de ruta? Kiwi.com combina varias aerolíneas en itinerarios originales.", "Comparar también en Kiwi.com")),
    "v_ap_h": ("Partir de votre aéroport", "انطلق من مطارك", "Fly from your airport", "Salga desde su aeropuerto"),
    "v_ap_p": ("Huit aéroports marocains ont des vols internationaux. Choisissez le vôtre : les destinations proposées lancent la recherche en un clic.",
               "ثمانية مطارات مغربية تقدم رحلات دولية. اختر مطارك: الوجهات المقترحة تطلق البحث بنقرة واحدة.",
               "Eight Moroccan airports have international flights. Pick yours: each suggested destination starts a search in one click.",
               "Ocho aeropuertos marroquíes tienen vuelos internacionales. Elija el suyo: cada destino sugerido lanza la búsqueda con un clic."),
    "v_ap_btn": ("Partir de cet aéroport", "الانطلاق من هذا المطار", "Fly from this airport", "Salir de este aeropuerto"),
    "v_tip_h": ("Payer moins cher son billet", "كيف تدفع أقل على تذكرتك", "Pay less for your ticket", "Pagar menos por su billete"),
    "v_tips": ([("Soyez souple sur les dates", "Décaler le départ d'un ou deux jours, surtout en milieu de semaine, change souvent le prix."),
                ("Réservez tôt pour les vacances", "Pour l'été, l'Aïd et les fêtes de fin d'année, les places bon marché partent en premier."),
                ("Regardez les bagages inclus", "Un billet low cost sans valise peut coûter plus cher qu'un vol régulier une fois le bagage ajouté."),
                ("Comparez les aéroports", "Partir de Rabat, Tanger ou Marrakech plutôt que Casablanca peut ouvrir d'autres compagnies."),
                ("Pesez les escales", "Une escale à Istanbul, Madrid ou Doha coûte parfois bien moins cher qu'un vol direct."),
                ("Vérifiez le visa avant de payer", "Le visa de la destination, et parfois celui de l'escale, doit être réglé avant le départ.")],
               [("كن مرناً في التواريخ", "تأخير السفر يوماً أو يومين، خصوصاً وسط الأسبوع، يغيّر السعر في الغالب."),
                ("احجز مبكراً للعطل", "في الصيف والعيد وعطلة آخر السنة تنفد المقاعد الرخيصة أولاً."),
                ("انتبه للأمتعة المشمولة", "تذكرة منخفضة التكلفة بلا حقيبة قد تصبح أغلى من رحلة نظامية بعد إضافة الأمتعة."),
                ("قارن بين المطارات", "الانطلاق من الرباط أو طنجة أو مراكش بدل الدار البيضاء قد يفتح شركات أخرى."),
                ("فكّر في التوقف", "التوقف في إسطنبول أو مدريد أو الدوحة قد يكون أرخص بكثير من رحلة مباشرة."),
                ("تحقق من التأشيرة قبل الدفع", "تأشيرة الوجهة، وأحياناً تأشيرة بلد التوقف، يجب ترتيبها قبل السفر.")],
               [("Be flexible on dates", "Moving your departure by a day or two, especially midweek, often changes the price."),
                ("Book early for holidays", "For summer, Eid and year-end holidays, the cheap seats go first."),
                ("Check the included baggage", "A low-cost fare without a suitcase can end up dearer than a regular flight once baggage is added."),
                ("Compare airports", "Leaving from Rabat, Tangier or Marrakech instead of Casablanca can open up other airlines."),
                ("Consider stopovers", "A stop in Istanbul, Madrid or Doha is sometimes much cheaper than a direct flight."),
                ("Check the visa before paying", "The destination visa, and sometimes the transit one, must be sorted before you leave.")],
               [("Sea flexible con las fechas", "Mover la salida uno o dos días, sobre todo entre semana, suele cambiar el precio."),
                ("Reserve pronto en vacaciones", "En verano, el Aíd y fin de año, las plazas baratas se agotan primero."),
                ("Mire el equipaje incluido", "Un billete low cost sin maleta puede salir más caro que un vuelo regular al añadir el equipaje."),
                ("Compare aeropuertos", "Salir de Rabat, Tánger o Marrakech en lugar de Casablanca puede abrir otras aerolíneas."),
                ("Valore las escalas", "Una escala en Estambul, Madrid o Doha a veces cuesta mucho menos que un vuelo directo."),
                ("Compruebe el visado antes de pagar", "El visado del destino, y a veces el de la escala, debe tramitarse antes de salir.")]),
    "v_prep_h": ("Avant de réserver", "قبل الحجز", "Before you book", "Antes de reservar"),
    "v_prep": ([("visa.html", "Visa : les règles par pays"), ("budget.html", "Calculer le budget du voyage"), ("avant-de-partir.html", "Assurance, eSIM et transport"), ("destinations.html", "Où partir selon la saison")],
               [("visa.html", "التأشيرة: القواعد حسب البلد"), ("budget.html", "احسب ميزانية الرحلة"), ("avant-de-partir.html", "التأمين وشريحة eSIM والتنقل"), ("destinations.html", "إلى أين تسافر حسب الموسم")],
               [("visa.html", "Visa rules by country"), ("budget.html", "Work out the trip budget"), ("avant-de-partir.html", "Insurance, eSIM and transport"), ("destinations.html", "Where to go by season")],
               [("visa.html", "Visado: normas por país"), ("budget.html", "Calcular el presupuesto"), ("avant-de-partir.html", "Seguro, eSIM y transporte"), ("destinations.html", "Adónde ir según la temporada")]),
    "v_faq": ([("Voyaveo vend-il des billets d'avion ?", "Non. Voyaveo compare et vous oriente : la réservation et le paiement se font sur le site de la compagnie ou de l'agence choisie, qui vous envoie le billet."),
               ("Comment trouver un billet pas cher depuis Casablanca ?", "Lancez une recherche avec des dates souples, comparez vols directs et avec escale, et regardez aussi les départs de Rabat ou Marrakech."),
               ("Peut-on trouver des vols low cost depuis le Maroc ?", "Oui. La recherche affiche les compagnies low cost et régulières ensemble ; vérifiez bien les bagages inclus avant de comparer les prix."),
               ("Aller simple ou aller-retour ?", "Les deux sont possibles dans le formulaire. Comparez les deux : un aller-retour est parfois moins cher que deux allers simples."),
               ("Comment modifier ou annuler ma réservation ?", "Contactez directement la compagnie ou l'agence où vous avez payé : c'est elle qui gère le billet et ses conditions."),
               ("Comment bien préparer mon voyage ?", "Comparez les vols ici, puis utilisez nos outils gratuits : règles de visa, calculateur de budget et idées de destinations. La réservation se fait en toute simplicité chez le partenaire choisi.")],
              [("هل تبيع Voyaveo تذاكر الطيران؟", "لا. Voyaveo تقارن وترشدك: الحجز والدفع يتمّان على موقع شركة الطيران أو الوكالة التي تختارها، وهي التي ترسل لك التذكرة."),
               ("كيف أجد تذكرة رخيصة من الدار البيضاء؟", "ابحث بتواريخ مرنة، وقارن بين الرحلات المباشرة وذات التوقف، وانظر أيضاً إلى الرحلات من الرباط أو مراكش."),
               ("هل توجد رحلات منخفضة التكلفة من المغرب؟", "نعم. يعرض البحث الشركات المنخفضة التكلفة والنظامية معاً؛ تحقق من الأمتعة المشمولة قبل مقارنة الأسعار."),
               ("ذهاب فقط أم ذهاب وعودة؟", "كلاهما متاح في النموذج. قارن بينهما: الذهاب والعودة أرخص أحياناً من تذكرتي ذهاب."),
               ("كيف أعدّل حجزي أو ألغيه؟", "تواصل مباشرة مع شركة الطيران أو الوكالة التي دفعت لها: هي التي تدير التذكرة وشروطها."),
               ("كيف أحضّر رحلتي جيداً؟", "قارن الرحلات هنا، ثم استخدم أدواتنا المجانية: قواعد التأشيرة وحاسبة الميزانية وأفكار الوجهات. يتم الحجز بكل بساطة لدى الشريك الذي تختاره.")],
              [("Does Voyaveo sell plane tickets?", "No. Voyaveo compares and guides you: booking and payment happen on the website of the airline or agency you choose, which sends you the ticket."),
               ("How do I find a cheap ticket from Casablanca?", "Search with flexible dates, compare direct and one-stop flights, and also look at departures from Rabat or Marrakech."),
               ("Are there low-cost flights from Morocco?", "Yes. The search shows low-cost and full-service airlines together; check the included baggage before comparing prices."),
               ("One way or return?", "Both are available in the form. Compare them: a return is sometimes cheaper than two one-way tickets."),
               ("How do I change or cancel my booking?", "Contact the airline or agency you paid directly: they manage the ticket and its conditions."),
               ("How do I prepare my trip well?", "Compare flights here, then use our free tools: visa rules, budget calculator and destination ideas. Booking is simple, directly with the partner you choose.")],
              [("¿Voyaveo vende billetes de avión?", "No. Voyaveo compara y le orienta: la reserva y el pago se hacen en la web de la aerolínea o agencia elegida, que le envía el billete."),
               ("¿Cómo encontrar un billete barato desde Casablanca?", "Busque con fechas flexibles, compare vuelos directos y con escala, y mire también salidas desde Rabat o Marrakech."),
               ("¿Hay vuelos low cost desde Marruecos?", "Sí. La búsqueda muestra aerolíneas low cost y regulares juntas; compruebe el equipaje incluido antes de comparar precios."),
               ("¿Solo ida o ida y vuelta?", "Ambos están en el formulario. Compárelos: una ida y vuelta a veces sale más barata que dos solo ida."),
               ("¿Cómo modifico o cancelo mi reserva?", "Contacte directamente con la aerolínea o agencia donde pagó: ella gestiona el billete y sus condiciones."),
               ("¿Cómo preparar bien mi viaje?", "Compare vuelos aquí y use nuestras herramientas gratuitas: normas de visado, calculadora de presupuesto e ideas de destinos. La reserva se hace de forma sencilla con el socio que elija.")]),
    "faq_h": ("Questions fréquentes", "أسئلة شائعة", "Frequently asked questions", "Preguntas frecuentes"),
    "faq_p": ("Comparez et décidez à votre rythme : nos outils gratuits vous aident à chaque étape.", "قارن وقرّر على راحتك: أدواتنا المجانية ترافقك في كل خطوة.",
              "Compare and decide at your own pace: our free tools help you at every step.", "Compare y decida a su ritmo: nuestras herramientas gratuitas le ayudan en cada paso."),
    "faq_b": ("Calculer mon budget", "احسب ميزانيتي", "Work out my budget", "Calcular mi presupuesto"),
    # ---------- Hôtels
    "h_title": ("Hôtels pas chers au Maroc et dans le monde : riads, Omra, plage | Voyaveo", "فنادق رخيصة في المغرب والعالم: رياضات، عمرة، شاطئ | Voyaveo",
                "Cheap hotels in Morocco and worldwide: riads, Umrah, beach | Voyaveo", "Hoteles baratos en Marruecos y el mundo: riads, Umrah, playa | Voyaveo"),
    "h_desc": ("Comparez les hôtels de Marrakech, La Mecque, Istanbul, Paris ou Dubaï : prix du moment, annulation, avis, puis réservez chez Booking.com.",
               "قارن فنادق مراكش ومكة وإسطنبول وباريس ودبي: الأسعار الحالية والإلغاء والآراء، ثم احجز عبر Booking.com.",
               "Compare hotels in Marrakech, Mecca, Istanbul, Paris or Dubai: current prices, cancellation, reviews, then book on Booking.com.",
               "Compare hoteles en Marrakech, La Meca, Estambul, París o Dubái: precios actuales, cancelación, opiniones, y reserve en Booking.com."),
    "h_crumb": ("Hôtels", "الفنادق", "Hotels", "Hoteles"),
    "h_h1": ("Réservez votre hôtel, partout dans le monde", "احجز فندقك في أي مكان في العالم", "Book your hotel, anywhere in the world", "Reserve su hotel en cualquier parte del mundo"),
    "h_sub": ("De Marrakech à Istanbul, de La Mecque à Paris : comparez hôtels, riads et appartements, puis réservez chez Booking.com.",
              "من مراكش إلى إسطنبول، ومن مكة إلى باريس: قارن الفنادق والرياضات والشقق، ثم احجز عبر Booking.com.",
              "From Marrakech to Istanbul, from Mecca to Paris: compare hotels, riads and apartments, then book on Booking.com.",
              "De Marrakech a Estambul, de La Meca a París: compare hoteles, riads y apartamentos, y reserve en Booking.com."),
    "h_card": ("Trouvez votre hôtel", "اعثر على فندقك", "Find your hotel", "Encuentre su hotel"),
    "h_pop": ("Villes populaires :", "مدن شائعة:", "Popular cities:", "Ciudades populares:"),
    "h_trust": (["Prix comparés en direct", "Annulation gratuite sur de nombreuses offres", "Réservation sécurisée chez Booking.com"],
                ["أسعار مقارنة مباشرة", "إلغاء مجاني في عروض كثيرة", "حجز آمن عبر Booking.com"],
                ["Live price comparison", "Free cancellation on many offers", "Secure booking on Booking.com"],
                ["Precios comparados en directo", "Cancelación gratuita en muchas ofertas", "Reserva segura en Booking.com"]),
    "h_st": (["villes à la une", "fiches destination", "DH de frais Voyaveo"], ["مدينة مميزة", "دليل وجهة", "درهم رسوم Voyaveo"],
             ["featured cities", "destination guides", "MAD in Voyaveo fees"], ["ciudades destacadas", "fichas de destino", "MAD de comisión Voyaveo"]),
    "h_nav": (["Villes", "Par envie", "Conseils", "FAQ"], ["المدن", "حسب الرغبة", "نصائح", "أسئلة"], ["Cities", "By trip type", "Tips", "FAQ"], ["Ciudades", "Por tipo de viaje", "Consejos", "FAQ"]),
    "h_city_h": ("Où dormirez-vous ?", "أين ستقيم؟", "Where will you stay?", "¿Dónde dormirá?"),
    "h_city_p": ("Touchez une ville pour voir ses hôtels disponibles et leurs prix du moment.", "اضغط على مدينة لرؤية فنادقها المتاحة وأسعارها الحالية.",
                 "Tap a city to see its available hotels and current prices.", "Toque una ciudad para ver sus hoteles disponibles y precios actuales."),
    "h_see": ("Voir les hôtels · Booking.com", "عرض الفنادق · Booking.com", "See hotels · Booking.com", "Ver hoteles · Booking.com"),
    "h_note": ("Résultats et réservation chez Booking.com, dans un nouvel onglet : vos dates et voyageurs sont déjà remplis.",
               "النتائج والحجز لدى Booking.com في علامة تبويب جديدة: تواريخك وعدد المسافرين مُعبّأة مسبقاً.",
               "Results and booking on Booking.com, in a new tab: your dates and travellers are already filled in.",
               "Resultados y reserva en Booking.com, en una pestaña nueva: sus fechas y viajeros ya están rellenados."),
    "h_more": ("Autres villes demandées", "مدن أخرى مطلوبة", "Other popular cities", "Otras ciudades solicitadas"),
    "h_env_h": ("Un hôtel pour chaque voyage", "فندق لكل رحلة", "A hotel for every trip", "Un hotel para cada viaje"),
    "h_env_p": ("Choisissez le type de séjour : la recherche s'ouvre sur la ville la plus demandée.", "اختر نوع الإقامة: يفتح البحث على المدينة الأكثر طلباً.",
                "Pick the kind of stay: the search opens on the most requested city.", "Elija el tipo de estancia: la búsqueda se abre en la ciudad más solicitada."),
    "h_env": ([("Riads et maisons d'hôtes", "Marrakech, Fès, Chefchaouen"), ("Près du Haram pour la Omra", "La Mecque et Médine"), ("Hôtels en bord de mer", "Agadir, Antalya, Dubaï"), ("City break en centre-ville", "Istanbul, Paris, Madrid")],
              [("رياضات ودور ضيافة", "مراكش، فاس، شفشاون"), ("قرب الحرم للعمرة", "مكة والمدينة"), ("فنادق على البحر", "أكادير، أنطاليا، دبي"), ("عطلة قصيرة وسط المدينة", "إسطنبول، باريس، مدريد")],
              [("Riads and guesthouses", "Marrakech, Fez, Chefchaouen"), ("Near the Haram for Umrah", "Mecca and Medina"), ("Seaside hotels", "Agadir, Antalya, Dubai"), ("City-centre breaks", "Istanbul, Paris, Madrid")],
              [("Riads y casas de huéspedes", "Marrakech, Fez, Chefchaouen"), ("Cerca del Haram para la Umrah", "La Meca y Medina"), ("Hoteles junto al mar", "Agadir, Antalya, Dubái"), ("Escapadas al centro", "Estambul, París, Madrid")]),
    "h_tip_h": ("Bien choisir son hôtel", "كيف تختار فندقك جيداً", "Choosing the right hotel", "Elegir bien su hotel"),
    "h_tips": ([("Regardez l'annulation", "Préférez une offre avec annulation gratuite tant que vos vols et votre visa ne sont pas confirmés."),
                ("Vérifiez l'emplacement", "Sur la carte, comparez la distance à la médina, au Haram, à la plage ou au métro."),
                ("Lisez les avis récents", "Les commentaires des derniers mois disent plus que la note globale."),
                ("Comptez les taxes", "La taxe de séjour et certains frais se paient parfois sur place : lisez le détail du prix."),
                ("Petit-déjeuner inclus ?", "Comparez le prix avec et sans : en ville, il est souvent moins cher dehors."),
                ("Gardez la confirmation", "Conservez l'e-mail de réservation : il peut être demandé pour le visa ou à la frontière.")],
               [("انتبه لشروط الإلغاء", "فضّل عرضاً بإلغاء مجاني ما دامت رحلتك وتأشيرتك غير مؤكدتين."),
                ("تحقق من الموقع", "قارن على الخريطة المسافة إلى المدينة القديمة أو الحرم أو الشاطئ أو المترو."),
                ("اقرأ الآراء الحديثة", "تعليقات الأشهر الأخيرة تقول أكثر من التقييم العام."),
                ("احسب الضرائب", "ضريبة الإقامة وبعض الرسوم تُدفع أحياناً في الفندق: اقرأ تفاصيل السعر."),
                ("هل الفطور مشمول؟", "قارن السعر مع الفطور وبدونه: في المدن يكون غالباً أرخص خارج الفندق."),
                ("احتفظ بالتأكيد", "احتفظ برسالة الحجز: قد تُطلب للتأشيرة أو عند الحدود.")],
               [("Check the cancellation", "Prefer an offer with free cancellation until your flights and visa are confirmed."),
                ("Check the location", "On the map, compare the distance to the medina, the Haram, the beach or the metro."),
                ("Read recent reviews", "Comments from the last few months say more than the overall score."),
                ("Count the taxes", "City tax and some fees are sometimes paid on site: read the price breakdown."),
                ("Breakfast included?", "Compare the price with and without: in cities it is often cheaper outside."),
                ("Keep the confirmation", "Keep the booking e-mail: it may be asked for the visa or at the border.")],
               [("Mire la cancelación", "Prefiera una oferta con cancelación gratuita mientras vuelos y visado no estén confirmados."),
                ("Compruebe la ubicación", "En el mapa, compare la distancia a la medina, el Haram, la playa o el metro."),
                ("Lea opiniones recientes", "Los comentarios de los últimos meses dicen más que la nota global."),
                ("Cuente las tasas", "La tasa turística y algunos gastos a veces se pagan allí: lea el desglose del precio."),
                ("¿Desayuno incluido?", "Compare el precio con y sin: en ciudad suele ser más barato fuera."),
                ("Guarde la confirmación", "Conserve el e-mail de reserva: pueden pedirlo para el visado o en la frontera.")]),
    "h_faq": ([("Voyaveo réserve-t-il les hôtels ?", "Non. Voyaveo vous aide à comparer ; la réservation, le paiement et la confirmation se font chez Booking.com, qui gère aussi le service client."),
               ("Peut-on payer à l'hôtel ?", "Beaucoup d'offres permettent de payer sur place ou plus tard : l'option est indiquée sur chaque chambre avant de réserver."),
               ("Comment trouver un hôtel près du Haram pour la Omra ?", "Cherchez « La Mecque » ou « Médine », puis triez par distance au centre et vérifiez la distance indiquée sur la carte."),
               ("Une réservation d'hôtel suffit-elle pour le visa ?", "Elle fait souvent partie du dossier, mais les règles changent selon le pays : vérifiez sur notre page Visa."),
               ("Comment modifier ou annuler ?", "Depuis votre confirmation Booking.com, selon les conditions de l'offre choisie.")],
              [("هل تحجز Voyaveo الفنادق؟", "لا. Voyaveo تساعدك على المقارنة؛ الحجز والدفع والتأكيد تتم عبر Booking.com التي تدير أيضاً خدمة العملاء."),
               ("هل يمكن الدفع في الفندق؟", "عروض كثيرة تتيح الدفع في الفندق أو لاحقاً: الخيار مذكور في كل غرفة قبل الحجز."),
               ("كيف أجد فندقاً قرب الحرم للعمرة؟", "ابحث عن «مكة» أو «المدينة»، ثم رتّب حسب القرب من المركز وتحقق من المسافة على الخريطة."),
               ("هل يكفي حجز الفندق للتأشيرة؟", "غالباً ما يكون جزءاً من الملف، لكن القواعد تختلف حسب البلد: تحقق في صفحة التأشيرة."),
               ("كيف أعدّل أو ألغي؟", "من رسالة تأكيد Booking.com، حسب شروط العرض المختار.")],
              [("Does Voyaveo book hotels?", "No. Voyaveo helps you compare; booking, payment and confirmation happen on Booking.com, which also runs customer service."),
               ("Can I pay at the hotel?", "Many offers let you pay on site or later: the option is shown on each room before you book."),
               ("How do I find a hotel near the Haram for Umrah?", "Search for Mecca or Medina, sort by distance from the centre and check the distance on the map."),
               ("Is a hotel booking enough for the visa?", "It is often part of the file, but the rules change by country: check our Visa page."),
               ("How do I change or cancel?", "From your Booking.com confirmation, under the conditions of the offer you chose.")],
              [("¿Voyaveo reserva hoteles?", "No. Voyaveo le ayuda a comparar; la reserva, el pago y la confirmación se hacen en Booking.com, que también gestiona la atención al cliente."),
               ("¿Se puede pagar en el hotel?", "Muchas ofertas permiten pagar allí o más tarde: la opción aparece en cada habitación antes de reservar."),
               ("¿Cómo encontrar un hotel cerca del Haram para la Umrah?", "Busque La Meca o Medina, ordene por distancia al centro y compruebe la distancia en el mapa."),
               ("¿Basta una reserva de hotel para el visado?", "Suele formar parte del expediente, pero las normas cambian según el país: compruébelo en nuestra página de Visado."),
               ("¿Cómo modifico o cancelo?", "Desde su confirmación de Booking.com, según las condiciones de la oferta elegida.")]),
    # ---------- Où partir : moteur de recherche
    "d_card": ("Trouvez votre destination", "اعثر على وجهتك", "Find your destination", "Encuentre su destino"),
    "d_v": ("Formalités", "الإجراءات", "Entry rules", "Trámites"),
    "d_v_all": ("Tous les visas", "كل التأشيرات", "All visas", "Todos los visados"),
    "cr_title": ("Crédits photos | Voyaveo", "حقوق الصور | Voyaveo", "Photo credits | Voyaveo", "Créditos fotográficos | Voyaveo"),
    "cr_h1": ("Crédits photos", "حقوق الصور", "Photo credits", "Créditos fotográficos"),
    "cr_sub": ("Les photos sous licence libre utilisées sur Voyaveo, avec leur auteur et leur licence.", "الصور ذات الترخيص الحر المستعملة في Voyaveo، مع المؤلف والترخيص.",
               "The freely licensed photos used on Voyaveo, with their author and licence.", "Las fotos con licencia libre usadas en Voyaveo, con su autor y licencia."),
    "cr_p": ("Photos issues de Wikimedia Commons, réduites pour le web. Cliquez sur un titre pour voir l'original et sa licence complète.",
             "صور من Wikimedia Commons مصغّرة للويب. اضغط على العنوان لرؤية الأصل وترخيصه الكامل.",
             "Photos from Wikimedia Commons, resized for the web. Click a title to see the original and its full licence.",
             "Fotos de Wikimedia Commons, reducidas para la web. Pulse un título para ver el original y su licencia completa."),
    "cr_by": ("par", "بواسطة", "by", "por"),
    "d_t_all": ("Toutes les envies", "كل الأنواع", "All trip types", "Todos los tipos"),
}

AIRPORTS = [  # (IATA, ville, aéroport, destinations suggérées)
    ("CMN", ("Casablanca", "الدار البيضاء", "Casablanca", "Casablanca"), "Mohammed V", ["IST", "PAR", "DXB", "JED"]),
    ("RAK", ("Marrakech", "مراكش", "Marrakech", "Marrakech"), "Menara", ["PAR", "LON", "MAD"]),
    ("RBA", ("Rabat", "الرباط", "Rabat", "Rabat"), "Rabat-Salé", ["PAR", "MAD", "BRU"]),
    ("TNG", ("Tanger", "طنجة", "Tangier", "Tánger"), "Ibn Battouta", ["MAD", "PAR", "BRU"]),
    ("FEZ", ("Fès", "فاس", "Fez", "Fez"), "Fès-Saïss", ["PAR", "MRS", "BRU"]),
    ("AGA", ("Agadir", "أكادير", "Agadir", "Agadir"), "Al Massira", ["PAR", "LON", "BRU"]),
    ("OUD", ("Oujda", "وجدة", "Oujda", "Oujda"), "Angads", ["PAR", "BRU", "MRS"]),
    ("NDR", ("Nador", "الناظور", "Nador", "Nador"), "El Aroui", ["BRU", "AMS", "PAR"]),
]
CITYN = {"IST": ("Istanbul", "إسطنبول", "Istanbul", "Estambul"), "PAR": ("Paris", "باريس", "Paris", "París"), "DXB": ("Dubaï", "دبي", "Dubai", "Dubái"),
         "JED": ("Djeddah", "جدة", "Jeddah", "Yeda"), "LON": ("Londres", "لندن", "London", "Londres"), "MAD": ("Madrid", "مدريد", "Madrid", "Madrid"),
         "BRU": ("Bruxelles", "بروكسل", "Brussels", "Bruselas"), "MRS": ("Marseille", "مرسيليا", "Marseille", "Marsella"), "AMS": ("Amsterdam", "أمستردام", "Amsterdam", "Ámsterdam")}
# Hôtels : (requête Booking, image ou None, noms)
HCITY = [("Marrakech", "marrakech", ("Marrakech", "مراكش", "Marrakech", "Marrakech")), ("Istanbul", "istanbul", ("Istanbul", "إسطنبول", "Istanbul", "Estambul")),
         ("Paris", "paris", ("Paris", "باريس", "Paris", "París")), ("Dubai", "dubai", ("Dubaï", "دبي", "Dubai", "Dubái")),
         ("Agadir", "agadir", ("Agadir", "أكادير", "Agadir", "Agadir")), ("Barcelona", "barcelone", ("Barcelone", "برشلونة", "Barcelona", "Barcelona")),
         ("Chefchaouen", "chefchaouen", ("Chefchaouen", "شفشاون", "Chefchaouen", "Chefchaouen")), ("Merzouga", "desert", ("Merzouga", "مرزوكة", "Merzouga", "Merzouga")),
         ("Mecca", None, ("La Mecque", "مكة المكرمة", "Mecca", "La Meca")), ("Medina", None, ("Médine", "المدينة المنورة", "Medina", "Medina")),
         ("Casablanca", None, ("Casablanca", "الدار البيضاء", "Casablanca", "Casablanca")), ("Tangier", None, ("Tanger", "طنجة", "Tangier", "Tánger")),
         ("Fes", None, ("Fès", "فاس", "Fez", "Fez")), ("Madrid", None, ("Madrid", "مدريد", "Madrid", "Madrid")),
         ("Cairo", None, ("Le Caire", "القاهرة", "Cairo", "El Cairo")), ("Antalya", None, ("Antalya", "أنطاليا", "Antalya", "Antalya")),
         ("London", None, ("Londres", "لندن", "London", "Londres")), ("Brussels", None, ("Bruxelles", "بروكسل", "Brussels", "Bruselas")),
         ("Malaga", None, ("Malaga", "مالقة", "Malaga", "Málaga")), ("Doha", None, ("Doha", "الدوحة", "Doha", "Doha"))]
HPOP = ["Marrakech", "Mecca", "Istanbul", "Paris"]
# Autres villes : pays et photo (si elle existe)
MORE = {"Mecca": ("SA", "la-mecque"), "Medina": ("SA", "medine"), "Casablanca": ("MA", "casablanca"), "Tangier": ("MA", "tanger"), "Fes": ("MA", "fes"),
        "Madrid": ("ES", "madrid"), "Cairo": ("EG", "le-caire"), "Antalya": ("TR", "antalya"), "London": ("GB", "londres"), "Brussels": ("BE", "bruxelles"),
        "Malaga": ("ES", "malaga"), "Doha": ("QA", "doha")}
ENV_Q = ["Marrakech", "Mecca", "Agadir", "Istanbul"]
ENV_IMG = [next((n for n in c if has_img(n)), None) for c in (("h-riad", "h-marrakech", "marrakech"), ("h-omra", "la-mecque", "medine"), ("h-mer", "h-agadir", "agadir"), ("h-city", "h-istanbul", "istanbul"))]
AP_PHOTO = {"CMN": "casablanca", "RAK": "marrakech", "RBA": "rabat", "TNG": "tanger", "FEZ": "fes", "AGA": "agadir", "OUD": "oujda", "NDR": "nador"}
# photos d'aéroport seulement si les 8 villes en ont une (grille homogène)
AP_IMG = AP_PHOTO if all(has_img(v) for v in AP_PHOTO.values()) else {}

SV = lambda d: '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + "</svg>"
I_PLANE = SV('<path d="M21 15.5v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V8.5l-8 5v2l8-2.5V18l-2 1.5V21l3.5-1 3.5 1v-1.5L13 18v-5z"/>')
I_BED = SV('<path d="M3 18V7M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="1.6"/>')
I_COMP = SV('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>')
I_PIN = SV('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>')
I_OK = SV('<path d="M5 12.5l4.5 4.5L19 7.5"/>')
ENV_ICO = [SV('<path d="M4 21V10l8-6 8 6v11z"/><path d="M10 21v-6h4v6"/>'), SV('<rect x="6" y="6" width="12" height="15" rx="1"/><path d="M6 10h12M12 3v3"/>'),
           SV('<circle cx="12" cy="8" r="3.5"/><path d="M3 18c2 1.5 4 1.5 6 0s4-1.5 6 0 4 1.5 6 0"/>'), SV('<path d="M4 21V9l5-3v15M9 21V4l6 3v14M15 21v-9l5 2v7"/>')]
PREP_ICO = {"visa.html": '<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 16h6"/>',
            "budget.html": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M14 11h2M8 15h2M14 15h2"/>',
            "avant-de-partir.html": '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
            "destinations.html": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9s1.3-6.3 3.8-9z"/>'}


def tx(lang):
    return {k: v[LI[lang]] for k, v in X.items()}


def hero(head_bg, img, crumb, h1, sub, t):
    cr = f'<nav class="crumbs" aria-label="breadcrumb"><a href="index.html">{t["crumb_home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>'
    return f'<section class="band ahead wide" style="{head_bg(img)}"><div class="wrap">{cr}<h1>{h1}</h1><p class="meta">{sub}</p></div></section>'


def scard(title, ico, inner, extra=""):
    return f'<div class="csw"><div class="wrap"><div class="cs cs-wide"><h2 class="cs-h"><span>{ico}</span>{title}</h2>{inner}{extra}</div></div></div>'


def stats(items):
    return '<div class="wstats"><div class="wrap">' + "".join(f"<span><b>{a}</b>{b}</span>" for a, b in items) + "</div></div>"


def toc(ids, labels, aria):
    return f'<div class="csub"><nav class="ctoc wrap" id="ctoc" aria-label="{aria}">' + "".join(f'<a href="#{a}">{b}</a>' for a, b in zip(ids, labels)) + "</nav></div>"


def tips(lst):
    return '<div class="tips">' + "".join(f'<div class="tip"><span aria-hidden="true">{i + 1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(lst)) + "</div>"


def faq_sec(x, qa):
    f = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qa)
    return (f'<section class="band" id="faq"><div class="wrap faqw"><div><h2>{x["faq_h"]}</h2><p>{x["faq_p"]}</p>'
            f'<a class="btn" href="budget.html">{x["faq_b"]}</a></div><div class="faq">{f}</div></div></section>')


def ld(lang, t, url, fname, crumb, qa):
    if not url:
        return ""
    d = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": url(lang, "index.html")},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url(lang, fname)}]},
         {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def build_vh(lang, P, page, head_bg, DISC, url, flight_form, routes, H, TT):
    t, x, k = T[lang], tx(lang), LI[lang]
    arrow = "←" if lang == "ar" else "→"

    # ---------- Vols
    wl = '<div class="wl" data-wl hidden><div id="tpwl-search"></div><div id="tpwl-tickets"></div></div>'
    inner = (wl + f'<div data-wl-off><div class="tabs" role="tablist" hidden><button role="tab" id="tab-flight" aria-selected="true" data-tab="flight">{H["tabs"][0]}</button></div>{flight_form}</div>')
    note = f'<p class="cs-note">{TT["f_note"]}</p>'
    aps = "".join(
        f'<div class="pt">' + (f'<img class="pt-img" src="{P}assets/img/{AP_IMG[i]}.jpg" alt="" loading="lazy">' if i in AP_IMG else "") + f'<div class="pt-h"><span class="pt-i">{I_PIN}</span><div><h3>{n[k]}</h3><span>{ap} · {i}</span></div></div>'
        f'<div class="pt-r">{"".join(f"""<a data-route="{i}-{d}" href="#">{CITYN[d][k]}</a>""" for d in ds)}</div>'
        f'<a class="pt-f" href="#vsearch" data-from="{n[0]} ({i})">{I_PLANE}<span>{x["v_ap_btn"]}</span><b aria-hidden="true">{arrow}</b></a></div>'
        for i, n, ap, ds in AIRPORTS)
    prep = "".join(f'<a class="cpc" href="{h}"><span>{SV(PREP_ICO[h])}</span><b>{l}</b><i aria-hidden="true">{arrow}</i></a>' for h, l in x["v_prep"])
    st = x["v_st"]
    body = (hero(head_bg, "flight", x["v_crumb"], x["v_h1"], x["v_sub"], t)
            + scard(x["v_card"], I_PLANE, inner, note).replace('<div class="cs cs-wide">', '<div class="cs cs-wide" id="vsearch">')
            + stats([(len(AIRPORTS), st[0]), (len(H["to_list"]), st[1]), (len(H["routes"]), st[2]), (0, st[3])])
            + toc(("populaires", "aeroports", "conseils", "faq"), x["v_nav"], t["c_toc"])
            + f'<section class="band sand" id="populaires"><div class="wrap"><h2>{H["routes_h"]}</h2><p class="lead">{x["v_pop_p"]}</p><div class="routes">{routes}</div><p class="lead" style="margin-top:18px">{x["v_kiwi"][0]} <a data-aff="kiwi" href="#">{x["v_kiwi"][1]} {arrow}</a></p><p class="lead">{x["v_airhelp"][0]} <a data-aff="airhelp" href="#">{x["v_airhelp"][1]} {arrow}</a></p>{DISC}</div></section>'
            + f'<section class="band" id="aeroports"><div class="wrap"><h2>{x["v_ap_h"]}</h2><p class="lead">{x["v_ap_p"]}</p><div class="pts">{aps}</div></div></section>'
            + f'<section class="band sand" id="conseils"><div class="wrap"><h2>{x["v_tip_h"]}</h2>{tips(x["v_tips"])}<h3 class="sub-h">{x["v_prep_h"]}</h3><div class="cpcs">{prep}</div></div></section>'
            + faq_sec(x, x["v_faq"]))
    page("vols.html", TT["f_title"], TT["f_desc"], body, "vols.html", head=ld(lang, t, url, "vols.html", x["v_crumb"], x["v_faq"]))

    # ---------- Hôtels
    sel_n = '<select id="h-n">' + "".join(f'<option{" selected" if n == 2 else ""}>{n}</option>' for n in range(1, 7)) + "</select>"
    form = (f'<form class="sf" id="f-hotel" data-tab="hotel"><label class="w2">{H["dest"]}<input id="h-dest" name="dest" placeholder="{H["dest_ph"]}" required></label>'
            f'<label>{H["in"]}<input id="h-in" name="in" type="date"></label><label>{H["out2"]}<input id="h-out" name="out" type="date"></label>'
            f'<label>{H["guests"]}{sel_n}</label><button class="btn" type="submit">{H["search"]}</button></form>')
    names = {q: n[k] for q, _, n in HCITY}
    pop = f'<div class="cs-pop"><span>{x["h_pop"]}</span>' + "".join(f'<a href="#" data-q="{q}" data-label="{names[q]}">{names[q]}</a>' for q in HPOP) + "</div>"
    trust = '<ul class="cs-trust">' + "".join(f"<li>{I_OK}{s}</li>" for s in x["h_trust"]) + "</ul>"
    hp = lambda img: "h-" + img if has_img("h-" + img) else img
    tiles = "".join(f'<a class="city" data-city="{q}" href="#"><img src="{P}assets/img/{hp(img)}.jpg" alt="{n[k]}" loading="lazy"><span>{n[k]}<small>{x["h_see"]}</small></span></a>' for q, img, n in HCITY if img)
    def mcard(q, n):
        cc, ph = MORE.get(q, ("", None))
        pic = f'<img src="{P}assets/img/{ph}.jpg" alt="" loading="lazy">' if has_img(ph) else f'<i aria-hidden="true">{n[k][:1]}</i>'
        ctry = (COUNTRY.get(cc) or {}).get(lang, "") or {"BE": ("Belgique", "بلجيكا", "Belgium", "Bélgica")}.get(cc, ("",) * 4)[k]
        return (f'<a class="mc" data-city="{q}" href="#"><span class="mc-p">{pic}</span><span class="mc-t"><b>{n[k]}</b><small>{ctry}</small></span>'
                f'<span class="mc-a" aria-hidden="true">{arrow}</span></a>')
    more = "".join(mcard(q, n) for q, img, n in HCITY if not img)
    env = "".join(f'<a class="city env" data-city="{q}" href="#">' + (f'<img src="{P}assets/img/{ENV_IMG[i]}.jpg" alt="" loading="lazy">' if ENV_IMG[i] else f'<i class="env-i">{ENV_ICO[i]}</i>')
                  + f'<span>{a}<small>{b}</small></span></a>' for i, ((a, b), q) in enumerate(zip(x["h_env"], ENV_Q)))
    hs = x["h_st"]
    body = (hero(head_bg, "marrakech", x["h_crumb"], x["h_h1"], x["h_sub"], t)
            + scard(x["h_card"], I_BED, form, f'<p class="cs-note">{x["h_note"]}</p>' + pop + trust)
            + stats([(len(HCITY), hs[0]), (len(DEST), hs[1]), (0, hs[2])])
            + toc(("villes", "envies", "conseils", "faq"), x["h_nav"], t["c_toc"])
            + f'<section class="band" id="villes"><div class="wrap"><h2>{x["h_city_h"]}</h2><p class="lead">{x["h_city_p"]}</p><div class="cities">{tiles}</div>'
              f'<h3 class="sub-h">{x["h_more"]}</h3><div class="mcs">{more}</div>{DISC}</div></section>'
            + f'<section class="band sand" id="envies"><div class="wrap"><h2>{x["h_env_h"]}</h2><p class="lead">{x["h_env_p"]}</p><div class="cities envs">{env}</div></div></section>'
            + f'<section class="band" id="conseils"><div class="wrap"><h2>{x["h_tip_h"]}</h2>{tips(x["h_tips"])}</div></section>'
            + faq_sec(x, x["h_faq"]))
    page("hotels.html", x["h_title"], x["h_desc"], body, "hotels.html", head=ld(lang, t, url, "hotels.html", x["h_crumb"], x["h_faq"]))


def build_credits(lang, P, page, head_bg, credits):
    """Page « Crédits photos » : obligation des licences CC BY / CC BY-SA."""
    from html import escape
    t, x = T[lang], tx(lang)
    rows = "".join(f'<li><img src="{P}assets/img/{k}.jpg" alt="" loading="lazy"><div><a href="{escape(c["page"])}" rel="noopener" target="_blank">{escape(c["file"].replace("File:", ""))}</a>'
                   f'<span>{x["cr_by"]} {escape(c["author"])} · {escape(c["license"])}</span></div></li>' for k, c in sorted(credits.items()))
    body = hero(head_bg, "hero", x["cr_h1"], x["cr_h1"], x["cr_sub"], t) + f'<section class="band"><div class="wrap"><p class="lead">{x["cr_p"]}</p><ul class="crl">{rows}</ul></div></section>'
    page("credits-photos.html", x["cr_title"], x["cr_sub"], body)


def dest_search(lang, t, STATUS, MONTHS, moods):
    """Carte « Trouvez votre destination » qui règle les filtres de la liste #liste."""
    x = tx(lang)
    sel = lambda name, lab, allt, opts: f'<label class="cs-f"><span>{lab}</span><select name="{name}"><option value="">{allt}</option>{opts}</select></label>'
    vs = "".join(f'<option value="{s}">{t["st_" + s]}</option>' for s in STATUS)
    ms = "".join(f'<option value="{i + 1}">{m}</option>' for i, m in enumerate(MONTHS[lang]))
    srch = SV('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>')
    return (f'<div class="csw"><div class="wrap"><form class="cs" data-fs="#liste" role="search" aria-label="{x["d_card"]}"><h2 class="cs-h"><span>{I_COMP}</span>{x["d_card"]}</h2>'
            f'<div class="cs-row">{sel("v", x["d_v"], x["d_v_all"], vs)}{sel("m", t["cs_month"], t["cs_month_all"], ms)}{sel("t", t["mood"], x["d_t_all"], moods)}'
            f'<button class="btn cs-b" type="submit">{srch}{t["cs_btn"]}</button></div></form></div></div>')
