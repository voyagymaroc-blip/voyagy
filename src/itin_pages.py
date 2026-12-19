# Itinéraires de croisière : une page par itinéraire publié (jour par jour, carte, visa), sans prix ni horaire inventé.
import json
from seamap import seamap
from lines_pages import BY_NAME, X as LX, CHECKED, fdate

LI = {"fr": 0, "ar": 1, "en": 2, "es": 3}
HUB = "itineraires-croisiere.html"

C = {"PT": ("Portugal", "البرتغال", "Portugal", "Portugal"), "MA": ("Maroc", "المغرب", "Morocco", "Marruecos"), "ES": ("Espagne", "إسبانيا", "Spain", "España"),
     "IT": ("Italie", "إيطاليا", "Italy", "Italia"), "US": ("États-Unis", "الولايات المتحدة", "United States", "Estados Unidos"),
     "SX": ("Saint-Martin", "سانت مارتن", "Sint Maarten", "San Martín"), "VI": ("Îles Vierges (É.-U.)", "جزر العذراء الأمريكية", "US Virgin Islands", "Islas Vírgenes (EE. UU.)"),
     "BS": ("Bahamas", "جزر البهاما", "Bahamas", "Bahamas"), "GR": ("Grèce", "اليونان", "Greece", "Grecia"), "TR": ("Turquie", "تركيا", "Türkiye", "Turquía"),
     "AE": ("Émirats", "الإمارات", "UAE", "Emiratos"), "QA": ("Qatar", "قطر", "Qatar", "Catar"), "BH": ("Bahreïn", "البحرين", "Bahrain", "Baréin"),
     "GB": ("Royaume-Uni", "المملكة المتحدة", "United Kingdom", "Reino Unido"), "NO": ("Norvège", "النرويج", "Norway", "Noruega"), "SJ": ("Svalbard (Norvège)", "سفالبارد (النرويج)", "Svalbard (Norway)", "Svalbard (Noruega)")}

PORTS = {
 "lis": (38.70, -9.14, "PT", ("Lisbonne", "لشبونة", "Lisbon", "Lisboa")), "tng": (35.79, -5.81, "MA", ("Tanger", "طنجة", "Tangier", "Tánger")),
 "agp": (36.71, -4.42, "ES", ("Malaga", "مالقة", "Málaga", "Málaga")), "pmi": (39.56, 2.63, "ES", ("Palma de Majorque", "بالما دي مايوركا", "Palma de Mallorca", "Palma de Mallorca")),
 "bcn": (41.36, 2.18, "ES", ("Barcelone", "برشلونة", "Barcelona", "Barcelona")), "sav": (44.31, 8.48, "IT", ("Savone", "سافونا", "Savona", "Savona")),
 "cas": (33.61, -7.61, "MA", ("Casablanca", "الدار البيضاء", "Casablanca", "Casablanca")), "cad": (36.53, -6.29, "ES", ("Cadix", "قادس", "Cádiz", "Cádiz")),
 "mia": (25.77, -80.17, "US", ("Miami", "ميامي", "Miami", "Miami")), "sxm": (18.02, -63.05, "SX", ("Philipsburg", "فيليبسبورغ", "Philipsburg", "Philipsburg")),
 "stt": (18.34, -64.93, "VI", ("Charlotte Amalie (Saint-Thomas)", "شارلوت أمالي (سانت توماس)", "Charlotte Amalie (St. Thomas)", "Charlotte Amalie (St. Thomas)")),
 "coc": (25.82, -77.94, "BS", ("Perfect Day at CocoCay", "Perfect Day at CocoCay", "Perfect Day at CocoCay", "Perfect Day at CocoCay")),
 "pir": (37.93, 23.63, "GR", ("Le Pirée (Athènes)", "بيرايوس (أثينا)", "Piraeus (Athens)", "El Pireo (Atenas)")), "jmk": (37.45, 25.32, "GR", ("Mykonos", "ميكونوس", "Mykonos", "Miconos")),
 "kus": (37.86, 27.25, "TR", ("Kuşadası (Éphèse)", "كوشاداسي (أفسس)", "Kuşadası (Ephesus)", "Kuşadası (Éfeso)")), "rho": (36.45, 28.23, "GR", ("Rhodes", "رودس", "Rhodes", "Rodas")),
 "jtr": (36.40, 25.43, "GR", ("Santorin", "سانتوريني", "Santorini", "Santorini")), "hyd": (37.35, 23.47, "GR", ("Hydra", "هيدرا", "Hydra", "Hidra")),
 "auh": (24.52, 54.37, "AE", ("Abou Dhabi", "أبوظبي", "Abu Dhabi", "Abu Dabi")), "sby": (24.33, 52.60, "AE", ("Île de Sir Bani Yas", "جزيرة صير بني ياس", "Sir Bani Yas Island", "Isla de Sir Bani Yas")),
 "dxb": (25.27, 55.27, "AE", ("Dubaï", "دبي", "Dubai", "Dubái")), "doh": (25.29, 51.55, "QA", ("Doha", "الدوحة", "Doha", "Doha")),
 "bah": (26.23, 50.58, "BH", ("Manama", "المنامة", "Manama", "Manama")), "sou": (50.90, -1.40, "GB", ("Southampton", "ساوثهامبتون", "Southampton", "Southampton")),
 "hau": (59.41, 5.27, "NO", ("Haugesund", "هاوغيسوند", "Haugesund", "Haugesund")), "bgo": (60.39, 5.32, "NO", ("Bergen", "بيرغن", "Bergen", "Bergen")),
 "old": (61.84, 6.81, "NO", ("Olden", "أولدن", "Olden", "Olden")), "svg": (58.97, 5.73, "NO", ("Stavanger", "ستافانغر", "Stavanger", "Stavanger")),
 "lyr": (78.22, 15.63, "SJ", ("Longyearbyen", "لونغياربين", "Longyearbyen", "Longyearbyen")), "hor": (77.00, 15.60, "SJ", ("Hornsund", "هورنسوند", "Hornsund", "Hornsund")),
 "bel": (77.60, 14.50, "SJ", ("Bellsund", "بيلسوند", "Bellsund", "Bellsund")), "mon": (79.60, 12.70, "SJ", ("Glacier Monacobreen", "نهر موناكوبرين الجليدي", "Monacobreen glacier", "Glaciar Monacobreen")),
}

