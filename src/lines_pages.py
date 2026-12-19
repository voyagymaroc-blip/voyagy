# Fiches « Compagnies de croisière » : une page par compagnie + un comparatif.
# Textes originaux Voyaveo. Données des navires vérifiées sur des sources publiques (voir CHECKED).
import json
from travel_data import CRUISES

LI = {"fr": 0, "ar": 1, "en": 2, "es": 3}
CHECKED = "2026-12-17"
HUB = "compagnies-croisiere.html"

# ---------- Textes communs
X = {
 "crumb_c": ("Croisières", "الرحلات البحرية", "Cruises", "Cruceros"),
 "crumb_l": ("Compagnies", "الشركات", "Cruise lines", "Navieras"),
 "nav": (["Ambiance", "Flotte", "Inclus", "Cabines", "Infos pratiques", "FAQ"], ["الأجواء", "الأسطول", "ما يشمله", "الكبائن", "معلومات عملية", "أسئلة"],
         ["Atmosphere", "Fleet", "Included", "Cabins", "Practical info", "FAQ"], ["Ambiente", "Flota", "Incluido", "Camarotes", "Info práctica", "FAQ"]),
 "st": (["navires", "le plus récent", "langue à bord", "niveau de prix"], ["سفينة", "الأحدث", "لغة على متن السفينة", "مستوى السعر"],
        ["ships", "newest ship", "language on board", "price level"], ["barcos", "el más reciente", "idioma a bordo", "nivel de precio"]),
 "amb_h": ("L'ambiance à bord", "الأجواء على متن السفينة", "The atmosphere on board", "El ambiente a bordo"),
 "ideal": ("Idéale pour", "مثالية لـ", "Ideal for", "Ideal para"),
 "hi_h": ("Les points forts", "نقاط القوة", "Highlights", "Puntos fuertes"),
 "fleet_h": ("La flotte : les navires à connaître", "الأسطول: السفن التي يجب معرفتها", "The fleet: ships to know", "La flota: los barcos que conviene conocer"),
 "fleet_p": ("Une sélection des navires les plus récents ou les plus demandés. Le nombre de passagers est donné en occupation double, à titre indicatif.",
             "مختارات من أحدث السفن أو الأكثر طلباً. عدد الركاب تقريبي، على أساس شخصين في الكابينة.",
             "A selection of the newest or most popular ships. Passenger numbers are approximate, based on two guests per cabin.",
             "Una selección de los barcos más recientes o más solicitados. El número de pasajeros es orientativo, en ocupación doble."),
 "th": (["Navire", "Mise en service", "Classe", "Passagers (env.)"], ["السفينة", "سنة الدخول للخدمة", "الفئة", "الركاب (تقريباً)"],
        ["Ship", "In service since", "Class", "Guests (approx.)"], ["Barco", "En servicio desde", "Clase", "Pasajeros (aprox.)"]),
 "inc_h": ("Ce qui est inclus, ce qui est en plus", "ما هو مشمول وما هو إضافي", "What's included and what's extra", "Qué está incluido y qué se paga aparte"),
 "inc_p": ("Le contenu exact dépend du tarif choisi et du pays de réservation : vérifiez toujours le détail de l'offre chez le partenaire.",
           "يتوقف المحتوى الدقيق على السعر المختار وبلد الحجز: تحقق دائماً من تفاصيل العرض لدى الشريك.",
           "The exact content depends on the fare chosen and the country you book from: always check the offer details with the partner.",
           "El contenido exacto depende de la tarifa elegida y del país de reserva: compruebe siempre el detalle de la oferta con el socio."),
 "inc": ("Généralement inclus", "مشمول عادةً", "Usually included", "Normalmente incluido"),
 "ext": ("Souvent en supplément", "غالباً بمقابل إضافي", "Often extra", "A menudo aparte"),
 "cab_h": ("Bien choisir sa cabine", "اختيار الكابينة جيداً", "Choosing your cabin", "Elegir bien el camarote"),
 "cabs": ([("Intérieure", "La moins chère, sans fenêtre. Parfaite si vous passez vos journées dehors et aux escales."),
           ("Vue mer", "Un hublot ou une fenêtre pour la lumière du jour, pour un petit supplément."),
           ("Balcon", "Votre terrasse privée sur la mer : le meilleur choix pour les itinéraires panoramiques."),
           ("Suite", "Plus d'espace et des services réservés. Certaines compagnies ont un espace privé pour leurs suites.")],
          [("داخلية", "الأرخص، دون نافذة. مثالية إن كنت تقضي يومك في الخارج وفي المحطات."),
           ("بإطلالة على البحر", "كوة أو نافذة لضوء النهار، مقابل زيادة بسيطة."),
           ("بشرفة", "شرفتك الخاصة على البحر: أفضل اختيار للمسارات ذات المناظر الجميلة."),
           ("جناح", "مساحة أكبر وخدمات خاصة. بعض الشركات تخصص فضاءً خاصاً لأجنحتها.")],
          [("Inside", "The cheapest, with no window. Perfect if you spend your days out and about in port."),
           ("Ocean view", "A porthole or window for daylight, for a small extra cost."),
           ("Balcony", "Your private terrace over the sea: the best choice for scenic itineraries."),
           ("Suite", "More space and exclusive services. Some lines have a private area for their suites.")],
          [("Interior", "El más barato, sin ventana. Perfecto si pasa el día fuera y en las escalas."),
           ("Exterior", "Un ojo de buey o una ventana para la luz del día, por un pequeño suplemento."),
           ("Balcón", "Su terraza privada sobre el mar: la mejor opción para itinerarios panorámicos."),
           ("Suite", "Más espacio y servicios exclusivos. Algunas navieras tienen una zona privada para sus suites.")]),
 "cab_more": ("Notre guide complet : choisir sa cabine de croisière", "دليلنا الكامل: اختيار كابينة الرحلة البحرية", "Our full guide: choosing your cruise cabin", "Nuestra guía completa: elegir el camarote"),
 "reg_h": ("Où naviguer avec cette compagnie", "أين تبحر مع هذه الشركة", "Where to sail with this line", "Dónde navegar con esta naviera"),
 "reg_p": ("Les régions où la compagnie est souvent présente. Touchez une région pour voir la saison et le visa.",
           "المناطق التي تحضر فيها الشركة غالباً. اضغط على منطقة لرؤية الموسم والتأشيرة.",
           "Regions where the line often sails. Tap a region to see the season and visa.",
           "Regiones donde la naviera suele navegar. Toque una región para ver la temporada y el visado."),
 "prac_h": ("Infos pratiques", "معلومات عملية", "Practical info", "Información práctica"),
 "cta_h": ("Voir les croisières de cette compagnie", "عرض رحلات هذه الشركة", "See this line's cruises", "Ver los cruceros de esta naviera"),
 "cta_p": ("Dates, prix du moment et cabines disponibles : vous comparez et réservez directement chez notre partenaire Expedia.",
           "التواريخ والأسعار الحالية والكبائن المتاحة: تقارن وتحجز مباشرة لدى شريكنا Expedia.",
           "Dates, current prices and available cabins: compare and book directly with our partner Expedia.",
           "Fechas, precios actuales y camarotes disponibles: compare y reserve directamente con nuestro socio Expedia."),
 "cta_b": ("Voir les croisières", "عرض الرحلات", "See the cruises", "Ver los cruceros"),
 "others": ("Les autres compagnies", "الشركات الأخرى", "Other cruise lines", "Otras navieras"),
 "compare": ("Comparer les compagnies", "قارن بين الشركات", "Compare the cruise lines", "Comparar las navieras"),
 "itins_h": ("Itinéraires jour par jour avec cette compagnie", "مسارات يوماً بيوم مع هذه الشركة", "Day-by-day itineraries with this line", "Itinerarios día a día con esta naviera"),
 "itins_all": ("Tous les itinéraires de croisière", "كل مسارات الرحلات البحرية", "All cruise itineraries", "Todos los itinerarios de crucero"),
 "see": ("Voir la fiche", "عرض البطاقة", "See the profile", "Ver la ficha"),
 "checked": ("Informations vérifiées le {d} sur des sources publiques. Les flottes et les tarifs évoluent : confirmez chez le partenaire avant de réserver.",
             "معلومات تم التحقق منها بتاريخ {d} من مصادر عمومية. الأساطيل والأسعار تتغير: تأكد لدى الشريك قبل الحجز.",
             "Information checked on {d} using public sources. Fleets and fares change: confirm with the partner before booking.",
             "Información comprobada el {d} en fuentes públicas. Las flotas y las tarifas cambian: confírmelo con el socio antes de reservar."),
 "faq_h": ("Questions fréquentes", "أسئلة شائعة", "Frequently asked questions", "Preguntas frecuentes"),
 "faq_p": ("Comparez les compagnies à votre rythme : fiches, itinéraires et budget, tout est gratuit.", "قارن بين الشركات على راحتك: بطاقات ومسارات وميزانية، وكل ذلك مجاناً.",
           "Compare cruise lines at your own pace: profiles, itineraries and budget, all free.", "Compare navieras a su ritmo: fichas, itinerarios y presupuesto, todo gratis."),
 "faq_b": ("Calculer mon budget", "احسب ميزانيتي", "Work out my budget", "Calcular mi presupuesto"),
 # Comparatif
 "hub_title": ("Compagnies de croisière : comparatif MSC, Costa, Royal Caribbean, Ponant et plus | Voyaveo",
               "شركات الرحلات البحرية: مقارنة MSC وCosta وRoyal Caribbean وPonant وغيرها | Voyaveo",
               "Cruise lines compared: MSC, Costa, Royal Caribbean, Ponant and more | Voyaveo",
               "Navieras de cruceros: comparativa de MSC, Costa, Royal Caribbean, Ponant y más | Voyaveo"),
 "hub_desc": ("Ambiance, flotte, ce qui est inclus, langue à bord et niveau de prix : comparez les grandes compagnies de croisière et choisissez celle qui vous ressemble.",
              "الأجواء والأسطول وما هو مشمول ولغة السفينة ومستوى السعر: قارن بين كبرى شركات الرحلات البحرية واختر ما يناسبك.",
              "Atmosphere, fleet, what's included, language on board and price level: compare the major cruise lines and choose the one that suits you.",
              "Ambiente, flota, qué incluye, idioma a bordo y nivel de precio: compare las grandes navieras y elija la que mejor le encaja."),
 "hub_h1": ("Quelle compagnie de croisière choisir ?", "أي شركة رحلات بحرية تختار؟", "Which cruise line should you choose?", "¿Qué naviera elegir?"),
 "hub_sub": ("Chaque compagnie a son style. Votre guide vous aide à trouver la vôtre, en quelques minutes.",
             "لكل شركة أسلوبها. دليلك يساعدك على إيجاد الشركة المناسبة لك في دقائق.",
             "Every cruise line has its own style. Your guide helps you find yours in minutes.",
             "Cada naviera tiene su estilo. Su guía le ayuda a encontrar la suya en pocos minutos."),
 "hub_cards": ("Les compagnies en un coup d'œil", "الشركات في لمحة", "The lines at a glance", "Las navieras de un vistazo"),
 "tab_h": ("Le comparatif", "المقارنة", "Side by side", "Comparativa"),
 "tab_th": (["Compagnie", "Ambiance", "Idéale pour", "Navires", "Langue", "Prix"], ["الشركة", "الأجواء", "مثالية لـ", "السفن", "اللغة", "السعر"],
            ["Cruise line", "Atmosphere", "Ideal for", "Ships", "Language", "Price"], ["Naviera", "Ambiente", "Ideal para", "Barcos", "Idioma", "Precio"]),
 "price_note": ("Prix : € = petit budget, €€ = intermédiaire, €€€ = premium, €€€€ = luxe. C'est un repère général : le prix réel dépend de la date, du navire et de la cabine.",
                "السعر: € = ميزانية صغيرة، €€ = متوسطة، €€€ = راقية، €€€€ = فاخرة. إنه مؤشر عام: السعر الحقيقي يتوقف على التاريخ والسفينة والكابينة.",
                "Price: € = budget, €€ = mid-range, €€€ = premium, €€€€ = luxury. This is a general guide: the real price depends on the date, ship and cabin.",
                "Precio: € = económico, €€ = intermedio, €€€ = premium, €€€€ = lujo. Es una referencia general: el precio real depende de la fecha, el barco y el camarote."),
 "how_h": ("Choisir en 3 questions", "اختر في 3 أسئلة", "Choose in 3 questions", "Elegir en 3 preguntas"),
 "how": ([("Avec qui partez-vous ?", "En famille, MSC, Costa et Royal Caribbean ont le plus d'activités pour les enfants. En couple, Celebrity et Norwegian offrent plus de calme ou de liberté."),
          ("Quelle langue à bord ?", "Sur MSC et Costa, l'équipage parle plusieurs langues et le français est souvent présent. Sur les compagnies américaines, l'anglais domine."),
          ("Quel budget ?", "Comparez le prix total : boissons, Wi-Fi, frais de service et excursions changent beaucoup la facture finale.")],
         [("مع من تسافر؟", "مع العائلة، تقدم MSC وCosta وRoyal Caribbean أكبر عدد من الأنشطة للأطفال. ومع الشريك، توفر Celebrity وNorwegian هدوءاً أو حرية أكثر."),
          ("أي لغة على متن السفينة؟", "على MSC وCosta يتحدث الطاقم عدة لغات والفرنسية حاضرة غالباً. وعلى الشركات الأمريكية، الإنجليزية هي الغالبة."),
          ("أي ميزانية؟", "قارن السعر الإجمالي: المشروبات والواي فاي ورسوم الخدمة والجولات تغيّر الفاتورة النهائية كثيراً.")],
         [("Who are you travelling with?", "With family, MSC, Costa and Royal Caribbean have the most activities for children. As a couple, Celebrity and Norwegian offer more calm or more freedom."),
          ("Which language on board?", "On MSC and Costa the crew speaks several languages, and French is often available. On the American lines, English dominates."),
          ("What budget?", "Compare the total price: drinks, Wi-Fi, service charges and excursions change the final bill a lot.")],
         [("¿Con quién viaja?", "En familia, MSC, Costa y Royal Caribbean tienen más actividades para niños. En pareja, Celebrity y Norwegian ofrecen más calma o más libertad."),
          ("¿Qué idioma a bordo?", "En MSC y Costa la tripulación habla varios idiomas y el español suele estar presente. En las navieras estadounidenses domina el inglés."),
          ("¿Qué presupuesto?", "Compare el precio total: bebidas, wifi, cargos por servicio y excursiones cambian mucho la factura final.")]),
 "hub_faq": ([("Quelle est la compagnie la moins chère ?", "MSC et Costa proposent souvent les prix d'appel les plus bas, surtout en Méditerranée. Comparez toujours le prix total, avec les frais de service et les boissons."),
              ("Quelle compagnie pour une première croisière ?", "MSC ou Costa en Méditerranée : itinéraires courts, ambiance internationale et plusieurs langues à bord. Royal Caribbean est idéale si vous aimez les grands navires pleins d'activités."),
              ("Peut-on manger halal à bord ?", "Les grandes compagnies ne sont pas certifiées halal, mais proposent du poisson et des plats végétariens à chaque repas. Signalez vos besoins à la réservation. Voir aussi notre article sur la croisière et la pratique religieuse."),
              ("Quelle compagnie pour une croisière de luxe ?", "Ponant et Explora Journeys : petits navires, formule tout compris et service personnalisé. Ponant est idéale si vous parlez français ; AIDA, elle, s'adresse surtout aux voyageurs germanophones.")],
             [("ما هي الشركة الأرخص؟", "تقدم MSC وCosta غالباً أدنى الأسعار الأولية، خاصة في المتوسط. قارن دائماً السعر الإجمالي مع رسوم الخدمة والمشروبات."),
              ("أي شركة لأول رحلة بحرية؟", "MSC أو Costa في المتوسط: مسارات قصيرة وأجواء دولية وعدة لغات على متن السفينة. وRoyal Caribbean مثالية إن كنت تحب السفن الكبيرة المليئة بالأنشطة."),
              ("هل يمكن تناول طعام حلال على متن السفينة؟", "الشركات الكبرى ليست معتمدة حلال، لكنها تقدم السمك والأطباق النباتية في كل وجبة. أخبرهم باحتياجاتك عند الحجز. انظر أيضاً مقالنا عن الرحلة البحرية والممارسة الدينية."),
              ("أي شركة لرحلة بحرية فاخرة؟", "Ponant وExplora Journeys: سفن صغيرة وصيغة شاملة وخدمة شخصية. Ponant مثالية إن كنت تتحدث الفرنسية، أما AIDA فموجهة أساساً للمتحدثين بالألمانية.")],
             [("Which cruise line is the cheapest?", "MSC and Costa often have the lowest starting prices, especially in the Mediterranean. Always compare the total price, including service charges and drinks."),
              ("Which line for a first cruise?", "MSC or Costa in the Mediterranean: short itineraries, an international atmosphere and several languages on board. Royal Caribbean is ideal if you love big ships packed with activities."),
              ("Can you eat halal on board?", "The major lines are not halal-certified, but they offer fish and vegetarian dishes at every meal. Mention your needs when booking. See also our article on cruising and religious practice."),
              ("Which line for a luxury cruise?", "Ponant and Explora Journeys: small ships, all-inclusive fares and personal service. Ponant suits French speakers, while AIDA is aimed mainly at German speakers.")],
             [("¿Cuál es la naviera más barata?", "MSC y Costa suelen tener los precios de partida más bajos, sobre todo en el Mediterráneo. Compare siempre el precio total, con cargos por servicio y bebidas."),
              ("¿Qué naviera para un primer crucero?", "MSC o Costa en el Mediterráneo: itinerarios cortos, ambiente internacional y varios idiomas a bordo. Royal Caribbean es ideal si le gustan los barcos grandes llenos de actividades."),
              ("¿Se puede comer halal a bordo?", "Las grandes navieras no tienen certificación halal, pero ofrecen pescado y platos vegetarianos en cada comida. Indique sus necesidades al reservar. Vea también nuestro artículo sobre crucero y práctica religiosa."),
              ("¿Qué naviera para un crucero de lujo?", "Ponant y Explora Journeys: barcos pequeños, fórmula todo incluido y servicio personalizado. Ponant es ideal si habla francés; AIDA se dirige sobre todo a viajeros germanohablantes.")]),
}

