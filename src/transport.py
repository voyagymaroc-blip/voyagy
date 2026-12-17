"""Voitures (Discover Cars) et transferts (Kiwitaxi). Chaque adresse a été ouverte et vérifiée le 14/12/2026."""
# adresse chez Discover Cars : (français, arabe, anglais, espagnol)
CARS = [
    ("morocco/casablanca", ("Casablanca", "الدار البيضاء", "Casablanca", "Casablanca")),
    ("morocco/marrakech", ("Marrakech", "مراكش", "Marrakech", "Marrakech")),
    ("morocco/agadir", ("Agadir", "أكادير", "Agadir", "Agadir")),
    ("morocco/tangier", ("Tanger", "طنجة", "Tangier", "Tánger")),
    ("morocco/fez", ("Fès", "فاس", "Fez", "Fez")),
    ("morocco/rabat", ("Rabat", "الرباط", "Rabat", "Rabat")),
    ("turkey/istanbul", ("Istanbul", "إسطنبول", "Istanbul", "Estambul")),
    ("united-arab-emirates/dubai", ("Dubaï", "دبي", "Dubai", "Dubái")),
    ("spain/barcelona", ("Barcelone", "برشلونة", "Barcelona", "Barcelona")),
    ("spain/malaga", ("Malaga", "مالقة", "Malaga", "Málaga")),
    ("france/paris", ("Paris", "باريس", "Paris", "París")),
    ("portugal/lisbon", ("Lisbonne", "لشبونة", "Lisbon", "Lisboa")),
    ("greece/athens", ("Athènes", "أثينا", "Athens", "Atenas")),
    ("tunisia/tunis", ("Tunis", "تونس العاصمة", "Tunis", "Túnez")),
    ("egypt/cairo", ("Le Caire", "القاهرة", "Cairo", "El Cairo")),
    ("saudi-arabia/jeddah", ("Djeddah", "جدة", "Jeddah", "Yeda")),
]
# adresse chez Kiwitaxi (une page par pays)
TRANSFERS = [
    ("morocco", ("Maroc", "المغرب", "Morocco", "Marruecos")), ("turkey", ("Turquie", "تركيا", "Türkiye", "Turquía")),
    ("uae", ("Émirats arabes unis", "الإمارات", "United Arab Emirates", "Emiratos Árabes Unidos")),
    ("saudi-arabia", ("Arabie saoudite", "السعودية", "Saudi Arabia", "Arabia Saudí")),
    ("spain", ("Espagne", "إسبانيا", "Spain", "España")), ("france", ("France", "فرنسا", "France", "Francia")),
    ("italy", ("Italie", "إيطاليا", "Italy", "Italia")), ("portugal", ("Portugal", "البرتغال", "Portugal", "Portugal")),
    ("greece", ("Grèce", "اليونان", "Greece", "Grecia")), ("tunisia", ("Tunisie", "تونس", "Tunisia", "Túnez")),
    ("egypt", ("Égypte", "مصر", "Egypt", "Egipto")), ("thailand", ("Thaïlande", "تايلاند", "Thailand", "Tailandia")),
]
# fiche destination : (voiture, transfert), None = pas de page chez le partenaire
BY_DEST = {
    "istanbul": ("turkey/istanbul", "turkey"), "tunis": ("tunisia/tunis", "tunisia"), "dakar": ("senegal/dakar", "senegal"),
    "kuala-lumpur": ("malaysia/kuala-lumpur", "malaysia"), "bakou": ("azerbaijan/baku", "azerbaijan"), "maldives": (None, None),
    "rio": ("brazil/rio-de-janeiro", "brazil"), "nairobi": ("kenya/nairobi", "kenya"), "dubai": ("united-arab-emirates/dubai", "uae"),
    "bangkok": ("thailand/bangkok", "thailand"), "zanzibar": ("tanzania/zanzibar", "tanzania"), "paris": ("france/paris", "france"),
    "barcelone": ("spain/barcelona", "spain"), "grece": ("greece/athens", "greece"), "marrakech": ("morocco/marrakech", "morocco"),
    "chefchaouen": ("morocco/tangier", "morocco"),
    "le-caire": (None, "egypt"), "rome": ("italy/rome", "italy"), "doha": (None, None), "bali": (None, None),
    "singapour": (None, None), "maurice": (None, None), "petra": (None, None), "hong-kong": (None, None), "merzouga": ("morocco/fez", "morocco"),
}
L = ["fr", "ar", "en", "es"]


def names(lst, lang):
    return [(k, n[L.index(lang)]) for k, n in lst]