# stops : (jour ou None, type, port) · type : dep = départ, port = escale, sea = en mer, arr = arrivée
# legs : points de passage en mer entre les ports de la carte (dans l'ordre ; boucle = retour au départ)
ITINS = [
 {"slug": "maroc-espagne-lisbonne-barcelone", "line": "MSC Croisières", "ship": "MSC Seaview", "nights": 7, "region": "medouest", "loop": False,
  "title": ("Maroc et Espagne : de Lisbonne à Barcelone", "المغرب وإسبانيا: من لشبونة إلى برشلونة", "Morocco and Spain: Lisbon to Barcelona", "Marruecos y España: de Lisboa a Barcelona"),
  "intro": ("Une traversée qui relie l'Atlantique à la Méditerranée, avec une escale à Tanger, la Costa del Sol et les Baléares.",
            "رحلة تربط الأطلسي بالبحر المتوسط، مع محطة في طنجة وكوستا ديل سول وجزر البليار.",
            "A voyage linking the Atlantic and the Mediterranean, with a call in Tangier, the Costa del Sol and the Balearics.",
            "Una travesía que une el Atlántico y el Mediterráneo, con escala en Tánger, la Costa del Sol y las Baleares."),
  "season": ("Proposé surtout au printemps, quand les navires rejoignent la Méditerranée.", "يُقترح أساساً في الربيع، حين تعود السفن إلى البحر المتوسط.",
             "Mostly offered in spring, when ships move back to the Mediterranean.", "Se ofrece sobre todo en primavera, cuando los barcos vuelven al Mediterráneo."),
  "stops": [(None, "dep", "lis"), (None, "port", "tng"), (None, "port", "agp"), (None, "port", "pmi"), (None, "arr", "bcn")],
  "legs": [[(38.4, -9.6), (36.9, -9.2), (36.0, -6.6)], [(35.97, -5.5), (36.3, -4.9)], [(36.4, -2.5), (37.6, 0.3), (38.7, 2.2), (39.3, 2.6)], [(39.4, 2.2), (40.2, 2.0), (41.0, 2.5)]],
  "visa": ("Portugal et Espagne : visa Schengen pour un passeport marocain. Escale de Tanger : aucune formalité pour les citoyens marocains.",
           "البرتغال وإسبانيا: تأشيرة شنغن لحاملي الجواز المغربي. محطة طنجة: لا إجراءات للمواطنين المغاربة.",
           "Portugal and Spain: Schengen visa for a Moroccan passport. Tangier call: no formalities for Moroccan citizens.",
           "Portugal y España: visado Schengen para un pasaporte marroquí. Escala en Tánger: sin trámites para los ciudadanos marroquíes.")},

 {"slug": "maroc-andalousie-savone-malaga", "line": "Costa Croisières", "ship": "Costa Fascinosa", "nights": 7, "region": "medouest", "loop": False,
  "title": ("Maroc et Andalousie : de Savone à Malaga", "المغرب والأندلس: من سافونا إلى مالقة", "Morocco and Andalusia: Savona to Málaga", "Marruecos y Andalucía: de Savona a Málaga"),
  "intro": ("De la Riviera italienne à l'Andalousie, avec deux escales au Maroc : Tanger et Casablanca.",
            "من الريفييرا الإيطالية إلى الأندلس، مع محطتين في المغرب: طنجة والدار البيضاء.",
            "From the Italian Riviera to Andalusia, with two calls in Morocco: Tangier and Casablanca.",
            "De la Riviera italiana a Andalucía, con dos escalas en Marruecos: Tánger y Casablanca."),
  "season": ("Proposé surtout en automne, quand les navires partent vers l'Atlantique.", "يُقترح أساساً في الخريف، حين تتجه السفن نحو الأطلسي.",
             "Mostly offered in autumn, when ships head for the Atlantic.", "Se ofrece sobre todo en otoño, cuando los barcos se dirigen al Atlántico."),
  "stops": [(None, "dep", "sav"), (None, "port", "bcn"), (None, "port", "tng"), (None, "port", "cas"), (None, "port", "cad"), (None, "arr", "agp")],
  "legs": [[(43.6, 8.0), (42.6, 5.5), (41.9, 3.6)], [(40.4, 2.0), (38.4, 1.2), (37.2, -0.3), (36.5, -1.8), (36.2, -3.5), (35.95, -5.0)], [(35.9, -6.2), (34.8, -7.0), (33.9, -7.8)],
           [(34.2, -7.9), (35.6, -7.0), (36.3, -6.6)], [(36.05, -6.2), (35.97, -5.5), (36.3, -4.9)]],
  "visa": ("Italie et Espagne : visa Schengen pour un passeport marocain. Tanger et Casablanca : aucune formalité pour les citoyens marocains.",
           "إيطاليا وإسبانيا: تأشيرة شنغن لحاملي الجواز المغربي. طنجة والدار البيضاء: لا إجراءات للمواطنين المغاربة.",
           "Italy and Spain: Schengen visa for a Moroccan passport. Tangier and Casablanca: no formalities for Moroccan citizens.",
           "Italia y España: visado Schengen para un pasaporte marroquí. Tánger y Casablanca: sin trámites para los ciudadanos marroquíes.")},

 {"slug": "caraibes-est-miami", "line": "Royal Caribbean", "ship": "Icon of the Seas", "nights": 7, "region": "caraibes", "loop": True,
  "title": ("Caraïbes de l'Est et île privée, au départ de Miami", "شرق الكاريبي وجزيرة خاصة انطلاقاً من ميامي", "Eastern Caribbean and private island from Miami", "Caribe oriental e isla privada desde Miami"),
  "intro": ("Sur le plus grand navire de la compagnie : deux îles des Antilles, trois jours en mer pour profiter du bord et une journée sur l'île privée de la compagnie.",
            "على أكبر سفن الشركة: جزيرتان من الأنتيل، وثلاثة أيام في البحر للاستمتاع بالسفينة، ويوم في الجزيرة الخاصة للشركة.",
            "On the line's largest ship: two Caribbean islands, three sea days to enjoy the ship and a day on the line's private island.",
            "En el barco más grande de la naviera: dos islas del Caribe, tres días de navegación para disfrutar del barco y un día en su isla privada."),
  "season": ("Proposé toute l'année, surtout en hiver.", "يُقترح طوال السنة، خاصة في الشتاء.", "Offered all year round, especially in winter.", "Se ofrece todo el año, sobre todo en invierno."),
  "stops": [(1, "dep", "mia"), (2, "sea", None), (3, "sea", None), (4, "port", "sxm"), (5, "port", "stt"), (6, "sea", None), (7, "port", "coc"), (8, "arr", "mia")],
  "legs": [[(25.6, -79.6), (26.0, -78.6), (26.05, -77.55), (25.75, -76.6), (24.0, -72.0), (20.0, -66.0), (18.3, -63.6)], [(18.1, -64.0)],
           [(18.7, -65.5), (21.0, -70.0), (24.5, -73.5), (25.6, -75.6), (25.75, -76.6), (25.95, -77.6)], [(25.7, -78.5), (25.6, -79.5)]],
  "visa": ("Départ des États-Unis : visa américain (ou autorisation ESTA selon la nationalité). Avec un visa américain valide, les escales des Caraïbes sont généralement accessibles : confirmez auprès de la compagnie.",
           "الانطلاق من الولايات المتحدة: تأشيرة أمريكية (أو ترخيص ESTA حسب الجنسية). مع تأشيرة أمريكية صالحة، يمكن عادةً النزول في محطات الكاريبي: تأكد لدى الشركة.",
           "Departure from the United States: US visa (or ESTA, depending on nationality). With a valid US visa, the Caribbean calls are usually accessible: confirm with the line.",
           "Salida desde Estados Unidos: visado estadounidense (o ESTA según la nacionalidad). Con un visado estadounidense válido, las escalas del Caribe suelen ser accesibles: confírmelo con la naviera.")},

 {"slug": "grece-iles-athenes", "line": "Celebrity Cruises", "ship": "Celebrity Infinity", "nights": 7, "region": "grece", "loop": True,
  "title": ("Le meilleur de la Grèce, au départ d'Athènes", "أفضل ما في اليونان انطلاقاً من أثينا", "Best of Greece from Athens", "Lo mejor de Grecia desde Atenas"),
  "intro": ("Les Cyclades, Rhodes et la côte turque avec la visite possible d'Éphèse, puis Hydra, l'île sans voitures.",
            "جزر الكيكلادس ورودس والساحل التركي مع إمكانية زيارة أفسس، ثم هيدرا، الجزيرة الخالية من السيارات.",
            "The Cyclades, Rhodes and the Turkish coast with an optional visit to Ephesus, then Hydra, the car-free island.",
            "Las Cícladas, Rodas y la costa turca con visita posible a Éfeso, y después Hidra, la isla sin coches."),
  "season": ("Proposé d'avril à octobre.", "يُقترح من أبريل إلى أكتوبر.", "Offered from April to October.", "Se ofrece de abril a octubre."),
  "stops": [(1, "dep", "pir"), (2, "port", "jmk"), (3, "port", "kus"), (4, "sea", None), (5, "port", "rho"), (6, "port", "jtr"), (7, "port", "hyd"), (8, "arr", "pir")],
  "legs": [[(37.55, 24.05), (37.62, 24.75)], [(37.35, 25.8), (37.45, 26.5), (37.68, 27.03)], [(37.6, 26.95), (37.3, 27.15), (36.88, 27.45), (36.6, 27.9)],
           [(36.3, 27.6), (36.2, 26.5), (36.3, 25.7)], [(36.6, 25.0), (36.9, 24.0), (37.25, 23.5)], [(37.5, 23.75), (37.8, 23.7)]],
  "visa": ("Grèce : visa Schengen pour un passeport marocain. Turquie : pas de visa pour les citoyens marocains (séjour court).",
           "اليونان: تأشيرة شنغن لحاملي الجواز المغربي. تركيا: دون تأشيرة للمواطنين المغاربة (إقامة قصيرة).",
           "Greece: Schengen visa for a Moroccan passport. Türkiye: no visa for Moroccan citizens (short stay).",
           "Grecia: visado Schengen para un pasaporte marroquí. Turquía: sin visado para los ciudadanos marroquíes (estancia corta).")},

 {"slug": "golfe-emirats-qatar-bahrein", "line": "MSC Croisières", "ship": "MSC Euribia", "nights": 7, "region": "golfe", "loop": True,
  "title": ("Émirats, Qatar et Bahreïn, au départ d'Abou Dhabi", "الإمارات وقطر والبحرين انطلاقاً من أبوظبي", "UAE, Qatar and Bahrain from Abu Dhabi", "Emiratos, Catar y Baréin desde Abu Dabi"),
  "intro": ("Une semaine au soleil d'hiver dans le Golfe : deux jours à Dubaï, une île nature à Sir Bani Yas, Doha et Manama.",
            "أسبوع تحت شمس الشتاء في الخليج: يومان في دبي، وجزيرة طبيعية في صير بني ياس، والدوحة والمنامة.",
            "A week of winter sun in the Gulf: two days in Dubai, a nature island at Sir Bani Yas, Doha and Manama.",
            "Una semana de sol invernal en el Golfo: dos días en Dubái, una isla natural en Sir Bani Yas, Doha y Manama."),
  "season": ("Proposé de novembre à mars.", "يُقترح من نوفمبر إلى مارس.", "Offered from November to March.", "Se ofrece de noviembre a marzo."),
  "stops": [(1, "dep", "auh"), (2, "port", "sby"), (3, "port", "dxb"), (4, "port", "dxb"), (5, "port", "doh"), (6, "port", "bah"), (7, "sea", None), (8, "arr", "auh")],
  "legs": [[(24.65, 53.6), (24.45, 52.9)], [(24.7, 53.0), (25.0, 54.0), (25.15, 54.8)], [(25.5, 54.0), (25.6, 52.5), (25.4, 51.75)],
           [(25.8, 51.8), (26.35, 51.5), (26.35, 51.0), (26.3, 50.7)], [(26.5, 51.3), (25.9, 52.5), (24.9, 53.8), (24.65, 54.2)]],
  "visa": ("Émirats, Qatar et Bahreïn : les règles dépendent de la nationalité (visa en ligne, à l'arrivée ou exemption). Pour un passeport marocain, prévoyez au moins le visa des Émirats en ligne, et vérifiez les deux autres pays avant de réserver.",
           "الإمارات وقطر والبحرين: القواعد تتوقف على الجنسية (تأشيرة إلكترونية أو عند الوصول أو إعفاء). لحاملي الجواز المغربي، خطط على الأقل لتأشيرة الإمارات الإلكترونية، وتحقق من البلدين الآخرين قبل الحجز.",
           "UAE, Qatar and Bahrain: the rules depend on nationality (e-visa, visa on arrival or exemption). With a Moroccan passport, plan at least for the UAE e-visa, and check the other two countries before booking.",
           "Emiratos, Catar y Baréin: las normas dependen de la nacionalidad (visado electrónico, a la llegada o exención). Con pasaporte marroquí, prevea al menos el visado electrónico de Emiratos y compruebe los otros dos países antes de reservar.")},

 {"slug": "fjords-norvege-southampton", "line": "Royal Caribbean", "ship": "Mariner of the Seas", "nights": 7, "region": "fjords", "loop": True,
  "title": ("Fjords de Norvège, au départ de Southampton", "مضايق النرويج انطلاقاً من ساوثهامبتون", "Norwegian fjords from Southampton", "Fiordos de Noruega desde Southampton"),
  "intro": ("Quatre escales sur la côte ouest de la Norvège, dont Bergen et le village d'Olden, au bout d'un long fjord bordé de glaciers.",
            "أربع محطات على الساحل الغربي للنرويج، منها بيرغن وقرية أولدن في نهاية مضيق طويل تحيط به الأنهار الجليدية.",
            "Four calls on Norway's west coast, including Bergen and the village of Olden, at the end of a long fjord lined with glaciers.",
            "Cuatro escalas en la costa oeste de Noruega, entre ellas Bergen y el pueblo de Olden, al final de un largo fiordo rodeado de glaciares."),
  "season": ("Proposé de mai à septembre.", "يُقترح من مايو إلى سبتمبر.", "Offered from May to September.", "Se ofrece de mayo a septiembre."),
  "stops": [(1, "dep", "sou"), (2, "sea", None), (3, "port", "hau"), (4, "port", "bgo"), (5, "port", "old"), (6, "port", "svg"), (7, "sea", None), (8, "arr", "sou")],
  "legs": [[(50.6, -1.3), (51.0, 1.45), (52.5, 2.8), (55.5, 3.5), (58.6, 4.6), (59.3, 5.0)], [(59.9, 4.95), (60.3, 5.0)], [(60.8, 4.6), (61.6, 4.8), (61.9, 5.1), (61.9, 6.0)],
           [(61.9, 5.8), (61.9, 5.0), (61.0, 4.5), (59.5, 4.9), (59.0, 5.4)], [(58.8, 5.2), (57.0, 4.5), (53.5, 3.0), (51.6, 2.0), (51.0, 1.45), (50.6, -0.2)]],
  "visa": ("Royaume-Uni : visa britannique ou autorisation ETA selon la nationalité. Norvège : visa Schengen pour un passeport marocain.",
           "المملكة المتحدة: تأشيرة بريطانية أو ترخيص ETA حسب الجنسية. النرويج: تأشيرة شنغن لحاملي الجواز المغربي.",
           "United Kingdom: UK visa or ETA, depending on nationality. Norway: Schengen visa for a Moroccan passport.",
           "Reino Unido: visado británico o autorización ETA según la nacionalidad. Noruega: visado Schengen para un pasaporte marroquí.")},

 {"slug": "expedition-spitzberg", "line": "Ponant", "ship": "Le Boréal", "nights": 7, "region": "fjords", "loop": True,
  "title": ("Expédition au Spitzberg, fjords et glaciers", "رحلة استكشافية إلى سبيتسبيرغن، مضايق وأنهار جليدية", "Spitsbergen expedition: fjords and glaciers", "Expedición a Spitsbergen: fiordos y glaciares"),
  "intro": ("Une croisière d'expédition dans l'archipel du Svalbard : glaciers, banquise, sorties en Zodiac et faune polaire. Le programme s'adapte chaque jour à la météo et aux glaces.",
            "رحلة استكشافية في أرخبيل سفالبارد: أنهار جليدية وجليد بحري وجولات بقوارب Zodiac وحيوانات قطبية. يتكيف البرنامج كل يوم مع الطقس والجليد.",
            "An expedition cruise in the Svalbard archipelago: glaciers, pack ice, Zodiac outings and polar wildlife. The programme adapts each day to the weather and ice.",
            "Un crucero de expedición por el archipiélago de Svalbard: glaciares, banquisa, salidas en zódiac y fauna polar. El programa se adapta cada día al tiempo y al hielo."),
  "season": ("Proposé de juin à août.", "يُقترح من يونيو إلى غشت.", "Offered from June to August.", "Se ofrece de junio a agosto."),
  "stops": [(None, "dep", "lyr"), (None, "port", "hor"), (None, "port", "bel"), (None, "port", "mon"), (None, "arr", "lyr")],
  "legs": [[(78.25, 14.5), (78.1, 13.0), (77.4, 13.6), (77.0, 15.0)], [(76.95, 14.8), (77.3, 13.8), (77.6, 13.9)], [(77.7, 13.0), (78.5, 10.0), (79.0, 10.2), (79.8, 11.0), (79.75, 12.4)],
           [(79.85, 11.5), (79.2, 9.9), (78.4, 9.9), (78.25, 13.5)]],
  "visa": ("Le Svalbard ne demande pas de visa, mais le vol passe souvent par un pays de l'espace Schengen (France ou Norvège) : un visa Schengen est alors nécessaire pour un passeport marocain.",
           "لا يطلب سفالبارد تأشيرة، لكن الرحلة الجوية تمر غالباً عبر بلد من فضاء شنغن (فرنسا أو النرويج): تلزم حينها تأشيرة شنغن لحاملي الجواز المغربي.",
           "Svalbard does not require a visa, but the flight often goes through a Schengen country (France or Norway): a Schengen visa is then needed for a Moroccan passport.",
           "Svalbard no exige visado, pero el vuelo suele pasar por un país Schengen (Francia o Noruega): entonces se necesita un visado Schengen con pasaporte marroquí.")},
]
for it in ITINS:
    it["fname"] = f"itineraire-{it['slug']}.html"