# ---------- Les compagnies
# ships : (nom, année, classe, passagers environ)
LINES = [
 {"slug": "croisiere-msc.html", "name": "MSC Croisières", "img": "line-msc", "n": "24", "newest": "MSC World Asia", "price": "€",
  "lang": ("Multilingue, dont le français", "متعددة اللغات، منها الفرنسية", "Multilingual, including French", "Multilingüe, incluido el español"),
  "regions": ["medouest", "golfe", "bresil", "caraibes"],
  "short": ("Grands navires familiaux, ambiance internationale", "سفن عائلية كبيرة وأجواء دولية", "Big family ships, international feel", "Grandes barcos familiares, ambiente internacional"),
  "ideal": (["Familles", "Première croisière", "Bon rapport qualité-prix"], ["العائلات", "أول رحلة بحرية", "قيمة جيدة مقابل السعر"], ["Families", "First cruise", "Good value"], ["Familias", "Primer crucero", "Buena relación calidad-precio"]),
  "intro": ("Compagnie d'origine italienne et basée en Suisse, MSC est l'une des plus grandes au monde. Ses navires récents sont de vraies villes flottantes : grands espaces, spectacles chaque soir et clubs pour tous les âges. L'ambiance est internationale, avec des annonces en plusieurs langues.",
            "MSC شركة ذات أصل إيطالي ومقرها في سويسرا، وهي من أكبر الشركات في العالم. سفنها الحديثة مدن عائمة حقيقية: فضاءات واسعة وعروض كل مساء ونوادٍ لكل الأعمار. الأجواء دولية مع إعلانات بعدة لغات.",
            "Italian in origin and based in Switzerland, MSC is one of the largest cruise lines in the world. Its newest ships are true floating cities: vast spaces, shows every evening and clubs for every age. The atmosphere is international, with announcements in several languages.",
            "De origen italiano y con sede en Suiza, MSC es una de las mayores navieras del mundo. Sus barcos recientes son auténticas ciudades flotantes: grandes espacios, espectáculos cada noche y clubes para todas las edades. El ambiente es internacional, con anuncios en varios idiomas."),
  "hi": ([("MSC Yacht Club", "Un « navire dans le navire » réservé aux suites, avec piscine, restaurant et service privés."), ("Plusieurs formules", "Des tarifs de plus en plus complets selon vos envies : du simple hébergement à la formule avec boissons."), ("Île privée", "Ocean Cay, une île des Bahamas réservée aux passagers lors de certaines croisières aux Caraïbes.")],
         [("MSC Yacht Club", "«سفينة داخل السفينة» مخصصة للأجنحة، بمسبح ومطعم وخدمة خاصة."), ("صيغ متعددة", "أسعار تزداد شمولاً حسب رغبتك: من السكن فقط إلى الصيغة مع المشروبات."), ("جزيرة خاصة", "أوشن كاي، جزيرة في الباهاماس مخصصة للركاب في بعض رحلات الكاريبي.")],
         [("MSC Yacht Club", "A 'ship within a ship' for suite guests, with its own pool, restaurant and private service."), ("Several fare levels", "Increasingly complete fares to suit you: from cabin only up to packages with drinks."), ("Private island", "Ocean Cay, a Bahamas island reserved for guests on some Caribbean cruises.")],
         [("MSC Yacht Club", "Un «barco dentro del barco» para las suites, con piscina, restaurante y servicio privados."), ("Varias fórmulas", "Tarifas cada vez más completas según sus gustos: desde solo alojamiento hasta la fórmula con bebidas."), ("Isla privada", "Ocean Cay, una isla de las Bahamas reservada a los pasajeros en algunos cruceros por el Caribe.")]),
  "ships": [("MSC World Asia", 2026, "World", "5 400"), ("MSC World America", 2025, "World", "5 400"), ("MSC Euribia", 2023, "Meraviglia Plus", "4 900"), ("MSC World Europa", 2022, "World", "5 400")],
  "inc": (["Repas au buffet et au restaurant principal", "Spectacles et animations", "Piscines et espaces sportifs", "Clubs enfants (selon l'âge)"], ["الوجبات في البوفيه والمطعم الرئيسي", "العروض والأنشطة", "المسابح والفضاءات الرياضية", "نوادي الأطفال (حسب السن)"],
          ["Meals at the buffet and main restaurant", "Shows and entertainment", "Pools and sports areas", "Kids' clubs (by age)"], ["Comidas en el bufé y el restaurante principal", "Espectáculos y animación", "Piscinas y zonas deportivas", "Clubes infantiles (según la edad)"]),
  "ext": (["Boissons (forfaits disponibles)", "Restaurants de spécialités", "Wi-Fi", "Frais de service par nuit et excursions"], ["المشروبات (باقات متاحة)", "المطاعم المتخصصة", "الواي فاي", "رسوم الخدمة لكل ليلة والجولات"],
          ["Drinks (packages available)", "Specialty restaurants", "Wi-Fi", "Nightly service charge and excursions"], ["Bebidas (paquetes disponibles)", "Restaurantes de especialidades", "Wifi", "Cargo por servicio por noche y excursiones"]),
  "prac": (["Monnaie à bord : euro en Europe, dollar aux Caraïbes", "Tenue décontractée, avec une ou deux soirées élégantes", "Poisson et plats végétariens à chaque repas", "Certains itinéraires font escale au Maroc"],
           ["العملة على متن السفينة: اليورو في أوروبا والدولار في الكاريبي", "لباس غير رسمي، مع سهرة أو سهرتين أنيقتين", "سمك وأطباق نباتية في كل وجبة", "بعض المسارات تتوقف في المغرب"],
           ["Currency on board: euro in Europe, dollar in the Caribbean", "Casual dress, with one or two elegant evenings", "Fish and vegetarian dishes at every meal", "Some itineraries call in Morocco"],
           ["Moneda a bordo: euro en Europa, dólar en el Caribe", "Vestimenta informal, con una o dos noches elegantes", "Pescado y platos vegetarianos en cada comida", "Algunos itinerarios hacen escala en Marruecos"]),
  "faq": ([("MSC convient-elle aux familles ?", "Oui, c'est l'une de ses forces : clubs par tranche d'âge, parcs aquatiques sur les grands navires et cabines familiales."), ("Parle-t-on français à bord ?", "Oui, le plus souvent : les annonces et une partie de l'équipe sont multilingues, surtout en Méditerranée.")],
          [("هل تناسب MSC العائلات؟", "نعم، إنها من نقاط قوتها: نوادٍ حسب الفئة العمرية وحدائق مائية على السفن الكبيرة وكبائن عائلية."), ("هل يُتحدث بالعربية أو الفرنسية على متنها؟", "الإعلانات وجزء من الطاقم متعددو اللغات، والفرنسية حاضرة غالباً، خاصة في المتوسط. العربية أقل حضوراً.")],
          [("Is MSC good for families?", "Yes, it's one of its strengths: clubs by age group, water parks on the big ships and family cabins."), ("Which languages are spoken on board?", "Announcements and part of the crew are multilingual, especially in the Mediterranean: English, Italian, French, Spanish and German are common.")],
          [("¿MSC es adecuada para familias?", "Sí, es uno de sus puntos fuertes: clubes por edades, parques acuáticos en los barcos grandes y camarotes familiares."), ("¿Se habla español a bordo?", "Normalmente sí: los anuncios y parte de la tripulación son multilingües, sobre todo en el Mediterráneo.")])},

 {"slug": "croisiere-costa.html", "name": "Costa Croisières", "img": "line-costa", "n": "8", "newest": "Costa Toscana", "price": "€",
  "lang": ("Italien et multilingue, dont le français", "الإيطالية وعدة لغات، منها الفرنسية", "Italian and multilingual, including French", "Italiano y multilingüe, incluido el español"),
  "regions": ["medouest", "canaries"],
  "short": ("Esprit italien, festif et familial", "روح إيطالية احتفالية وعائلية", "Italian spirit, festive and family-friendly", "Espíritu italiano, festivo y familiar"),
  "ideal": (["Familles", "Méditerranée", "Ambiance festive"], ["العائلات", "البحر المتوسط", "أجواء احتفالية"], ["Families", "Mediterranean", "Festive atmosphere"], ["Familias", "Mediterráneo", "Ambiente festivo"]),
  "intro": ("Compagnie italienne basée à Gênes, Costa mise sur l'art de vivre à l'italienne : cuisine, musique et soirées animées. Sa flotte est compacte, avec deux grands navires récents, et ses départs sont fréquents depuis l'Espagne, la France et l'Italie.",
            "Costa شركة إيطالية مقرها جنوة، تراهن على نمط الحياة الإيطالي: المطبخ والموسيقى والسهرات الحيوية. أسطولها صغير، مع سفينتين كبيرتين حديثتين، ورحلاتها متكررة من إسبانيا وفرنسا وإيطاليا.",
            "An Italian line based in Genoa, Costa is all about the Italian way of life: food, music and lively evenings. Its fleet is compact, with two large recent ships, and it has frequent departures from Spain, France and Italy.",
            "Naviera italiana con sede en Génova, Costa apuesta por el estilo de vida italiano: cocina, música y noches animadas. Su flota es compacta, con dos grandes barcos recientes, y ofrece salidas frecuentes desde España, Francia e Italia."),
  "hi": ([("Cuisine italienne", "Pâtes, pizzas et desserts italiens à l'honneur dans les restaurants du bord."), ("Navires au gaz naturel", "Costa Smeralda et Costa Toscana fonctionnent au gaz naturel liquéfié, moins polluant."), ("Départs proches", "Barcelone, Marseille ou Savone : faciles à rejoindre en avion depuis de nombreuses villes.")],
         [("المطبخ الإيطالي", "المعكرونة والبيتزا والحلويات الإيطالية في صدارة مطاعم السفينة."), ("سفن بالغاز الطبيعي", "تعمل Costa Smeralda وCosta Toscana بالغاز الطبيعي المسال، الأقل تلويثاً."), ("انطلاق قريب", "برشلونة أو مرسيليا أو سافونا: يسهل الوصول إليها جواً من مدن كثيرة.")],
         [("Italian cuisine", "Pasta, pizza and Italian desserts take pride of place in the on-board restaurants."), ("LNG-powered ships", "Costa Smeralda and Costa Toscana run on liquefied natural gas, which pollutes less."), ("Easy departures", "Barcelona, Marseille or Savona: easy to reach by air from many cities.")],
         [("Cocina italiana", "Pasta, pizza y postres italianos protagonizan los restaurantes a bordo."), ("Barcos de gas natural", "Costa Smeralda y Costa Toscana funcionan con gas natural licuado, menos contaminante."), ("Salidas cercanas", "Barcelona, Marsella o Savona: fáciles de alcanzar en avión desde muchas ciudades.")]),
  "ships": [("Costa Toscana", 2021, "Excellence", "5 200"), ("Costa Smeralda", 2019, "Excellence", "5 200"), ("Costa Diadema", 2014, "Diadema", "3 700"), ("Costa Fascinosa", 2012, "Concordia", "3 000")],
  "inc": (["Repas au buffet et au restaurant principal", "Spectacles et soirées à thème", "Piscines et espaces de détente", "Club enfants (selon l'âge)"], ["الوجبات في البوفيه والمطعم الرئيسي", "العروض والسهرات ذات الطابع", "المسابح وفضاءات الاسترخاء", "نادي الأطفال (حسب السن)"],
          ["Meals at the buffet and main restaurant", "Shows and themed evenings", "Pools and relaxation areas", "Kids' club (by age)"], ["Comidas en el bufé y el restaurante principal", "Espectáculos y noches temáticas", "Piscinas y zonas de descanso", "Club infantil (según la edad)"]),
  "ext": (["Boissons (forfaits disponibles)", "Restaurants à la carte", "Wi-Fi", "Frais de service par nuit et excursions"], ["المشروبات (باقات متاحة)", "المطاعم حسب القائمة", "الواي فاي", "رسوم الخدمة لكل ليلة والجولات"],
          ["Drinks (packages available)", "À la carte restaurants", "Wi-Fi", "Nightly service charge and excursions"], ["Bebidas (paquetes disponibles)", "Restaurantes a la carta", "Wifi", "Cargo por servicio por noche y excursiones"]),
  "prac": (["Monnaie à bord : euro", "Tenue décontractée, soirées à thème", "Poisson et plats végétariens à chaque repas", "Certains itinéraires font escale au Maroc"],
           ["العملة على متن السفينة: اليورو", "لباس غير رسمي وسهرات ذات طابع", "سمك وأطباق نباتية في كل وجبة", "بعض المسارات تتوقف في المغرب"],
           ["Currency on board: euro", "Casual dress, themed evenings", "Fish and vegetarian dishes at every meal", "Some itineraries call in Morocco"],
           ["Moneda a bordo: euro", "Vestimenta informal, noches temáticas", "Pescado y platos vegetarianos en cada comida", "Algunos itinerarios hacen escala en Marruecos"]),
  "faq": ([("Costa ou MSC : quelle différence ?", "Les deux sont européennes et familiales. Costa a une flotte plus petite et une ambiance plus italienne ; MSC a plus de navires et plus d'itinéraires dans le monde."), ("Costa est-elle adaptée aux enfants ?", "Oui : club enfants, piscines et animations, surtout sur Costa Smeralda et Costa Toscana.")],
          [("Costa أم MSC: ما الفرق؟", "الاثنتان أوروبيتان وعائليتان. Costa لديها أسطول أصغر وأجواء إيطالية أكثر، وMSC لديها سفن أكثر ومسارات أكثر في العالم."), ("هل Costa مناسبة للأطفال؟", "نعم: نادي الأطفال والمسابح والأنشطة، خاصة على Costa Smeralda وCosta Toscana.")],
          [("Costa or MSC: what's the difference?", "Both are European and family-friendly. Costa has a smaller fleet and a more Italian feel; MSC has more ships and more itineraries worldwide."), ("Is Costa good for children?", "Yes: kids' club, pools and entertainment, especially on Costa Smeralda and Costa Toscana.")],
          [("¿Costa o MSC: qué diferencia hay?", "Las dos son europeas y familiares. Costa tiene una flota más pequeña y un ambiente más italiano; MSC tiene más barcos y más itinerarios por el mundo."), ("¿Costa es adecuada para niños?", "Sí: club infantil, piscinas y animación, sobre todo en Costa Smeralda y Costa Toscana.")])},

 {"slug": "croisiere-royal-caribbean.html", "name": "Royal Caribbean", "img": "line-royal", "n": "25+", "newest": "Legend of the Seas", "price": "€€",
  "lang": ("Anglais", "الإنجليزية", "English", "Inglés"),
  "regions": ["caraibes", "medouest", "asie"],
  "short": ("Navires géants et sensations fortes", "سفن عملاقة وتجارب مثيرة", "Giant ships and thrills", "Barcos gigantes y emociones fuertes"),
  "ideal": (["Familles avec ados", "Amateurs d'activités", "Caraïbes"], ["العائلات مع المراهقين", "محبو الأنشطة", "الكاريبي"], ["Families with teens", "Activity lovers", "Caribbean"], ["Familias con adolescentes", "Amantes de las actividades", "Caribe"]),
  "intro": ("Compagnie américaine basée à Miami, Royal Caribbean exploite certains des plus grands navires du monde. On y vient pour les activités : toboggans, simulateur de surf, mur d'escalade, spectacles de grande taille. C'est la référence aux Caraïbes.",
            "Royal Caribbean شركة أمريكية مقرها ميامي، تشغّل بعضاً من أكبر السفن في العالم. يأتيها الناس من أجل الأنشطة: الزلاجات المائية ومحاكي ركوب الأمواج وجدار التسلق والعروض الكبيرة. إنها المرجع في الكاريبي.",
            "An American line based in Miami, Royal Caribbean operates some of the largest ships in the world. People come for the activities: water slides, surf simulators, climbing walls and big-production shows. It's the benchmark in the Caribbean.",
            "Naviera estadounidense con sede en Miami, Royal Caribbean opera algunos de los barcos más grandes del mundo. Se viene por las actividades: toboganes, simulador de surf, rocódromo y grandes espectáculos. Es la referencia en el Caribe."),
  "hi": ([("Classe Icon", "Les plus grands navires de la compagnie, avec parcs aquatiques et quartiers pensés pour les familles."), ("Activités à bord", "Simulateur de surf, mur d'escalade et spectacles aquatiques sur de nombreux navires."), ("Île privée", "Perfect Day at CocoCay, aux Bahamas, au programme de nombreuses croisières aux Caraïbes.")],
         [("فئة Icon", "أكبر سفن الشركة، بحدائق مائية وأحياء مصممة للعائلات."), ("أنشطة على متن السفينة", "محاكي ركوب الأمواج وجدار التسلق وعروض مائية على سفن كثيرة."), ("جزيرة خاصة", "Perfect Day at CocoCay في الباهاماس، ضمن برنامج كثير من رحلات الكاريبي.")],
         [("Icon class", "The line's largest ships, with water parks and family-focused neighbourhoods."), ("On-board activities", "Surf simulator, climbing wall and aqua shows on many ships."), ("Private island", "Perfect Day at CocoCay, in the Bahamas, on the programme of many Caribbean cruises.")],
         [("Clase Icon", "Los barcos más grandes de la naviera, con parques acuáticos y zonas pensadas para familias."), ("Actividades a bordo", "Simulador de surf, rocódromo y espectáculos acuáticos en muchos barcos."), ("Isla privada", "Perfect Day at CocoCay, en las Bahamas, en el programa de muchos cruceros por el Caribe.")]),
  "ships": [("Legend of the Seas", 2026, "Icon", "5 600"), ("Star of the Seas", 2025, "Icon", "5 600"), ("Icon of the Seas", 2024, "Icon", "5 600"), ("Utopia of the Seas", 2024, "Oasis", "5 700")],
  "inc": (["Repas au buffet et au restaurant principal", "La plupart des activités (surf, escalade, toboggans)", "Spectacles", "Club enfants et ados"], ["الوجبات في البوفيه والمطعم الرئيسي", "أغلب الأنشطة (ركوب الأمواج، التسلق، الزلاجات)", "العروض", "نادي الأطفال والمراهقين"],
          ["Meals at the buffet and main restaurant", "Most activities (surf, climbing, slides)", "Shows", "Kids' and teens' club"], ["Comidas en el bufé y el restaurante principal", "La mayoría de actividades (surf, escalada, toboganes)", "Espectáculos", "Club infantil y juvenil"]),
  "ext": (["Boissons (forfaits disponibles)", "Restaurants de spécialités", "Wi-Fi", "Pourboires par jour et excursions"], ["المشروبات (باقات متاحة)", "المطاعم المتخصصة", "الواي فاي", "الإكراميات اليومية والجولات"],
          ["Drinks (packages available)", "Specialty restaurants", "Wi-Fi", "Daily gratuities and excursions"], ["Bebidas (paquetes disponibles)", "Restaurantes de especialidades", "Wifi", "Propinas diarias y excursiones"]),
  "prac": (["Monnaie à bord : dollar américain", "Tenue décontractée, avec des soirées plus habillées", "Poisson et plats végétariens à chaque repas", "Départs souvent depuis la Floride : visa américain à prévoir selon votre passeport"],
           ["العملة على متن السفينة: الدولار الأمريكي", "لباس غير رسمي مع سهرات أكثر أناقة", "سمك وأطباق نباتية في كل وجبة", "الانطلاق غالباً من فلوريدا: قد تلزمك تأشيرة أمريكية حسب جوازك"],
           ["Currency on board: US dollar", "Casual dress, with some dressier evenings", "Fish and vegetarian dishes at every meal", "Departures often from Florida: you may need a US visa depending on your passport"],
           ["Moneda a bordo: dólar estadounidense", "Vestimenta informal, con algunas noches más elegantes", "Pescado y platos vegetarianos en cada comida", "Salidas a menudo desde Florida: puede necesitar visado de EE. UU. según su pasaporte"]),
  "faq": ([("Royal Caribbean navigue-t-elle en Europe ?", "Oui, surtout l'été en Méditerranée, avec des départs fréquents de Barcelone ou de Rome."), ("Faut-il parler anglais ?", "C'est la langue principale à bord. Les menus et l'application sont simples à utiliser, même avec un anglais de base.")],
          [("هل تبحر Royal Caribbean في أوروبا؟", "نعم، خاصة في الصيف في المتوسط، مع رحلات متكررة من برشلونة أو روما."), ("هل يجب التحدث بالإنجليزية؟", "إنها اللغة الرئيسية على متن السفينة. القوائم والتطبيق سهلة الاستعمال حتى بإنجليزية بسيطة.")],
          [("Does Royal Caribbean sail in Europe?", "Yes, mostly in summer in the Mediterranean, with frequent departures from Barcelona or Rome."), ("Do you need to speak English?", "It's the main language on board. Menus and the app are easy to use, even with basic English.")],
          [("¿Royal Caribbean navega por Europa?", "Sí, sobre todo en verano por el Mediterráneo, con salidas frecuentes desde Barcelona o Roma."), ("¿Hay que hablar inglés?", "Es el idioma principal a bordo. Los menús y la aplicación son fáciles de usar, incluso con un inglés básico.")])},

 {"slug": "croisiere-norwegian.html", "name": "Norwegian Cruise Line", "img": "line-norwegian", "n": "21", "newest": "Norwegian Luna", "price": "€€",
  "lang": ("Anglais", "الإنجليزية", "English", "Inglés"),
  "regions": ["caraibes", "grece", "fjords"],
  "short": ("Liberté totale, sans horaires fixes", "حرية تامة دون مواعيد ثابتة", "Total freedom, no fixed schedules", "Libertad total, sin horarios fijos"),
  "ideal": (["Couples", "Amis", "Voyageurs indépendants"], ["الأزواج", "الأصدقاء", "المسافرون المستقلون"], ["Couples", "Friends", "Independent travellers"], ["Parejas", "Amigos", "Viajeros independientes"]),
  "intro": ("Compagnie américaine basée à Miami, Norwegian a inventé la croisière « Freestyle » : pas d'horaire fixe pour le dîner, pas de place attribuée et une tenue décontractée tous les soirs. Vous dînez quand vous voulez, où vous voulez, parmi de nombreux restaurants.",
            "Norwegian شركة أمريكية مقرها ميامي، ابتكرت رحلة «Freestyle»: لا موعد ثابت للعشاء ولا مكان محدد ولباس غير رسمي كل مساء. تتعشى متى شئت وأين شئت، من بين مطاعم كثيرة.",
            "An American line based in Miami, Norwegian invented 'Freestyle' cruising: no fixed dinner time, no assigned table and casual dress every evening. You eat when and where you like, from a wide choice of restaurants.",
            "Naviera estadounidense con sede en Miami, Norwegian inventó el crucero «Freestyle»: sin horario fijo para cenar, sin mesa asignada y vestimenta informal todas las noches. Cena cuando y donde quiera, entre muchos restaurantes."),
  "hi": ([("Formule Freestyle", "Vous organisez vos journées et vos repas à votre rythme, sans contrainte d'horaire."), ("Navires récents", "Les classes Prima et Prima Plus offrent de grands espaces extérieurs et des cabines modernes."), ("Activités originales", "Piste de karting, parcours sportifs et toboggans sur certains navires.")],
         [("صيغة Freestyle", "تنظم يومك ووجباتك على إيقاعك، دون التزام بمواعيد."), ("سفن حديثة", "فئتا Prima وPrima Plus تقدمان فضاءات خارجية واسعة وكبائن عصرية."), ("أنشطة مبتكرة", "حلبة كارتينغ ومسارات رياضية وزلاجات على بعض السفن.")],
         [("Freestyle cruising", "You plan your days and meals at your own pace, with no set times."), ("Recent ships", "The Prima and Prima Plus classes offer large outdoor spaces and modern cabins."), ("Original activities", "Go-kart track, sports courses and slides on some ships.")],
         [("Fórmula Freestyle", "Organiza sus días y comidas a su ritmo, sin horarios."), ("Barcos recientes", "Las clases Prima y Prima Plus ofrecen grandes espacios exteriores y camarotes modernos."), ("Actividades originales", "Circuito de karts, recorridos deportivos y toboganes en algunos barcos.")]),
  "ships": [("Norwegian Luna", 2026, "Prima Plus", "3 600"), ("Norwegian Aqua", 2025, "Prima Plus", "3 600"), ("Norwegian Viva", 2023, "Prima", "3 100"), ("Norwegian Prima", 2022, "Prima", "3 100")],
  "inc": (["Repas au buffet et dans les restaurants principaux", "Spectacles", "Piscines et espaces sportifs", "Club enfants (selon l'âge)"], ["الوجبات في البوفيه والمطاعم الرئيسية", "العروض", "المسابح والفضاءات الرياضية", "نادي الأطفال (حسب السن)"],
          ["Meals at the buffet and main restaurants", "Shows", "Pools and sports areas", "Kids' club (by age)"], ["Comidas en el bufé y los restaurantes principales", "Espectáculos", "Piscinas y zonas deportivas", "Club infantil (según la edad)"]),
  "ext": (["Restaurants de spécialités", "Boissons et Wi-Fi (parfois inclus selon l'offre)", "Certaines activités, comme le karting", "Frais de service par jour et excursions"], ["المطاعم المتخصصة", "المشروبات والواي فاي (مشمولة أحياناً حسب العرض)", "بعض الأنشطة مثل الكارتينغ", "رسوم الخدمة اليومية والجولات"],
          ["Specialty restaurants", "Drinks and Wi-Fi (sometimes included, depending on the offer)", "Some activities, such as go-karting", "Daily service charge and excursions"], ["Restaurantes de especialidades", "Bebidas y wifi (a veces incluidos según la oferta)", "Algunas actividades, como los karts", "Cargo por servicio diario y excursiones"]),
  "prac": (["Monnaie à bord : dollar américain", "Tenue décontractée tous les soirs", "Poisson et plats végétariens à chaque repas", "Itinéraires en Europe du Nord, en Méditerranée et aux Caraïbes"],
           ["العملة على متن السفينة: الدولار الأمريكي", "لباس غير رسمي كل مساء", "سمك وأطباق نباتية في كل وجبة", "مسارات في شمال أوروبا والمتوسط والكاريبي"],
           ["Currency on board: US dollar", "Casual dress every evening", "Fish and vegetarian dishes at every meal", "Itineraries in Northern Europe, the Mediterranean and the Caribbean"],
           ["Moneda a bordo: dólar estadounidense", "Vestimenta informal todas las noches", "Pescado y platos vegetarianos en cada comida", "Itinerarios por el norte de Europa, el Mediterráneo y el Caribe"]),
  "faq": ([("Qu'est-ce que la croisière « Freestyle » ?", "C'est la formule de Norwegian : pas d'horaire fixe pour le dîner, pas de table attribuée et pas de soirée en tenue de gala obligatoire."), ("Norwegian convient-elle aux familles ?", "Oui, avec un club enfants et des activités ; mais son esprit libre plaît surtout aux couples et aux groupes d'amis.")],
          [("ما هي رحلة «Freestyle»؟", "إنها صيغة Norwegian: لا موعد ثابت للعشاء ولا طاولة محددة ولا سهرة بلباس رسمي إجباري."), ("هل تناسب Norwegian العائلات؟", "نعم، بنادٍ للأطفال وأنشطة؛ لكن روحها الحرة تعجب خاصة الأزواج ومجموعات الأصدقاء.")],
          [("What is 'Freestyle' cruising?", "It's Norwegian's approach: no fixed dinner time, no assigned table and no compulsory formal nights."), ("Is Norwegian good for families?", "Yes, with a kids' club and activities, but its free spirit especially appeals to couples and groups of friends.")],
          [("¿Qué es el crucero «Freestyle»?", "Es la fórmula de Norwegian: sin horario fijo para cenar, sin mesa asignada y sin noches de gala obligatorias."), ("¿Norwegian es adecuada para familias?", "Sí, con club infantil y actividades; pero su espíritu libre gusta sobre todo a parejas y grupos de amigos.")])},

 {"slug": "croisiere-celebrity.html", "name": "Celebrity Cruises", "img": "line-celebrity", "n": "15+", "newest": "Celebrity Xcel", "price": "€€€",
  "lang": ("Anglais", "الإنجليزية", "English", "Inglés"),
  "regions": ["caraibes", "grece"],
  "short": ("Premium, calme et gastronomie", "فئة راقية وهدوء وطعام متقن", "Premium, calm and fine food", "Premium, calma y gastronomía"),
  "ideal": (["Couples", "Voyage de noces", "Voyageurs qui cherchent le calme"], ["الأزواج", "شهر العسل", "المسافرون الباحثون عن الهدوء"], ["Couples", "Honeymoons", "Travellers seeking calm"], ["Parejas", "Luna de miel", "Viajeros que buscan calma"]),
  "intro": ("Compagnie premium du groupe Royal Caribbean, Celebrity propose une croisière plus calme et plus élégante : design soigné, cuisine travaillée et spa de grande qualité. Ses navires de la série Edge sont parmi les plus modernes en mer.",
            "Celebrity شركة راقية ضمن مجموعة Royal Caribbean، تقدم رحلة أهدأ وأكثر أناقة: تصميم متقن ومطبخ مدروس وسبا عالي الجودة. سفن سلسلة Edge من بين الأحدث في البحر.",
            "A premium line in the Royal Caribbean group, Celebrity offers a calmer, more elegant cruise: refined design, carefully prepared food and a high-quality spa. Its Edge Series ships are among the most modern at sea.",
            "Naviera premium del grupo Royal Caribbean, Celebrity ofrece un crucero más tranquilo y elegante: diseño cuidado, cocina elaborada y un spa de gran calidad. Sus barcos de la serie Edge están entre los más modernos del mar."),
  "hi": ([("Série Edge", "Des navires au design moderne, avec le Magic Carpet, une plateforme qui se déplace le long de la coque."), ("Gastronomie", "Des restaurants variés et une cuisine plus raffinée que la moyenne."), ("Formules tout compris", "Selon le pays de réservation, certains tarifs incluent boissons, Wi-Fi et pourboires.")],
         [("سلسلة Edge", "سفن بتصميم عصري، مع Magic Carpet، منصة تتحرك على طول جانب السفينة."), ("فن الطبخ", "مطاعم متنوعة ومطبخ أرقى من المتوسط."), ("صيغ شاملة", "حسب بلد الحجز، تشمل بعض الأسعار المشروبات والواي فاي والإكراميات.")],
         [("Edge Series", "Modern ships featuring the Magic Carpet, a platform that moves along the side of the ship."), ("Fine dining", "A variety of restaurants and food a cut above the average."), ("All-inclusive fares", "Depending on where you book, some fares include drinks, Wi-Fi and gratuities.")],
         [("Serie Edge", "Barcos de diseño moderno, con el Magic Carpet, una plataforma que se desplaza por el costado del barco."), ("Gastronomía", "Restaurantes variados y una cocina más refinada que la media."), ("Tarifas todo incluido", "Según el país de reserva, algunas tarifas incluyen bebidas, wifi y propinas.")]),
  "ships": [("Celebrity Xcel", 2025, "Edge", "3 300"), ("Celebrity Ascent", 2023, "Edge", "3 300"), ("Celebrity Beyond", 2022, "Edge", "3 300"), ("Celebrity Edge", 2018, "Edge", "2 900")],
  "inc": (["Repas au buffet et au restaurant principal", "Spectacles et musique live", "Piscines et solarium", "Selon le tarif : boissons, Wi-Fi et pourboires"], ["الوجبات في البوفيه والمطعم الرئيسي", "العروض والموسيقى الحية", "المسابح والسولاريوم", "حسب السعر: المشروبات والواي فاي والإكراميات"],
          ["Meals at the buffet and main restaurant", "Shows and live music", "Pools and solarium", "Depending on the fare: drinks, Wi-Fi and gratuities"], ["Comidas en el bufé y el restaurante principal", "Espectáculos y música en directo", "Piscinas y solárium", "Según la tarifa: bebidas, wifi y propinas"]),
  "ext": (["Restaurants de spécialités", "Spa et soins", "Excursions", "Forfaits premium (boissons, Wi-Fi plus rapide)"], ["المطاعم المتخصصة", "السبا والعلاجات", "الجولات", "باقات مميزة (مشروبات، واي فاي أسرع)"],
          ["Specialty restaurants", "Spa and treatments", "Excursions", "Premium packages (drinks, faster Wi-Fi)"], ["Restaurantes de especialidades", "Spa y tratamientos", "Excursiones", "Paquetes premium (bebidas, wifi más rápido)"]),
  "prac": (["Monnaie à bord : dollar américain", "Tenue « smart casual », avec des soirées chic", "Poisson et plats végétariens à chaque repas", "Peu d'enfants : ambiance surtout adulte"],
           ["العملة على متن السفينة: الدولار الأمريكي", "لباس «أنيق غير رسمي» مع سهرات راقية", "سمك وأطباق نباتية في كل وجبة", "أطفال قليلون: أجواء للبالغين أساساً"],
           ["Currency on board: US dollar", "Smart casual dress, with some chic evenings", "Fish and vegetarian dishes at every meal", "Few children: a mostly adult atmosphere"],
           ["Moneda a bordo: dólar estadounidense", "Vestimenta «smart casual», con noches elegantes", "Pescado y platos vegetarianos en cada comida", "Pocos niños: ambiente sobre todo adulto"]),
  "faq": ([("Celebrity est-elle plus chère ?", "Souvent un peu, mais le tarif peut inclure plus de services selon le pays de réservation. Comparez le prix total avant de décider."), ("Celebrity convient-elle à une lune de miel ?", "Oui, c'est l'un de ses points forts : ambiance calme, belles cabines avec balcon et cuisine soignée.")],
          [("هل Celebrity أغلى؟", "غالباً بقليل، لكن السعر قد يشمل خدمات أكثر حسب بلد الحجز. قارن السعر الإجمالي قبل أن تقرر."), ("هل تناسب Celebrity شهر العسل؟", "نعم، إنها من نقاط قوتها: أجواء هادئة وكبائن جميلة بشرفة ومطبخ متقن.")],
          [("Is Celebrity more expensive?", "Often a little, but the fare may include more services depending on where you book. Compare the total price before deciding."), ("Is Celebrity good for a honeymoon?", "Yes, it's one of its strengths: a calm atmosphere, lovely balcony cabins and refined food.")],
          [("¿Celebrity es más cara?", "A menudo un poco, pero la tarifa puede incluir más servicios según el país de reserva. Compare el precio total antes de decidir."), ("¿Celebrity es adecuada para una luna de miel?", "Sí, es uno de sus puntos fuertes: ambiente tranquilo, bonitos camarotes con balcón y cocina cuidada.")])},

 {"slug": "croisiere-princess.html", "name": "Princess Cruises", "img": "line-princess", "n": "17", "newest": "Star Princess", "price": "€€",
  "lang": ("Anglais", "الإنجليزية", "English", "Inglés"),
  "regions": ["caraibes", "medouest", "fjords", "asie"],
  "short": ("Croisière classique, confortable et sereine", "رحلة كلاسيكية مريحة وهادئة", "Classic, comfortable and relaxed", "Crucero clásico, cómodo y sereno"),
  "ideal": (["Couples", "Seniors", "Grands itinéraires"], ["الأزواج", "كبار السن", "المسارات الطويلة"], ["Couples", "Seniors", "Long itineraries"], ["Parejas", "Mayores", "Grandes itinerarios"]),
  "intro": ("Compagnie américaine basée en Californie, Princess propose une croisière classique et reposante : beaucoup de balcons, des spectacles soignés et un service attentif. Le médaillon connecté OceanMedallion permet d'ouvrir sa cabine ou de commander sans attendre.",
            "Princess شركة أمريكية مقرها كاليفورنيا، تقدم رحلة كلاسيكية مريحة: شرفات كثيرة وعروض متقنة وخدمة حريصة. وتسمح قلادة OceanMedallion المتصلة بفتح الكابينة أو الطلب دون انتظار.",
            "An American line based in California, Princess offers a classic, restful cruise: plenty of balconies, polished shows and attentive service. The connected OceanMedallion lets you open your cabin or order without waiting.",
            "Naviera estadounidense con sede en California, Princess ofrece un crucero clásico y relajante: muchos balcones, espectáculos cuidados y un servicio atento. El medallón conectado OceanMedallion permite abrir el camarote o pedir sin esperar."),
  "hi": ([("Classe Sphere", "Sun Princess et Star Princess, les plus grands navires de la compagnie, avec un dôme de verre au sommet."), ("OceanMedallion", "Un petit médaillon pour ouvrir sa cabine, payer et se faire livrer partout à bord."), ("Formules Plus et Premier", "Des tarifs qui ajoutent boissons, Wi-Fi et pourboires, selon le pays de réservation.")],
         [("فئة Sphere", "Sun Princess وStar Princess، أكبر سفن الشركة، بقبة زجاجية في أعلاها."), ("OceanMedallion", "قلادة صغيرة لفتح الكابينة والدفع والتوصيل في كل مكان على متن السفينة."), ("صيغتا Plus وPremier", "أسعار تضيف المشروبات والواي فاي والإكراميات حسب بلد الحجز.")],
         [("Sphere class", "Sun Princess and Star Princess, the line's largest ships, topped with a glass dome."), ("OceanMedallion", "A small medallion to open your cabin, pay and get deliveries anywhere on board."), ("Plus and Premier fares", "Fares that add drinks, Wi-Fi and gratuities, depending on where you book.")],
         [("Clase Sphere", "Sun Princess y Star Princess, los barcos más grandes de la naviera, con una cúpula de cristal en lo alto."), ("OceanMedallion", "Un pequeño medallón para abrir el camarote, pagar y recibir pedidos en todo el barco."), ("Fórmulas Plus y Premier", "Tarifas que añaden bebidas, wifi y propinas, según el país de reserva.")]),
  "ships": [("Star Princess", 2025, "Sphere", "4 300"), ("Sun Princess", 2024, "Sphere", "4 300"), ("Discovery Princess", 2022, "Royal", "3 700"), ("Enchanted Princess", 2020, "Royal", "3 700")],
  "inc": (["Repas au buffet et dans les restaurants principaux", "Spectacles et cinéma en plein air", "Piscines et espaces de détente", "Club enfants (selon l'âge)"], ["الوجبات في البوفيه والمطاعم الرئيسية", "العروض والسينما في الهواء الطلق", "المسابح وفضاءات الاسترخاء", "نادي الأطفال (حسب السن)"],
          ["Meals at the buffet and main restaurants", "Shows and open-air cinema", "Pools and relaxation areas", "Kids' club (by age)"], ["Comidas en el bufé y los restaurantes principales", "Espectáculos y cine al aire libre", "Piscinas y zonas de descanso", "Club infantil (según la edad)"]),
  "ext": (["Boissons (inclus dans certaines formules)", "Restaurants de spécialités", "Wi-Fi", "Pourboires par jour et excursions"], ["المشروبات (مشمولة في بعض الصيغ)", "المطاعم المتخصصة", "الواي فاي", "الإكراميات اليومية والجولات"],
          ["Drinks (included in some fares)", "Specialty restaurants", "Wi-Fi", "Daily gratuities and excursions"], ["Bebidas (incluidas en algunas fórmulas)", "Restaurantes de especialidades", "Wifi", "Propinas diarias y excursiones"]),
  "prac": (["Monnaie à bord : dollar américain", "Tenue décontractée, avec des soirées élégantes", "Poisson et plats végétariens à chaque repas", "Ambiance calme : idéale pour se reposer"],
           ["العملة على متن السفينة: الدولار الأمريكي", "لباس غير رسمي مع سهرات أنيقة", "سمك وأطباق نباتية في كل وجبة", "أجواء هادئة: مثالية للراحة"],
           ["Currency on board: US dollar", "Casual dress, with some elegant evenings", "Fish and vegetarian dishes at every meal", "Calm atmosphere: ideal for relaxing"],
           ["Moneda a bordo: dólar estadounidense", "Vestimenta informal, con noches elegantes", "Pescado y platos vegetarianos en cada comida", "Ambiente tranquilo: ideal para descansar"]),
  "faq": ([("Princess convient-elle aux familles ?", "Oui, avec des clubs enfants, mais son ambiance calme plaît surtout aux couples et aux voyageurs qui veulent se reposer."), ("Qu'est-ce que l'OceanMedallion ?", "Un médaillon remis à chaque passager : il ouvre la cabine, sert à payer et permet de se faire livrer boissons et repas où que vous soyez à bord.")],
          [("هل تناسب Princess العائلات؟", "نعم، بنوادٍ للأطفال، لكن أجواءها الهادئة تعجب خاصة الأزواج والمسافرين الراغبين في الراحة."), ("ما هي OceanMedallion؟", "قلادة تُسلَّم لكل راكب: تفتح الكابينة وتُستعمل للدفع وتسمح بتوصيل المشروبات والوجبات أينما كنت على متن السفينة.")],
          [("Is Princess good for families?", "Yes, with kids' clubs, but its calm atmosphere especially appeals to couples and travellers who want to relax."), ("What is the OceanMedallion?", "A medallion given to every guest: it opens your cabin, pays for purchases and lets you get drinks and meals delivered wherever you are on board.")],
          [("¿Princess es adecuada para familias?", "Sí, con clubes infantiles, pero su ambiente tranquilo gusta sobre todo a parejas y viajeros que quieren descansar."), ("¿Qué es el OceanMedallion?", "Un medallón entregado a cada pasajero: abre el camarote, sirve para pagar y permite recibir bebidas y comidas allí donde esté a bordo.")])},

 {"slug": "croisiere-aida.html", "name": "AIDA Cruises", "img": "line-aida", "n": "11", "newest": "AIDAcosma", "price": "€€",
  "lang": ("Allemand", "الألمانية", "German", "Alemán"),
  "regions": ["canaries", "medouest", "fjords", "caraibes"],
  "short": ("Croisière décontractée à l'allemande", "رحلة غير رسمية بالطابع الألماني", "Relaxed cruising, German style", "Crucero informal al estilo alemán"),
  "ideal": (["Voyageurs germanophones", "Familles", "Ambiance détendue"], ["المتحدثون بالألمانية", "العائلات", "أجواء مريحة"], ["German speakers", "Families", "Relaxed atmosphere"], ["Viajeros germanohablantes", "Familias", "Ambiente relajado"]),
  "intro": ("Compagnie allemande basée à Rostock, AIDA est la plus connue des croisières en Allemagne. Son style est simple et sportif : pas de soirée habillée, de grands buffets et beaucoup d'activités. Toute la vie à bord se déroule en allemand.",
            "AIDA شركة ألمانية مقرها روستوك، وهي الأشهر في ألمانيا. أسلوبها بسيط ورياضي: لا سهرات رسمية، وبوفيهات كبيرة وأنشطة كثيرة. كل الحياة على متن السفينة باللغة الألمانية.",
            "A German line based in Rostock, AIDA is the best-known cruise brand in Germany. Its style is simple and sporty: no formal nights, big buffets and lots of activities. Life on board takes place in German.",
            "Naviera alemana con sede en Rostock, AIDA es la más conocida en Alemania. Su estilo es sencillo y deportivo: sin noches de gala, grandes bufés y muchas actividades. Toda la vida a bordo se desarrolla en alemán."),
  "hi": ([("Ambiance décontractée", "Pas de dîner à heure fixe ni de tenue de gala : on vit la croisière à son rythme."), ("Navires au gaz naturel", "AIDAnova et AIDAcosma fonctionnent au gaz naturel liquéfié, moins polluant."), ("Hiver au soleil", "Des croisières aux Canaries toute l'année, idéales pour fuir le froid.")],
         [("أجواء مريحة", "لا عشاء بموعد ثابت ولا لباس رسمي: تعيش الرحلة على إيقاعك."), ("سفن بالغاز الطبيعي", "تعمل AIDAnova وAIDAcosma بالغاز الطبيعي المسال، الأقل تلويثاً."), ("شتاء مشمس", "رحلات إلى جزر الكناري طوال السنة، مثالية للهروب من البرد.")],
         [("Relaxed atmosphere", "No fixed dinner time and no formal wear: you cruise at your own pace."), ("LNG-powered ships", "AIDAnova and AIDAcosma run on liquefied natural gas, which pollutes less."), ("Winter sun", "Canary Islands cruises all year round, ideal for escaping the cold.")],
         [("Ambiente relajado", "Sin hora fija para cenar ni ropa de gala: vive el crucero a su ritmo."), ("Barcos de gas natural", "AIDAnova y AIDAcosma funcionan con gas natural licuado, menos contaminante."), ("Invierno al sol", "Cruceros por Canarias todo el año, ideales para huir del frío.")]),
  "ships": [("AIDAcosma", 2021, "Helios", "5 200"), ("AIDAnova", 2018, "Helios", "5 200"), ("AIDAperla", 2017, "Hyperion", "3 300"), ("AIDAprima", 2016, "Hyperion", "3 300")],
  "inc": (["Repas aux buffets", "Selon le tarif : boissons aux repas des buffets", "Spectacles et animations", "Piscines et espaces sportifs"], ["الوجبات في البوفيهات", "حسب السعر: المشروبات مع وجبات البوفيه", "العروض والأنشطة", "المسابح والفضاءات الرياضية"],
          ["Buffet meals", "Depending on the fare: drinks with buffet meals", "Shows and entertainment", "Pools and sports areas"], ["Comidas en los bufés", "Según la tarifa: bebidas en las comidas del bufé", "Espectáculos y animación", "Piscinas y zonas deportivas"]),
  "ext": (["Restaurants à la carte", "Boissons hors des repas", "Wi-Fi", "Excursions et spa"], ["المطاعم حسب القائمة", "المشروبات خارج الوجبات", "الواي فاي", "الجولات والسبا"],
          ["À la carte restaurants", "Drinks outside mealtimes", "Wi-Fi", "Excursions and spa"], ["Restaurantes a la carta", "Bebidas fuera de las comidas", "Wifi", "Excursiones y spa"]),
  "prac": (["Monnaie à bord : euro", "Langue à bord : allemand, avec un peu d'anglais", "Poisson et plats végétariens à chaque repas", "Certains itinéraires des Canaries font escale au Maroc"],
           ["العملة على متن السفينة: اليورو", "اللغة على متن السفينة: الألمانية مع قليل من الإنجليزية", "سمك وأطباق نباتية في كل وجبة", "بعض مسارات جزر الكناري تتوقف في المغرب"],
           ["Currency on board: euro", "Language on board: German, with a little English", "Fish and vegetarian dishes at every meal", "Some Canary Islands itineraries call in Morocco"],
           ["Moneda a bordo: euro", "Idioma a bordo: alemán, con algo de inglés", "Pescado y platos vegetarianos en cada comida", "Algunos itinerarios por Canarias hacen escala en Marruecos"]),
  "faq": ([("Faut-il parler allemand pour partir avec AIDA ?", "C'est préférable : les spectacles, les annonces et la plupart des activités sont en allemand. L'équipage parle aussi anglais pour l'essentiel."), ("AIDA convient-elle aux familles ?", "Oui : clubs enfants, cabines familiales et beaucoup d'activités sportives à bord.")],
          [("هل يجب التحدث بالألمانية للسفر مع AIDA؟", "يُفضَّل ذلك: العروض والإعلانات وأغلب الأنشطة بالألمانية. ويتحدث الطاقم الإنجليزية أيضاً للأمور الأساسية."), ("هل تناسب AIDA العائلات؟", "نعم: نوادٍ للأطفال وكبائن عائلية وأنشطة رياضية كثيرة على متن السفينة.")],
          [("Do you need to speak German to sail with AIDA?", "It helps: shows, announcements and most activities are in German. The crew also speaks English for the essentials."), ("Is AIDA good for families?", "Yes: kids' clubs, family cabins and lots of sports activities on board.")],
          [("¿Hay que hablar alemán para viajar con AIDA?", "Es preferible: los espectáculos, los anuncios y la mayoría de actividades son en alemán. La tripulación también habla inglés para lo esencial."), ("¿AIDA es adecuada para familias?", "Sí: clubes infantiles, camarotes familiares y muchas actividades deportivas a bordo.")])},

 {"slug": "croisiere-ponant.html", "name": "Ponant", "img": "line-ponant", "n": "14", "newest": "Le Commandant Charcot", "price": "€€€€",
  "lang": ("Français et anglais", "الفرنسية والإنجليزية", "French and English", "Francés e inglés"),
  "regions": ["fjords", "grece", "medouest", "caraibes"],
  "short": ("Petits navires de luxe et expéditions", "سفن فاخرة صغيرة ورحلات استكشافية", "Small luxury ships and expeditions", "Pequeños barcos de lujo y expediciones"),
  "ideal": (["Voyageurs francophones", "Expéditions polaires", "Croisière intimiste"], ["المتحدثون بالفرنسية", "الرحلات القطبية", "رحلة حميمية"], ["French speakers", "Polar expeditions", "Intimate cruising"], ["Viajeros francófonos", "Expediciones polares", "Crucero íntimo"]),
  "intro": ("Compagnie française basée à Marseille, Ponant navigue avec de petits navires de luxe de quelques centaines de passagers au plus. Ils entrent dans des ports et des fjords inaccessibles aux grands paquebots. C'est aussi une référence des expéditions en Arctique et en Antarctique.",
            "Ponant شركة فرنسية مقرها مرسيليا، تبحر بسفن فاخرة صغيرة لا تتجاوز بضع مئات من الركاب. تدخل موانئ ومضايق لا تصلها السفن الكبيرة. وهي أيضاً مرجع في الرحلات الاستكشافية إلى القطبين الشمالي والجنوبي.",
            "A French line based in Marseille, Ponant sails small luxury ships carrying a few hundred guests at most. They reach ports and fjords that big ships cannot. It is also a leading name in Arctic and Antarctic expeditions.",
            "Naviera francesa con sede en Marsella, Ponant navega con pequeños barcos de lujo de unos cientos de pasajeros como máximo. Llegan a puertos y fiordos inaccesibles para los grandes barcos. También es una referencia en expediciones al Ártico y la Antártida."),
  "hi": ([("Le Commandant Charcot", "Un navire de croisière brise-glace capable de naviguer jusqu'au pôle Nord."), ("Petits navires", "Peu de passagers, pas de file d'attente et des escales dans des lieux préservés."), ("Tout compris", "Selon l'offre, boissons, Wi-Fi et pourboires sont inclus dans le prix.")],
         [("Le Commandant Charcot", "سفينة رحلات كاسحة للجليد قادرة على الإبحار حتى القطب الشمالي."), ("سفن صغيرة", "ركاب قليلون ولا طوابير، ومحطات في أماكن محفوظة."), ("كل شيء مشمول", "حسب العرض، المشروبات والواي فاي والإكراميات مشمولة في السعر.")],
         [("Le Commandant Charcot", "An icebreaking cruise ship able to sail all the way to the North Pole."), ("Small ships", "Few guests, no queues and port calls in unspoilt places."), ("All-inclusive", "Depending on the offer, drinks, Wi-Fi and gratuities are included in the price.")],
         [("Le Commandant Charcot", "Un barco de crucero rompehielos capaz de navegar hasta el Polo Norte."), ("Barcos pequeños", "Pocos pasajeros, sin colas y escalas en lugares preservados."), ("Todo incluido", "Según la oferta, bebidas, wifi y propinas están incluidas en el precio.")]),
  "ships": [("Le Commandant Charcot", 2021, "Brise-glace", "245"), ("Le Jacques Cartier", 2020, "Explorer", "180"), ("Le Bougainville", 2019, "Explorer", "180"), ("Le Lapérouse", 2018, "Explorer", "180")],
  "inc": (["Pension complète", "Selon l'offre : boissons, Wi-Fi et pourboires", "Conférences et animations", "Sorties en Zodiac lors des expéditions"], ["إقامة كاملة", "حسب العرض: المشروبات والواي فاي والإكراميات", "محاضرات وأنشطة", "جولات بقوارب Zodiac في الرحلات الاستكشافية"],
          ["Full board", "Depending on the offer: drinks, Wi-Fi and gratuities", "Talks and entertainment", "Zodiac outings on expeditions"], ["Pensión completa", "Según la oferta: bebidas, wifi y propinas", "Conferencias y animación", "Salidas en zódiac en las expediciones"]),
  "ext": (["Excursions aux escales", "Spa et soins", "Certains vins et champagnes", "Vols jusqu'au port de départ"], ["الجولات في المحطات", "السبا والعلاجات", "بعض أنواع المشروبات الفاخرة", "الرحلات الجوية حتى ميناء الانطلاق"],
          ["Shore excursions", "Spa and treatments", "Some premium wines and champagnes", "Flights to the departure port"], ["Excursiones en las escalas", "Spa y tratamientos", "Algunos vinos y champanes", "Vuelos hasta el puerto de salida"]),
  "prac": (["Monnaie à bord : euro", "Tenue élégante mais sans contrainte", "Poisson et plats végétariens à chaque repas", "Peu d'enfants : ambiance surtout adulte"],
           ["العملة على متن السفينة: اليورو", "لباس أنيق دون تكلّف", "سمك وأطباق نباتية في كل وجبة", "أطفال قليلون: أجواء للبالغين أساساً"],
           ["Currency on board: euro", "Elegant but relaxed dress", "Fish and vegetarian dishes at every meal", "Few children: a mostly adult atmosphere"],
           ["Moneda a bordo: euro", "Vestimenta elegante pero sin rigidez", "Pescado y platos vegetarianos en cada comida", "Pocos niños: ambiente sobre todo adulto"]),
  "faq": ([("Parle-t-on français à bord ?", "Oui : Ponant est une compagnie française, la vie à bord se déroule en français et en anglais."), ("Pourquoi Ponant est-elle plus chère ?", "Les navires sont petits et le prix comprend souvent plus de services. Les expéditions polaires demandent aussi des navires et des guides spécialisés.")],
          [("هل يُتحدث بالفرنسية على متن السفينة؟", "نعم: Ponant شركة فرنسية، والحياة على متن السفينة بالفرنسية والإنجليزية."), ("لماذا Ponant أغلى؟", "السفن صغيرة والسعر يشمل غالباً خدمات أكثر. كما تتطلب الرحلات القطبية سفناً ومرشدين متخصصين.")],
          [("Is French spoken on board?", "Yes: Ponant is a French line, and life on board takes place in French and English."), ("Why is Ponant more expensive?", "The ships are small and the price often includes more services. Polar expeditions also require specialised ships and guides.")],
          [("¿Se habla francés a bordo?", "Sí: Ponant es una naviera francesa, la vida a bordo se desarrolla en francés e inglés."), ("¿Por qué Ponant es más cara?", "Los barcos son pequeños y el precio suele incluir más servicios. Las expediciones polares también requieren barcos y guías especializados.")])},

 {"slug": "croisiere-explora-journeys.html", "name": "Explora Journeys", "img": "line-explora", "n": "3", "newest": "EXPLORA III", "price": "€€€€",
  "lang": ("Anglais", "الإنجليزية", "English", "Inglés"),
  "regions": ["medouest", "grece", "fjords", "caraibes"],
  "short": ("Luxe tout compris, esprit océan", "فخامة شاملة بروح المحيط", "All-inclusive ocean luxury", "Lujo todo incluido, espíritu oceánico"),
  "ideal": (["Couples", "Voyage de noces", "Amateurs de luxe"], ["الأزواج", "شهر العسل", "محبو الفخامة"], ["Couples", "Honeymoons", "Luxury lovers"], ["Parejas", "Luna de miel", "Amantes del lujo"]),
  "intro": ("Marque de luxe du groupe MSC, Explora Journeys propose des navires où toutes les cabines sont des suites avec terrasse. Le prix comprend l'essentiel, la cuisine est variée et les escales sont souvent longues, avec des nuits au port.",
            "Explora Journeys علامة فاخرة ضمن مجموعة MSC، تقدم سفناً كل كبائنها أجنحة بشرفة. السعر يشمل الأساسي، والمطبخ متنوع، والمحطات غالباً طويلة مع ليالٍ في الميناء.",
            "The luxury brand of the MSC Group, Explora Journeys offers ships where every cabin is a suite with a terrace. The price covers the essentials, the food is varied and port calls are often long, with overnights in port.",
            "Marca de lujo del grupo MSC, Explora Journeys ofrece barcos en los que todos los camarotes son suites con terraza. El precio cubre lo esencial, la cocina es variada y las escalas suelen ser largas, con noches en puerto."),
  "hi": ([("Que des suites", "Chaque suite donne sur la mer avec une terrasse privée."), ("Tout compris", "Boissons, Wi-Fi, pourboires et la plupart des restaurants sont inclus."), ("Flotte récente", "Des navires mis en service depuis 2023, avec trois autres attendus d'ici 2028.")],
         [("أجنحة فقط", "كل جناح يطل على البحر بشرفة خاصة."), ("كل شيء مشمول", "المشروبات والواي فاي والإكراميات وأغلب المطاعم مشمولة."), ("أسطول حديث", "سفن دخلت الخدمة منذ 2023، مع ثلاث أخرى منتظرة قبل 2028.")],
         [("Suites only", "Every suite faces the sea and has a private terrace."), ("All-inclusive", "Drinks, Wi-Fi, gratuities and most restaurants are included."), ("Recent fleet", "Ships in service since 2023, with three more expected by 2028.")],
         [("Solo suites", "Cada suite da al mar y tiene terraza privada."), ("Todo incluido", "Bebidas, wifi, propinas y la mayoría de restaurantes están incluidos."), ("Flota reciente", "Barcos en servicio desde 2023, con otros tres previstos de aquí a 2028.")]),
  "ships": [("EXPLORA III", 2026, "Explora", "900"), ("EXPLORA II", 2024, "Explora", "900"), ("EXPLORA I", 2023, "Explora", "900")],
  "inc": (["Repas dans la plupart des restaurants", "Boissons, y compris les vins sélectionnés", "Wi-Fi et pourboires", "Spectacles, musique live et centre de bien-être"], ["الوجبات في أغلب المطاعم", "المشروبات بما فيها المختارة", "الواي فاي والإكراميات", "العروض والموسيقى الحية ومركز العافية"],
          ["Meals in most restaurants", "Drinks, including selected wines", "Wi-Fi and gratuities", "Shows, live music and wellness centre"], ["Comidas en la mayoría de restaurantes", "Bebidas, incluidos vinos seleccionados", "Wifi y propinas", "Espectáculos, música en directo y centro de bienestar"]),
  "ext": (["Restaurant gastronomique", "Soins au spa", "Excursions", "Vins et alcools haut de gamme"], ["المطعم الراقي", "علاجات السبا", "الجولات", "المشروبات الفاخرة"],
          ["Fine-dining restaurant", "Spa treatments", "Excursions", "Premium wines and spirits"], ["Restaurante gastronómico", "Tratamientos de spa", "Excursiones", "Vinos y licores premium"]),
  "prac": (["Monnaie à bord : euro ou dollar selon l'itinéraire", "Tenue élégante et décontractée", "Poisson et plats végétariens à chaque repas", "Ambiance calme, idéale pour les couples"],
           ["العملة على متن السفينة: اليورو أو الدولار حسب المسار", "لباس أنيق ومريح", "سمك وأطباق نباتية في كل وجبة", "أجواء هادئة مثالية للأزواج"],
           ["Currency on board: euro or dollar, depending on the itinerary", "Elegant, relaxed dress", "Fish and vegetarian dishes at every meal", "A calm atmosphere, ideal for couples"],
           ["Moneda a bordo: euro o dólar según el itinerario", "Vestimenta elegante e informal", "Pescado y platos vegetarianos en cada comida", "Ambiente tranquilo, ideal para parejas"]),
  "faq": ([("Explora Journeys, c'est MSC ?", "Elle appartient au même groupe, mais c'est une marque à part : navires plus petits, que des suites et une formule tout compris."), ("Peut-on partir avec des enfants ?", "Oui, un club accueille les enfants, mais l'ambiance reste surtout calme et adulte.")],
          [("هل Explora Journeys هي MSC؟", "تنتمي إلى نفس المجموعة، لكنها علامة مستقلة: سفن أصغر وأجنحة فقط وصيغة شاملة."), ("هل يمكن السفر مع الأطفال؟", "نعم، يستقبل نادٍ الأطفال، لكن الأجواء تبقى هادئة وموجهة للبالغين أساساً.")],
          [("Is Explora Journeys the same as MSC?", "It belongs to the same group, but it's a separate brand: smaller ships, suites only and an all-inclusive approach."), ("Can you travel with children?", "Yes, there is a kids' club, but the atmosphere is mostly calm and adult.")],
          [("¿Explora Journeys es MSC?", "Pertenece al mismo grupo, pero es una marca aparte: barcos más pequeños, solo suites y fórmula todo incluido."), ("¿Se puede viajar con niños?", "Sí, hay un club infantil, pero el ambiente es sobre todo tranquilo y adulto.")])},
]
BY_NAME = {l["name"]: l for l in LINES}
LINE_PAGES = [HUB] + [l["slug"] for l in LINES]

