"""Textes de la page d'accueil, repris du fichier « Structure et textes du site »
(onglet 01 Accueil, version du 15/12/2026). Ne pas les réécrire ici : les
corrections se font dans le Google Sheet, puis on reporte."""

TEL = "02 62 20 31 38"
TEL_URL = "tel:+262262203138"
MAIL = "secretariat@matrismile.re"
MAIL_URL = "mailto:secretariat@matrismile.re"
MAIL_RDV_URL = "mailto:secretariat@matrismile.re?subject=Demande%20de%20rendez-vous&body=Nom%20%3A%0APr%C3%A9nom%20%3A%0AT%C3%A9l%C3%A9phone%20%3A%0AObjet%20(contr%C3%B4le%2C%20douleur%2C%20devis%E2%80%A6)%20%3A%0ADisponibilit%C3%A9s%20%3A"
ADRESSE = "23 rue Félix Guyon, 97400 Saint-Denis, La Réunion"
ITINERAIRE = "https://www.google.com/maps/search/?api=1&query=23+rue+F%C3%A9lix+Guyon+97400+Saint-Denis+La+R%C3%A9union"
CARTE_EMBED = "https://maps.google.com/maps?q=23%20rue%20F%C3%A9lix%20Guyon%2C%2097400%20Saint-Denis%2C%20La%20R%C3%A9union&z=16&output=embed"

# Menu réel du site (fichier de textes, onglet 00 Éléments communs).
MENU = [
    ("Équipe", "/equipe/", []),
    ("Soins", "/soins/", [
        ("Soins esthétiques", "/soins/esthetique-dentaire/"),
        ("Prothèses fixes", "/soins/protheses-fixes/"),
        ("Prothèses amovibles", "/soins/protheses-amovibles/"),
        ("Implantologie", "/soins/implants-dentaires/"),
        ("Parodontologie", "/soins/parodontologie/"),
        ("Endodontie", "/soins/endodontie/"),
    ]),
    ("Équipements", "/equipements/", []),
    ("Infos patients", "/nouveaux-patients/", [
        ("Nouveaux patients et honoraires", "/nouveaux-patients/"),
        ("Urgences dentaires", "/urgences-dentaires/"),
    ]),
    ("Contact", "/contact/", []),
]

HERO_H1 = "Cabinet dentaire Matrismile, au cœur de Saint-Denis de La Réunion"
HERO_TXT = ("Six chirurgiens-dentistes exercent ensemble rue Félix Guyon et vous accompagnent à chaque étape de votre "
            "santé bucco-dentaire, du suivi régulier aux traitements les plus complets : esthétique, prothèses, "
            "implants, soins des gencives et traitements de canal.")
PASTILLE = "Nouveaux patients accueillis"

RDV_H2 = "Prendre rendez-vous"
RDV_ETAPES = [
    "Le secrétariat vous répond au 02 62 20 31 38, du lundi au vendredi, aux heures d'ouverture du cabinet.",
    "Si la ligne est occupée, vous pouvez nous écrire à secretariat@matrismile.re en indiquant vos nom, prénom, numéro de téléphone, l'objet de votre demande (contrôle, douleur, devis…) et vos disponibilités.",
    "Le secrétariat vous recontacte dans les 24 heures ouvrées afin de convenir d'un rendez-vous.",
]

NP_H2 = "Votre dentiste à Saint-Denis : le cabinet accueille de nouveaux patients"
NP_TXT = ("Vous venez de vous installer à La Réunion, votre chirurgien-dentiste a cessé son activité, ou vous "
          "souhaitez faire le point ? Le cabinet Matrismile vous accueille. Lors de ce premier rendez-vous, le "
          "praticien établit un bilan complet de votre santé bucco-dentaire, réalise les radiographies nécessaires "
          "et prend le temps de vous expliquer, le cas échéant, les soins envisagés.")
NP_BTN = ("Préparer mon premier rendez-vous", "/nouveaux-patients/")