ITIN_PAGES = [HUB] + [it["fname"] for it in ITINS]

T = {
 "crumb_c": ("Croisières", "الرحلات البحرية", "Cruises", "Cruceros"),
 "crumb_i": ("Itinéraires", "المسارات", "Itineraries", "Itinerarios"),
 "nav": (["Itinéraire", "Escales et visa", "À bord", "Questions"], ["المسار", "المحطات والتأشيرة", "على متن السفينة", "أسئلة"],
         ["Itinerary", "Ports and visa", "On board", "Questions"], ["Itinerario", "Escalas y visado", "A bordo", "Preguntas"]),
 "nights": ("{n} nuits", "{n} ليالٍ", "{n} nights", "{n} noches"),
 "nd": ("{n} nuits / {d} jours", "{n} ليالٍ / {d} أيام", "{n} nights / {d} days", "{n} noches / {d} días"),
 "it_h": ("Votre itinéraire, escale par escale", "مسارك، محطة بمحطة", "Your itinerary, port by port", "Su itinerario, escala a escala"),
 "th_day": (["Jour", "Escale", "Pays", "Programme"], ["اليوم", "المحطة", "البلد", "البرنامج"], ["Day", "Port", "Country", "Plan"], ["Día", "Escala", "País", "Programa"]),
 "th_step": (["Étape", "Escale", "Pays", "Programme"], ["المرحلة", "المحطة", "البلد", "البرنامج"], ["Stop", "Port", "Country", "Plan"], ["Etapa", "Escala", "País", "Programa"]),
 "day": ("Jour {n}", "اليوم {n}", "Day {n}", "Día {n}"),
 "kind": ({"dep": "Embarquement", "port": "Escale", "sea": "Journée en mer", "arr": "Débarquement"},
          {"dep": "الصعود", "port": "محطة", "sea": "يوم في البحر", "arr": "النزول"},
          {"dep": "Embarkation", "port": "Port call", "sea": "Day at sea", "arr": "Disembarkation"},
          {"dep": "Embarque", "port": "Escala", "sea": "Día de navegación", "arr": "Desembarque"}),
 "sea": ("En mer", "في البحر", "At sea", "En el mar"),
 "nodays": ("Les journées en mer s'intercalent entre ces escales ; leur ordre exact dépend de la date de départ.",
            "تتخلل أيام الإبحار هذه المحطات؛ ويتوقف ترتيبها الدقيق على تاريخ الانطلاق.",
            "Sea days fall between these ports; their exact order depends on the departure date.",
            "Los días de navegación se intercalan entre estas escalas; su orden exacto depende de la fecha de salida."),
 "hours": ("Les heures d'arrivée et de départ changent selon la date : vous les voyez au moment de choisir votre départ chez le partenaire.",
           "تتغير ساعات الوصول والمغادرة حسب التاريخ: تراها عند اختيار موعد رحلتك لدى الشريك.",
           "Arrival and departure times vary by date: you see them when you choose your sailing with the partner.",
           "Las horas de llegada y salida cambian según la fecha: las verá al elegir su salida con el socio."),
 "map": ("Carte de l'itinéraire", "خريطة المسار", "Itinerary map", "Mapa del itinerario"),
 "visa_h": ("Escales et visa", "المحطات والتأشيرة", "Ports and visa", "Escalas y visado"),
 "visa_note": ("Exemple du passeport marocain. Pour un autre passeport, les règles sont différentes : vérifiez-les auprès de l'ambassade de chaque pays visité.",
               "مثال الجواز المغربي. لجواز آخر، القواعد مختلفة: تحقق منها لدى سفارة كل بلد تزوره.",
               "Example: Moroccan passport. For another passport the rules differ: check them with the embassy of each country you visit.",
               "Ejemplo: pasaporte marroquí. Con otro pasaporte las normas son distintas: compruébelas en la embajada de cada país visitado."),
 "visa_more": ("Voir les visas pays par pays", "عرض التأشيرات بلداً بلداً", "See visas country by country", "Ver los visados país por país"),
 "season_h": ("Quand partir", "متى تسافر", "When to go", "Cuándo ir"),
 "board_h": ("À bord", "على متن السفينة", "On board", "A bordo"),
 "line_more": ("Tout sur {n} : ambiance, flotte, ce qui est inclus", "كل شيء عن {n}: الأجواء والأسطول وما هو مشمول", "All about {n}: atmosphere, fleet, what's included", "Todo sobre {n}: ambiente, flota, qué incluye"),
 "aside_line": ("Compagnie", "الشركة", "Cruise line", "Naviera"), "aside_ship": ("Navire", "السفينة", "Ship", "Barco"),
 "aside_dur": ("Durée", "المدة", "Duration", "Duración"), "aside_from": ("Départ", "الانطلاق", "Departure", "Salida"),
 "aside_to": ("Arrivée", "الوصول", "Arrival", "Llegada"), "aside_sea": ("Journées en mer", "أيام في البحر", "Sea days", "Días de navegación"),
 "aside_btn": ("Voir les dates et les prix", "عرض التواريخ والأسعار", "See dates and prices", "Ver fechas y precios"),
 "aside_p": ("Prix en direct chez notre partenaire Expedia, dans votre devise, selon la date et la cabine.",
             "الأسعار مباشرة لدى شريكنا Expedia، بعملتك، حسب التاريخ والكابينة.",
             "Live prices with our partner Expedia, in your currency, by date and cabin.",
             "Precios en directo con nuestro socio Expedia, en su moneda, según la fecha y el camarote."),
 "region_more": ("Saison et conseils pour cette région", "الموسم والنصائح لهذه المنطقة", "Season and tips for this region", "Temporada y consejos para esta región"),
 "others": ("D'autres itinéraires", "مسارات أخرى", "More itineraries", "Otros itinerarios"),
 "checked": ("Itinéraire publié par la compagnie, relevé le {d}. Les escales peuvent changer selon la saison, la météo ou la date choisie.",
             "مسار نشرته الشركة، تم الاطلاع عليه بتاريخ {d}. قد تتغير المحطات حسب الموسم أو الطقس أو التاريخ المختار.",
             "Itinerary published by the line, noted on {d}. Ports can change with the season, the weather or the date you choose.",
             "Itinerario publicado por la naviera, consultado el {d}. Las escalas pueden cambiar según la temporada, el tiempo o la fecha elegida."),
 "faq": ([("Les escales peuvent-elles changer ?", "Oui. La compagnie peut modifier une escale à cause de la météo ou pour des raisons techniques. L'itinéraire exact est indiqué pour chaque date au moment de réserver."),
          ("Pourquoi le prix n'est-il pas affiché ici ?", "Le prix dépend de la date, de la cabine et du nombre de voyageurs. Vous le voyez en direct chez notre partenaire, dans votre devise, et vous réservez directement chez lui.")],
         [("هل يمكن أن تتغير المحطات؟", "نعم. قد تغير الشركة محطة بسبب الطقس أو لأسباب تقنية. ويظهر المسار الدقيق لكل تاريخ عند الحجز."),
          ("لماذا لا يظهر السعر هنا؟", "يتوقف السعر على التاريخ والكابينة وعدد المسافرين. تراه مباشرة لدى شريكنا بعملتك، وتحجز لديه مباشرة.")],
         [("Can the ports change?", "Yes. The line may change a call because of the weather or for technical reasons. The exact itinerary for each date is shown when you book."),
          ("Why isn't the price shown here?", "The price depends on the date, the cabin and the number of travellers. You see it live with our partner, in your currency, and book directly with them.")],
         [("¿Pueden cambiar las escalas?", "Sí. La naviera puede modificar una escala por el tiempo o por motivos técnicos. El itinerario exacto de cada fecha se indica al reservar."),
          ("¿Por qué no se muestra el precio aquí?", "El precio depende de la fecha, el camarote y el número de viajeros. Lo verá en directo con nuestro socio, en su moneda, y reservará directamente con él.")]),
 "faq_h": ("Questions fréquentes", "أسئلة شائعة", "Frequently asked questions", "Preguntas frecuentes"),
 "title": ("{t} | Croisière {n} nuits | Voyaveo", "{t} | رحلة بحرية {n} ليالٍ | Voyaveo", "{t} | {n}-night cruise | Voyaveo", "{t} | Crucero de {n} noches | Voyaveo"),
 "desc": ("{t} avec {l} : itinéraire jour par jour, carte, escales et visa, saison idéale. Dates et prix en direct chez notre partenaire.",
          "{t} مع {l}: المسار يوماً بيوم والخريطة والمحطات والتأشيرة والموسم المثالي. التواريخ والأسعار مباشرة لدى شريكنا.",
          "{t} with {l}: day-by-day itinerary, map, ports and visa, best season. Live dates and prices with our partner.",
          "{t} con {l}: itinerario día a día, mapa, escalas y visado, mejor temporada. Fechas y precios en directo con nuestro socio."),
 "hub_title": ("Itinéraires de croisière jour par jour : Maroc, Méditerranée, Caraïbes, fjords | Voyaveo",
               "مسارات الرحلات البحرية يوماً بيوم: المغرب والمتوسط والكاريبي والمضايق | Voyaveo",
               "Cruise itineraries day by day: Morocco, Mediterranean, Caribbean, fjords | Voyaveo",
               "Itinerarios de crucero día a día: Marruecos, Mediterráneo, Caribe, fiordos | Voyaveo"),
 "hub_desc": ("Des itinéraires de croisière réels, escale par escale, avec carte et visa : choisissez votre parcours, puis comparez dates et prix chez notre partenaire.",
              "مسارات رحلات بحرية حقيقية، محطة بمحطة، مع الخريطة والتأشيرة: اختر مسارك ثم قارن التواريخ والأسعار لدى شريكنا.",
              "Real cruise itineraries, port by port, with map and visa: choose your route, then compare dates and prices with our partner.",
              "Itinerarios de crucero reales, escala a escala, con mapa y visado: elija su recorrido y compare fechas y precios con nuestro socio."),
 "hub_h1": ("Itinéraires de croisière, jour par jour", "مسارات الرحلات البحرية، يوماً بيوم", "Cruise itineraries, day by day", "Itinerarios de crucero, día a día"),
 "hub_sub": ("Voyez où vous allez avant de choisir : escales, journées en mer, carte et visa.", "اعرف وجهتك قبل أن تختار: المحطات وأيام البحر والخريطة والتأشيرة.",
             "See where you're going before you choose: ports, sea days, map and visa.", "Vea adónde va antes de elegir: escalas, días de navegación, mapa y visado."),
 "hub_h2": ("Choisissez votre itinéraire", "اختر مسارك", "Choose your itinerary", "Elija su itinerario"),
 "see": ("Voir l'itinéraire", "عرض المسار", "See the itinerary", "Ver el itinerario"),
}