TITLE = ("{n} : navires, ambiance, ce qui est inclus | Voyaveo", "{n}: السفن والأجواء وما هو مشمول | Voyaveo", "{n}: ships, atmosphere, what's included | Voyaveo", "{n}: barcos, ambiente, qué incluye | Voyaveo")
DESC = ("Tout savoir sur {n} : ambiance à bord, flotte, cabines, ce qui est inclus, langue et infos pratiques, pour choisir votre croisière en confiance.",
        "كل ما يجب معرفته عن {n}: الأجواء والأسطول والكبائن وما هو مشمول واللغة والمعلومات العملية، لتختار رحلتك البحرية بثقة.",
        "Everything about {n}: atmosphere on board, fleet, cabins, what's included, language and practical info, to choose your cruise with confidence.",
        "Todo sobre {n}: ambiente a bordo, flota, camarotes, qué incluye, idioma e información práctica, para elegir su crucero con confianza.")

ICO = {
 "ship": '<path d="M3 17l2 3h14l2-3"/><path d="M5 17V11l7-3 7 3v6"/><path d="M12 8V4M9 4h6"/>',
 "ok": '<path d="M5 12l4 4 10-10"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
}
SV = lambda k: f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICO[k]}</svg>'


def fdate(lang):
    y, m, d = CHECKED.split("-")
    return f"{d}/{m}/{y}"