GLOBAL_H2 = "Une équipe dentaire à votre écoute, au cœur de Saint-Denis"
GLOBAL_TXT = ("Au sein du cabinet Matrismile, chirurgiens-dentistes, assistantes dentaires et secrétariat partagent un "
              "même engagement : votre bien-être et la réussite de vos soins. Nos chirurgiens-dentistes, attachés à une "
              "formation continue régulière, assurent l'ensemble de vos soins à Saint-Denis, du contrôle annuel aux "
              "traitements les plus complets : soins esthétiques, prothèses, implants, soins des gencives et traitements "
              "de canal. Chacun prend le temps de vous expliquer les solutions envisagées, afin de vous offrir une prise "
              "en charge rassurante, professionnelle et personnalisée.")
CHIFFRES = [("6", "chirurgiens-dentistes"), ("6", "domaines de soins"), ("1", "adresse en centre-ville")]
GLOBAL_BTN = ("Découvrir l'équipe", "/equipe/")

SOINS_H2 = "Nos soins dentaires à Saint-Denis"
SOINS = [
    ("Soins esthétiques", "facettes, éclaircissement, traitement des taches blanches et composites, à l'issue d'une étude du sourire.", "/soins/esthetique-dentaire/", "esthetique"),
    ("Prothèses fixes", "couronnes, onlays et bridges, le plus souvent conçus et réalisés au cabinet.", "/soins/protheses-fixes/", "prothese-fixe"),
    ("Prothèses amovibles", "prothèses complètes, stellites et prothèses stabilisées sur implants.", "/soins/protheses-amovibles/", "prothese-amovible"),
    ("Implantologie", "remplacement d'une ou de plusieurs dents, jusqu'à l'arcade complète, grâce à une chirurgie planifiée en 3D.", "/soins/implants-dentaires/", "implant"),
    ("Parodontologie", "traitement des gencives qui saignent ou se rétractent, greffes de gencive et frénectomie.", "/soins/parodontologie/", "gencive"),
    ("Endodontie", "traitements et retraitements de canal réalisés sous microscope.", "/soins/endodontie/", "canal"),
]
SOINS_BTN = ("Voir tous les soins", "/soins/")

EQUIPE_H2 = "L'équipe"
EQUIPE_TXT = ("Chirurgiens-dentistes, assistantes dentaires et secrétariat : une vingtaine de personnes œuvrent chaque "
              "jour pour vous accueillir avec attention et vous accompagner tout au long de vos soins.")
PRATICIENS = ["Dr Trivero", "Dr Arnaud Manil", "Dr Bouabbas", "Dr de Fays", "Dr Lamloumi", "Dr Arcade"]
EQUIPE_BTN = ("Rencontrer l'équipe", "/equipe/")

EQUIP_H2 = "De l'empreinte à la pose, tout se fait au cabinet"
EQUIP_ETAPES = [
    ("L'empreinte optique", "une caméra enregistre vos dents en trois dimensions, sans pâte d'empreinte."),
    ("La conception numérique", "couronne, guide chirurgical ou dent provisoire sont modélisés à l'écran."),
    ("La fabrication sur place", "l'usineuse et l'imprimante 3D réalisent la pièce au sein du cabinet."),
    ("La pose", "dans de nombreux cas, elle intervient au cours de la même séance ou de la suivante."),
]
EQUIP_BTN = ("Voir nos équipements", "/equipements/")

INFOS_H2 = "Nous trouver à Saint-Denis"
INFOS = [
    ("Adresse", "23 rue Félix Guyon, 97400 Saint-Denis, La Réunion (à l'angle de la rue de Paris)"),
    ("Téléphone", "02 62 20 31 38"),
    ("E-mail", "secretariat@matrismile.re"),
    ("Horaires", "du lundi au vendredi, de 8 h à 17 h 30"),
    ("Accès", "en centre-ville, à quelques minutes à pied du Barachois"),
]