def build_itins(lang, P, page, head_bg, url, t_home):
    k = LI[lang]
    t = {kk: v[k] for kk, v in T.items()}
    arrow = "←" if lang == "ar" else "→"
    rtl = lang == "ar"
    pn = lambda key: PORTS[key][3][k]
    cn = lambda key: C[PORTS[key][2]][k]

    def crumbs(last):
        parts = [("index.html", t_home), ("croisieres.html", t["crumb_c"])] + ([(HUB, t["crumb_i"])] if last else [])
        s = "".join(f'<a href="{h}">{n}</a><span aria-hidden="true">/</span>' for h, n in parts)
        return f'<nav class="crumbs" aria-label="breadcrumb">{s}<span aria-current="page">{last or t["crumb_i"]}</span></nav>', parts

    def ld(fname, parts, name, qa):
        if not url:
            return ""
        items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(lang, h)} for i, (h, n) in enumerate(parts)]
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": name, "item": url(lang, fname)})
        d = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items},
             {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>"

    def route(it):
        ports = []
        for _, kind, p in it["stops"]:
            if p and (not ports or ports[-1] != p):
                ports.append(p)
        return ports

    def card(it):
        l = BY_NAME[it["line"]]
        r = f" {arrow} ".join(pn(p) for p in route(it))
        return (f'<a class="lc itc" href="{it["fname"]}"><img src="{P}assets/img/{l["img"]}.jpg" alt="" loading="lazy">'
                f'<span class="lc-t"><small class="itc-m">{l["name"]} · {t["nights"].format(n=it["nights"])}</small><b>{it["title"][k]}</b><small>{r}</small></span>'
                f'<span class="lc-a" aria-hidden="true">{arrow}</span></a>')

    faq_html = lambda qa: (f'<section class="band" id="questions"><div class="wrap"><h2>{t["faq_h"]}</h2><div class="faq">'
                           + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qa) + "</div></div></section>")

    for it in ITINS:
        l = BY_NAME[it["line"]]
        ports = route(it)
        map_ports = ports[:-1] if it["loop"] else ports
        stops = [(PORTS[p][0], PORTS[p][1], pn(p), cn(p)) for p in map_ports]
        sv = seamap(stops, it["legs"], "itin-" + it["slug"], P, rtl=rtl, title=t["map"] + " : " + ", ".join(s[2] for s in stops))
        has_days = it["stops"][0][0] is not None
        th = t["th_day"] if has_days else t["th_step"]
        rows = ""
        for i, (d, kind, p) in enumerate(it["stops"]):
            first = t["day"].format(n=d) if has_days else str(i + 1)
            cls = f' class="it-{kind}"'
            port = f'<span class="it-tag">{t["kind"][kind]}</span> {pn(p)}' if kind in ("dep", "arr") else (pn(p) if p else f'<span class="it-sea">{t["sea"]}</span>')
            rows += f'<tr{cls}><th scope=row>{first}</th><td>{port}</td><td>{cn(p) if p else "—"}</td><td>{t["kind"][kind]}</td></tr>'
        table = f'<div class="ftab"><table><thead><tr>{"".join(f"<th scope=col>{h}</th>" for h in th)}</tr></thead><tbody>{rows}</tbody></table></div>'
        note = t["hours"] if has_days else t["nodays"] + " " + t["hours"]
        sea_n = sum(1 for s in it["stops"] if s[1] == "sea")
        start, end = it["stops"][0][2], it["stops"][-1][2]
        tl = (f'<div class="itl"><span class="itl-p"><i aria-hidden="true">⚓</i><b>{pn(start)}</b><small>{cn(start)}</small></span>'
              f'<span class="itl-m"><b>{t["nights"].format(n=it["nights"])}</b></span>'
              f'<span class="itl-p"><i aria-hidden="true">⚑</i><b>{pn(end)}</b><small>{cn(end)}</small></span></div>')
        dl = [(t["aside_line"], f'<a href="{l["slug"]}">{l["name"]}</a>'), (t["aside_ship"], it["ship"]),
              (t["aside_dur"], t["nd"].format(n=it["nights"], d=it["nights"] + 1)), (t["aside_from"], pn(start)), (t["aside_to"], pn(end))]
        if has_days:
            dl.append((t["aside_sea"], str(sea_n)))
        aside = (f'<aside class="it-aside"><p class="it-ln">{l["name"]}</p><dl>' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in dl) + "</dl>"
                 f'<a class="btn" data-aff="expedia_croisieres" href="#">{t["aside_btn"]}</a><p class="small">{t["aside_p"]}</p></aside>')
        cr, parts = crumbs(it["title"][k])
        toc = (f'<div class="csub"><nav class="ctoc wrap" aria-label="{t["nav"][0]}">'
               + "".join(f'<a href="#{a}">{b}</a>' for a, b in zip(("itineraire", "visa", "a-bord", "questions"), t["nav"])) + "</nav></div>")
        hero = (f'<section class="band ahead wide" style="{head_bg(l["img"])}"><div class="wrap">{cr}<h1>{it["title"][k]}</h1>'
                f'<p class="meta">{l["name"]} · {it["ship"]} · {t["nights"].format(n=it["nights"])}</p></div></section>')
        cabs = '<div class="tips">' + "".join(f'<div class="tip"><span aria-hidden="true">{i + 1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(LX["cabs"][k])) + "</div>"
        others = "".join(card(o) for o in ITINS if o is not it)
        body = (hero + toc
                + f'<section class="band" id="itineraire"><div class="wrap it-grid"><div class="it-main"><h2>{t["it_h"]}</h2><p class="lead">{it["intro"][k]}</p>{tl}{table}'
                  f'<p class="small">{note}</p><div class="dv it-map">{sv}</div><p class="small lchk">{t["checked"].format(d=fdate(lang))}</p></div>{aside}</div></section>'
                + f'<section class="band sand" id="visa"><div class="wrap"><h2>{t["visa_h"]}</h2><p class="lead">{it["visa"][k]}</p><p class="small">{t["visa_note"]}</p>'
                  f'<p class="lmore"><a href="visa.html">{t["visa_more"]} {arrow}</a></p><h3 class="sub-h">{t["season_h"]}</h3><p>{it["season"][k]}</p>'
                  f'<p class="lmore"><a href="croisieres.html#cr-{it["region"]}">{t["region_more"]} {arrow}</a></p></div></section>'
                + f'<section class="band" id="a-bord"><div class="wrap"><h2>{t["board_h"]}</h2>{cabs}<p class="lmore"><a href="{l["slug"]}">{t["line_more"].format(n=l["name"])} {arrow}</a></p></div></section>'
                + f'<section class="band sand"><div class="wrap"><h2>{t["others"]}</h2><div class="lcs">{others}</div></div></section>'
                + faq_html(t["faq"]))
        page(it["fname"], t["title"].format(t=it["title"][k], n=it["nights"]), t["desc"].format(t=it["title"][k], l=l["name"]), body, "croisieres.html",
             head=ld(it["fname"], parts, it["title"][k], t["faq"]))

    cr, parts = crumbs(None)
    body = (f'<section class="band ahead wide" style="{head_bg("line-celebrity")}"><div class="wrap">{cr}<h1>{t["hub_h1"]}</h1><p class="meta">{t["hub_sub"]}</p></div></section>'
            + f'<section class="band"><div class="wrap"><h2>{t["hub_h2"]}</h2><div class="lcs">{"".join(card(i) for i in ITINS)}</div></div></section>'
            + faq_html(t["faq"]))
    page(HUB, t["hub_title"], t["hub_desc"], body, "croisieres.html", head=ld(HUB, parts, t["crumb_i"], t["faq"]))


def line_itins(line_name):
    return [it for it in ITINS if it["line"] == line_name]