def build_lines(lang, P, page, head_bg, url, t_home):
    k = LI[lang]
    x = {kk: v[k] for kk, v in X.items()}
    arrow = "←" if lang == "ar" else "→"
    rname = {c["key"]: c["name"][lang] for c in CRUISES}
    sep = "، " if lang == "ar" else ", "

    def crumbs(last):
        parts = [("index.html", t_home), ("croisieres.html", x["crumb_c"])] + ([(HUB, x["crumb_l"])] if last else [])
        s = "".join(f'<a href="{h}">{n}</a><span aria-hidden="true">/</span>' for h, n in parts)
        return f'<nav class="crumbs" aria-label="breadcrumb">{s}<span aria-current="page">{last or x["crumb_l"]}</span></nav>', parts

    def hero(img, cr, h1, sub, chips=""):
        return f'<section class="band ahead wide" style="{head_bg(img)}"><div class="wrap">{cr}<h1>{h1}</h1><p class="meta">{sub}</p>{chips}</div></section>'

    def ld(fname, parts, name, qa):
        if not url:
            return ""
        items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(lang, h)} for i, (h, n) in enumerate(parts)]
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": name, "item": url(lang, fname)})
        d = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items},
             {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>"

    def faq(qa):
        f = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qa)
        return (f'<section class="band" id="faq"><div class="wrap faqw"><div><h2>{x["faq_h"]}</h2><p>{x["faq_p"]}</p>'
                f'<a class="btn" href="budget.html">{x["faq_b"]}</a></div><div class="faq">{f}</div></div></section>')

    def lcard(l, cur=None):
        return (f'<a class="lc{" on" if l is cur else ""}" href="{l["slug"]}"><img src="{P}assets/img/{l["img"]}.jpg" alt="" loading="lazy">'
                f'<span class="lc-t"><b>{l["name"]}</b><small>{l["short"][k]}</small></span><span class="lc-a" aria-hidden="true">{arrow}</span></a>')

    note = f'<p class="small lchk">{x["checked"].format(d=fdate(lang))}</p>'

    # ---------- Une page par compagnie
    for l in LINES:
        cr, parts = crumbs(l["name"])
        chips = '<div class="lchips">' + "".join(f"<span>{c}</span>" for c in l["ideal"][k]) + "</div>"
        stats = [(l["n"], x["st"][0]), (l["newest"], x["st"][1]), (l["lang"][k], x["st"][2]), (l["price"], x["st"][3])]
        stats_h = '<div class="wstats lst"><div class="wrap">' + "".join(f"<span><b>{a}</b>{b}</span>" for a, b in stats) + "</div></div>"
        toc = (f'<div class="csub"><nav class="ctoc wrap" id="ctoc" aria-label="{x["nav"][0]}">'
               + "".join(f'<a href="#{a}">{b}</a>' for a, b in zip(("ambiance", "flotte", "inclus", "cabines", "pratique", "faq"), x["nav"])) + "</nav></div>")
        hi = '<div class="tips">' + "".join(f'<div class="tip"><span aria-hidden="true">{i + 1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(l["hi"][k])) + "</div>"
        rows = "".join(f"<tr><th scope=row>{n}</th><td>{y}</td><td>{c}</td><td>{p}</td></tr>" for n, y, c, p in l["ships"])
        table = f'<div class="ftab"><table><thead><tr>{"".join(f"<th scope=col>{h}</th>" for h in x["th"])}</tr></thead><tbody>{rows}</tbody></table></div>'
        li = lambda items, ic: "".join(f"<li>{SV(ic)}<span>{s}</span></li>" for s in items)
        incl = (f'<div class="incl"><div class="incl-b ok"><h3>{x["inc"]}</h3><ul>{li(l["inc"][k], "ok")}</ul></div>'
                f'<div class="incl-b plus"><h3>{x["ext"]}</h3><ul>{li(l["ext"][k], "plus")}</ul></div></div>')
        cabs = '<div class="tips">' + "".join(f'<div class="tip"><span aria-hidden="true">{i + 1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(x["cabs"])) + "</div>"
        regs = "".join(f'<a href="croisieres.html#cr-{r}">{rname[r]}</a>' for r in l["regions"] if r in rname)
        prac = f'<ul class="prac">{li(l["prac"][k], "info")}</ul>'
        cta = (f'<div class="lcta"><div><h3>{x["cta_h"]}</h3><p>{x["cta_p"]}</p></div>'
               f'<a class="btn" data-aff="expedia_croisieres" href="#">{x["cta_b"]} · {l["name"]}</a></div>')
        others = "".join(lcard(o) for o in LINES if o is not l)
        from itin_pages import line_itins, T as IT
        its = line_itins(l["name"])
        itsec = ""
        if its:
            items = "".join(f'<a class="lc itc" href="{i["fname"]}"><img src="{P}assets/img/{l["img"]}.jpg" alt="" loading="lazy"><span class="lc-t"><small class="itc-m">{IT["nights"][k].format(n=i["nights"])}</small><b>{i["title"][k]}</b></span><span class="lc-a" aria-hidden="true">{arrow}</span></a>' for i in its)
            itsec = f'<section class="band"><div class="wrap"><h2>{x["itins_h"]}</h2><div class="lcs">{items}</div><p class="lmore"><a href="itineraires-croisiere.html">{x["itins_all"]} {arrow}</a></p></div></section>'
        body = (hero(l["img"], cr, l["name"], l["short"][k], chips) + stats_h + toc
                + f'<section class="band" id="ambiance"><div class="wrap"><h2>{x["amb_h"]}</h2><p class="lead lintro">{l["intro"][k]}</p><h3 class="sub-h">{x["hi_h"]}</h3>{hi}{cta}</div></section>'
                + f'<section class="band sand" id="flotte"><div class="wrap"><h2>{x["fleet_h"]}</h2><p class="lead">{x["fleet_p"]}</p>{table}{note}</div></section>'
                + f'<section class="band" id="inclus"><div class="wrap"><h2>{x["inc_h"]}</h2><p class="lead">{x["inc_p"]}</p>{incl}</div></section>'
                + f'<section class="band sand" id="cabines"><div class="wrap"><h2>{x["cab_h"]}</h2>{cabs}<p class="lmore"><a href="blog-choisir-sa-cabine-de-croisiere.html">{x["cab_more"]} {arrow}</a></p></div></section>'
                + f'<section class="band" id="pratique"><div class="wrap"><h2>{x["prac_h"]}</h2>{prac}<h3 class="sub-h">{x["reg_h"]}</h3><p class="lead">{x["reg_p"]}</p><div class="pt-r lregs">{regs}</div>{cta}</div></section>'
                + itsec
                + f'<section class="band sand"><div class="wrap"><h2>{x["others"]}</h2><div class="lcs">{others}</div><p class="lmore"><a href="{HUB}">{x["compare"]} {arrow}</a></p></div></section>'
                + faq(l["faq"][k]))
        page(l["slug"], TITLE[k].format(n=l["name"]), DESC[k].format(n=l["name"]), body, "croisieres.html",
             head=ld(l["slug"], parts, l["name"], l["faq"][k]))

    # ---------- Comparatif
    cr, parts = crumbs(None)
    cards = "".join(lcard(l) for l in LINES)
    th = "".join(f"<th scope=col>{h}</th>" for h in x["tab_th"])
    rows = "".join(f'<tr><th scope=row><a href="{l["slug"]}">{l["name"]}</a></th><td>{l["short"][k]}</td><td>{sep.join(l["ideal"][k])}</td>'
                   f'<td>{l["n"]}</td><td>{l["lang"][k]}</td><td><b>{l["price"]}</b></td></tr>' for l in LINES)
    table = f'<div class="ftab ftab-c"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div><p class="small">{x["price_note"]}</p>{note}'
    how = '<div class="tips">' + "".join(f'<div class="tip"><span aria-hidden="true">{i + 1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(x["how"])) + "</div>"
    cta = (f'<div class="lcta"><div><h3>{x["cta_b"]}</h3><p>{x["cta_p"]}</p></div>'
           f'<a class="btn" data-aff="expedia_croisieres" href="#">{x["cta_b"]}</a></div>')
    body = (hero("line-msc", cr, x["hub_h1"], x["hub_sub"])
            + f'<section class="band" id="compagnies"><div class="wrap"><h2>{x["hub_cards"]}</h2><div class="lcs">{cards}</div><p class="lmore"><a href="itineraires-croisiere.html">{x["itins_all"]} {arrow}</a></p></div></section>'
            + f'<section class="band sand" id="comparatif"><div class="wrap"><h2>{x["tab_h"]}</h2>{table}</div></section>'
            + f'<section class="band" id="choisir"><div class="wrap"><h2>{x["how_h"]}</h2>{how}{cta}</div></section>'
            + faq(x["hub_faq"]))
    page(HUB, x["hub_title"], x["hub_desc"], body, "croisieres.html", head=ld(HUB, parts, x["crumb_l"], x["hub_faq"]))