FAQ_H2 = "Vos questions"
FAQ = [
    ("Le cabinet accueille-t-il de nouveaux patients ?",
     "Oui. Vous pouvez joindre le secrétariat au 02 62 20 31 38 ou lui écrire à secretariat@matrismile.re afin de convenir d'un premier rendez-vous."),
    ("Que faire si je ne parviens pas à joindre le cabinet ?",
     "Adressez un e-mail au secrétariat en indiquant vos coordonnées et vos disponibilités : nous vous recontactons dans les 24 heures ouvrées."),
    ("J'ai mal aux dents : pouvez-vous me recevoir rapidement ?",
     "Contactez le cabinet dès l'ouverture en précisant qu'il s'agit d'une douleur. En dehors des horaires, le 15 vous orientera."),
    ("Quels sont les tarifs pratiqués ?",
     "Les honoraires des actes les plus courants, la situation conventionnelle des praticiens et les modalités de remboursement sont présentés sur la page Nouveaux patients, rubrique <a href=\"/nouveaux-patients/#honoraires\">« Honoraires et remboursements »</a>. Un devis détaillé vous est par ailleurs remis avant tout traitement prothétique ou implantaire."),
    ("Où stationner pour venir au cabinet ?",
     "<mark class=\"a-confirmer\">[À confirmer : parkings à proximité]</mark>"),
]

FIN_H2 = "Prendre rendez-vous au cabinet Matrismile"
FIN_TXT = ("Le secrétariat vous répond au 02 62 20 31 38. Si la ligne est occupée, vous pouvez nous écrire à "
           "secretariat@matrismile.re en précisant vos nom, prénom, numéro de téléphone et disponibilités : nous vous "
           "recontactons dans les 24 heures ouvrées.")

BANDEAU = ("Le cabinet sera fermé du 25 décembre au 1er janvier inclus. En cas d'urgence durant cette période, "
           "le 15 vous orientera vers le chirurgien-dentiste de garde.")
SIGNATURE = "Cabinet de chirurgiens-dentistes au cœur de Saint-Denis, La Réunion."

# Photos d'illustration (Unsplash, licence libre) à remplacer par celles du cabinet.
def photo(ident, w=1600, h=None):
    url = f"https://images.unsplash.com/photo-{ident}?auto=format&fit=crop&w={w}&q=72"
    if h:
        url += f"&h={h}"
    return url

PH = {
    "cabinet": "1629909613654-28e377c37b09",
    "echange": "1777331903190-341a3dd0441b",
    "sourire": "1489278353717-f64c6ee8a4d2",
    "duo": "1588776814546-daab30f310ce",
    "fauteuil": "1643660526741-094639fbe53a",
    "soin": "1657470179447-0f5aa16daa91",
    "fauteuil_orange": "1598256989800-fe5f95da9787",
    "ecran": "1606811841689-23dfddce3e95",
    "levres": "1677026010083-78ec7f1b84ed",
    "implant": "1771442873035-474765b40ac6",
    "radio": "1588776814546-1ffcf47267a5",
    "scan": "1600170311833-c2cf5280ce49",
    "fauteuil_blanc": "1728342057953-94bfad8f0e7e",
    "attente": "1762625570087-6d98fca29531",
    "prothese": "1777445826358-f95518f49b44",
    "miroir": "1698749778813-ad5f2814e50f",
    "examen": "1606811971618-4486d14f3f99",
}

# Portraits génériques d'illustration (Unsplash), en attendant la séance photo de l'équipe.
PORTRAITS = [
    "1729162128021-f37dca3ff30d", "1594824476967-48c8b964273f", "1622253692010-333f2da6031d",
    "1559839734-2b71ea197ec2", "1756699279298-c89cdef354ab", "1678695972687-033fa0bdbac9",
]

# Second jeu de portraits (propositions 5 et 6).
PORTRAITS_B = [
    "1770134223774-13b735e29201", "1792793534631-f8b6d0027e91", "1580489944761-15a19d654956",
    "1667133295308-9ef24f71952e", "1644335326474-544fbcf8855f", "1756699279298-c89cdef354ab",
]
NOTE_PORTRAITS = "Portraits génériques d'illustration, remplacés par ceux de l'équipe après la séance photo."


def portrait(ident, w=480, h=600):
    return f"https://images.unsplash.com/photo-{ident}?w={w}&h={h}&fit=crop&crop=faces&q=75&auto=format"

# Décision de Gauthier (15/12) : un seul portrait générique, le même pour tous les membres de l'équipe, sur toutes les propositions.
PORTRAIT_UNIQUE = "1729162128021-f37dca3ff30d"
PORTRAITS = [PORTRAIT_UNIQUE] * 6
PORTRAITS_B = [PORTRAIT_UNIQUE] * 6
