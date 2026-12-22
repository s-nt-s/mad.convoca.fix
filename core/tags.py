from types import MappingProxyType
import re

re_sp = re.compile(r"\s+")


class ReTag:
    def __init__(self, *patterns: str):
        sp_like = r"[\s,:\.\-_]*"
        arr: list[str] = []
        for a in map(str.strip, patterns):
            if a:
                a = re_sp.sub(" ", a).lower()
                for x in (
                    r"[aáà]",
                    r"[eéè]",
                    r"[iíì]",
                    r"[oóò]",
                    r"[uúù]",
                ):
                    a = re.sub(rf"(?<!\[)(?![^\[]*\]){x}", x, a)
                arr.append(sp_like.join(a.split()))
        main_r = "(" + "|".join(arr) + r")"
        self.__match = re.compile(
            r"^"+sp_like+main_r+sp_like+"$",
            flags=re.I
        )
        self.__search = re.compile(
            r"\b"+main_r+r"\b",
            flags=re.I
        )

    def match(self, s: str):
        return self.__match.match(s)

    def search(self, s: str):
        return self.__search.search(s)


def find_tags(tag: str):
    ok: list[str] = []
    for k, v in TAGS.items():
        if v.match(tag):
            ok.append(k)
    return tuple(ok)


def normalize_tag(tag: str):
    if len(tag.strip()) == 0:
        return None
    alias: set[str] = set()
    for x in re.split(r"\s+[@#]\s*", tag):
        x = re_sp.sub(" ", x).lstrip(" #@").strip()
        if len(x) == 0 or RM_TAG.match(x):
            continue
        match = find_tags(x)
        if match:
            for o in match:
                if not RM_TAG.match(o):
                    alias.add(o)
            continue
        if (" " in x and x == x.upper()) or x == x.lower():
            x = x.capitalize()
        if not RM_TAG.match(x):
            alias.add(x)
    return tuple(sorted(alias))


def create_data_tags(*args: tuple[str, ...] | str):
    data: dict[str, re.Pattern] = dict()
    for k in args:
        if isinstance(k, tuple):
            v = ReTag(*k)
            k = k[0]
        elif isinstance(k, str):
            v = ReTag(k)
        else:
            raise ValueError(f"Tipo incorrecto {type(k)}")
        if k in data:
            raise ValueError(f"Duplicado: {k}")
        data[k] = v
    return MappingProxyType(data)


RM_TAG = ReTag(
    # Poco significativas
    r"Reivindica(r|ión)",
    r"Resistencia",
    r"Comunidad",
    r"Dinámicas",
    r"Contacto",
    r"Acto P[úu]blico",
    r"Acto Informativo",
    r"Acción",
    r"Intensivo",
    r"Evento Semanal",
    r"Luchas?",
    r"Ciudad",
    r"Laboratorios? ciudadanos?",
    r"Programación actividades",
    r"Programación",
    r"Iniciación",
    r"Actividad(es)?",
    r"Colectivo",
    r"Participación",
    r"Acción comunitaria",
    r"Madrid cultura",
    r"Madrid free",
    r"Madrid",
    r"Madrid Comunitario",
    r"Espacios para la Participación",
    r"Transformación social",
    r"creatividad",
    r"Experimental",
    r"Renovación",
    r"Rodajes?",
    r"sierra",
    r"Apo",
    r"Audiovisual",
    r"Participación Comunitaria",
    r"Gilipollas",
    r"Haciendo Barrio",
    r"Vecinas",
    r"Encuentro",
    r"Encuentro Abierto",
    r"Evento Solidario",
    r"punto de encuentro",
    r"barrios?",
    r"benefico",
    r"calles?",
    r"compartir",
    r"Comunicados?",
    r"Convocatorias?",
    r"Dere",
    r"nuev[oa]s?",
    r"(nueva )?Iniciativa vecinal",
    r"Luchas? social(es)?",
    r"Luchas? local(es)?",
    r"Luchas? Autónomas?",
    r"planes",
    r"Proyectos? colaborativos?",

    # Lugares (esto ya sale en la dirección)
    r"Círculo de bellas artes",
    r"CS Vicente Soldevilla",
    r"CSO Atalaya",
    r"Pequeño Cine Estudio",
    r"La Yuntera",
    r"Centro Cultural Paco Rabal",
    r"Centro Comunitario Guatemala",
    r"Centro Cultural Usera",

    # Barrios (no hace falta porque aparece en la dirección)
    r"España",
    r"Canillejas",
    r"Fuenlabrada",
    r"Somosierra",
    r"Aluche",
    r"San Blas",
    r"Sierra Norte",
    r"Retiro",
    r"Latina",
    r"Lavapies",
    r"Guadarrama",
    r"Galapagar",
    r"Bustarviejo",
    r"Borromeo",
    r"Alcalá de Henares",
    r"Abrantes",
    r"Puerta del Sol",
    r"Hortaleza",
    r"La latina",
    r"Pueblo Vallekas",
    r"Collado Villalba",
    r"Getafe",
    r"Moratalaz",
    r"La Prospe",
    r"sierra Oeste",
    r"Arganzuela",
    r"ciudad lineal",
    r"Valle[ck]as",
    r"Tetuán",
    r"Móstoles",
    r"Vicálvaro",
    r"Carabanchel",
    r"Puente de Vallecas",
    r"Prosperidad",
    r"arg",
)

TAGS = create_data_tags(
    (
        "Taller",
        r"taller(es)?",
        r"taller intensivo",
        r"Cocina vegana",
        r"taller cocina vegana",
        r"Taller de cuerdas",
        r"Taller Web",
        r"Ciclo taller",
        r"Entrenamiento actoral",
        r"Escuelita",
        r"Eskuelita okupa",
        r"Cocina",
        r"Expressión Vocal",
        r"Expresión corporal",
        r"Cicloatelier",
        r"Ciclotaller",
    ),
    (
        "CA-AIT",
        r"CNT AIT",
        r"ait",
        r"CNT AIT Madrid",
    ),
    (
        "Acampada Sol",
        "Sol tiene inquilinas",
    ),
    (
        "Improvisación",
        r"Impro",
        r"Eki escuela kancaneo impro",
        r"Improvisación con Señas"
    ),
    (
        "Perú",
        r"Colectivo Peruanxs",
        r"SOS PERU",
    ),
    (
        "BDS",
        r"BDS Madrid"
    ),
    (
        "Antifacismo",
        r"Memoria antifacismo",
        r"Antifa",
    ),
    (
        "Recaudación",
        r"Recaudaci[oó]n( para las victimas)?",
    ),
    (
        "Santuario de animales",
        r"Santuarios?",
        r"Santuarios? de animales",
    ),
    (
        "Antifranquismo",
        r"Anti?Franquista",
        r"Campos de concentración de Franco",
        r"Franco",
    ),
    (
        "Crowdfunding",
        "Goteo",
    ),
    (
        "Gentrificación",
        r"Lavapiés al límite",
    ),
    (
        "Formación",
        r"Autoformación",
        r"Anarcademia",
        r"FIRMACIÓN en Acción Directa No Violenta",
        r"Formación en ADNV",
        r"Escuela",
        r"Academia",
        r"Webinar",
    ),
    (
        "Mapuche",
        r"Resistencia Mapuche",
        r"Pueblo Nación Mapo?uche",
        r"Trawunche( Madrid)?",
    ),
    (
        "Sin poli",
        "(Red )?Sin poli",
    ),
    (
        "Navidad",
        "Resistamos a la Navidad",
        "Gala de Navidad",
    ),
    (
        "Online",
        r"Campaña Online",
    ),
    (
        "Renta básica universal",
        r"Renta b[aá]sica universal( e incondicional)?",
        r"RBUI?",
    ),
    (
        "CSO La Rosa",
        "La Rosa",
    ),
    (
        "Clases",
        r"CLASE",
        r"Clases de castellano"
    ),
    (
        "Cinefórum",
        r"Cortometraje",
        r"Cine fórum",
        r"Video Fórum",
        r"Cine Latino",
        r"Cine club",
        r"películas?",
        r"Cinefórum (Tabacalera|Rebelde)",
        r"Criticlub",
        r"Películas?",
        r"Documental(es)?",
        r"Cine",
        r"Cine De Verano",
        r"Cine Español",
        r"Cine independiente",
        r"Palestine Cinema Days",
        r"Proyección",
        r"Más cine",
        r"Film lab Palestine",
        r"Antidocumental",
    ),
    (
        "Huelga",
        r"Huelga 11 N",
        r"Huelga general",
        r"Huelga Indefinida",
        r"a la huelga",
        r"Voy A la Huel?ga",
        r"Lo paramos todo",
    ),
    (
        "Concurso",
        r"Concursos?( abiertos?)?"
    ),
    (
        "CS La Brecha",
        "La Brecha",
    ),
    (
        "1M",
        "1 Mayo Interseccional",
        "1º de Mayo Interseccional",
    ),
    (
        "Abrazo al agua",
        r"Abrazo Al Agua 12A",
    ),
    (
        "Rebelión o Extinción",
        r"Rebeli[oó]n o Extinci[oó]n",
        r"Rebeli[oó]n Extinci[oó]n",
        r"Extinci[oó]n o Rebeli[oó]n",
        r"Extincti[óo]n Rebelli[óo]n",
    ),
    (
        "La Farma",
        r"Arranca La Farma",
    ),
    (
        "Club de lectura",
        r"(Club|Grupo) de lectura",
        r"Tertulia literaria",
        r"En el cafe",
    ),
    (
        "Es la EKO",
        r"ES LA EKO",
        r"EKO",
        r"eko carabanchel",
    ),
    (
        "Comida",
        "Comida vegana",
        "Comida de traje",
        "Comida popular",
        r"Comida vegetariana",
    ),
    (
        "Micro abierto",
        r"Mi[kc]ro Abierto",
        r"Showcase y micro abierto",
    ),
    (
        "Concentración",
        r"Concentraci[óó]n vecinal"
    ),
    (
        "Showcase",
        r"Showcase y micro abierto",
    ),
    (
        "Local anarquista Magdalena",
        r"magdalena",
    ),
    (
        "Anarquismo",
        r"Anarquista",
        r"Anarquía",
        r"Libro anarquista",
        r"Anarcosindicalismo",
        r"Bienal Anarquista Madrid",
        r"Anarcademia",
    ),
    (
        "CSOA la Casika",
        r"CSOA La Casika",
        r"La Casika",
    ),
    (
        "Acción directa no violenta",
        r"FIRMACIÓN en Acción Directa No Violenta",
        r"Formación en ADNV",
        r"ADNV",
        r"acción directa",
    ),
    (
        "No monogamia",
        r"Poliamor( Madrid)?",
        r"Anarquía Relacional:?",
        r"Poliampr",
    ),
    (
        "Ateneo la Maliciosa",
        r"La Maliciosa",
    ),
    (
        "Ateneo",
        r"Ateneos?",
    ),
    (
        "CSOA La Ferroviaria",
        r"La Ferroviaria",
        r"La Ferro",
        r"Ferro",
    ),
    (
        "Sanidad pública",
        r"(Salud|Sanidad) P[úu]blica",
        r"Salvemos La Sanidad P[úU]blica Madrid",
        r"Yo Defiendo Sanidad P[úU]blica",
        r"MuEvete Por La Sanidad P[úU]blica 26 MAR",
        r"MEDSAP",
        r"Marea Blanca",
    ),
    (
        "Educación pública",
        r"SALVEMOS LA EDUCACI[óO]N P[úU]BLICA",
        r"Plataforma De Vallekas Por La Educaci[oó]n P[uú]blica",
        r"menos lectivas",
        r"Marea Verde",
        r"Profesorado",
        r"No Sin FP No Sin Prácticas",
        r"No Sin Infantil",
    ),
    (
        "Antifascista",
        r"Antifascistos?",
        r"Mostoles AntiFascista",
        r"fascismo( fósil)?",
    ),
    (
        "Costura",
        r"Antifashion",
        r"coser",
        r"Descoser",
        r"antif",
        r"Antifashion",
        r"Reciclado textil",
        r"no moda",
        r"Arreglos",
        r"Textil",
        r"Bordar",
    ),
    (
        "Cartelería",
        r"Cartel(es)?",
    ),
    (
        "Antiespecismo",
        r"Rescate antiespecista",
        r"Stop Animal Research",
        r"Defensa animal",
        r"Antiespecista",
        r"Vivotecnia",
        r"Cerremos Vivotecnia Por Los Animales",
        r"Cerremos Vivotecnia",
        r"Stop Animal Testing",
        r"Anti especismo",
        r"Liberaci[oó]n Animal",
        r"derechos animales",
        r"Experimentaci[oó]n Animal",
        r"Stop Animal Testing",
        r"Animales en Laboratorio",
        r"Vivisección",
        r"Industria Cárnica",
        r"Antivivisección",
    ),
    (
        "Antirracismo",
        r"Madrid Antirracista",
        r"Antir r?acismo",
        r"descolonic[ée]monos",
        r"Asamblea descolonic[eé]monos",
        r"Racismo Estructural",
        r"SOS Racismo",
        r"Racismo Institucional",
        r"Asociaci[oó]n Ex Menas",
        r"Otoño Anti r?racista",
        r"Anti CIEs?",
        r"CIE",
        r"(Mame )?Mbaye",
    ),
    (
        "Antirrepresión",
        r"Anti r?represivo",
        r"Movimiento Anti r?represivo De Madrid",
        r"Vermut? antirrepre",
        r"antirrepre",
        r"Hacer sindicalismo no es delito",
    ),
    (
        "Trabajo sexual",
        r"Trabajadoras sexuales",
    ),
    (
        "Deporte",
        r"Capoeira",
        r"Skate",
        r"Boxeo",
        r"Preparaci[oó]n F[ií]sica",
        r"Entrenamiento",
        r"Deporte popular",
        r"Ping pong",
        r"Baloncesto",
        r"Voleybol",
        r"Voleibol",
        r"Rugby",
        r"Fútbol Femenino",
        r"Yoga",
        r"YogaPatio Yoga Auto-Cuidado",
        r"Artes Marciales",
        r"Gimnasia",
        r"Tai-chi( Zen)?",
        r"Petanca",
    ),
    (
        "Picnic",
        "Picnic urbano",
    ),
    (
        "Antigordofobia",
        r"(anti )?Gordofobia",
        r"Bloke Grode",
        r"Bloke Gorde",
    ),
    (
        "Crisis climática",
        r"Crisi Climatica",
        r"calentamiento global",
        r"Alianza por el Clima",
        r"cambio clim[aá]tico",
        r"Justicia Clim[aá]tica",
        r"Refugiados Clim[aá]ticos",
        r"Refugios clim[aá]ticos",
        r"Lucha Clim[aá]tica",
        r"activismo clim[aá]tico",
        r"Arte por el Clima",
        r"COP",
    ),
    (
        "Arte",
        r"Encuentros artísticos",
        r"Artes?",
        r"Artes? por el Clima",
        r"Artes? emergente",
        r"Artes? Contemporáneo",
        r"Artes? Contemporeneo",
        r"Artes? Comunitaria",
        r"Artes? graficas",
    ),
    (
        "Fanzine",
        r"Presentación Fanzine",
        r"Fanzines?",
        r"Diademuertos fanzinecomunitario",
    ),
    (
        "Mad Convócala",
        r"mad conv[óo]ca la",
        r"mad\.conv[óo]ca\.la",
    ),
    (
        "Batalla naval",
        r"Batalla Naval VK",
        r"Cofrad[ií]a Marinera De Vallekas",
        r"Vallekas Puerto De Mar",
    ),
    (
        "Asamblea Carabanchel",
        r"AsamCarabanchel",
    ),
    (
        "Palestina",
        "AlKarama",
        "Gaza",
        "De Gaza al mundo",
        "palestina libre",
        "Marea Palestina",
        "Acampada x Palestina",
        "Asamblea Madrid con Palestina",
        "Vallekas Por Palestina",
        "Artistas por Palestina",
        "Defendemos Palestina",
        "poesía por palestina",
        "free palestine",
        "Film lab Palestine",
        "Palestine Cinema Days",
        "Paremos El Genocidio",
    ),
    (
        "Poesía",
        "Poesía Revindicativa",
        "Versos contra el genocidio",
        "poesía por palestina",
        "Poética Negra"
    ),
    (
        "Infantil",
        r"Pekes Friendly",
        r"Peques",
        r"niñ[aexo@]s",
        r"Actividad Infantil",
        r"teatro infantil",
        r"Escuelita",
        "Infancia y juventud",
    ),
    (
        "Juventud",
        "Jóvenes",
        "Infancia y juventud",
    ),
    (
        "Queer",
        "cuir",
    ),
    (
        "Teatro",
        r"teatro infantil",
        r"Teatro político",
        r"Micro teatro",
        r"Teatro sagrado",
    ),
    (
        "Aniversario 15M",
        r"\d+ años 15 M",
    ),
    (
        "Kafeta",
        r"[cK]afeta",
        r"[cK]afeta de tardeo",
    ),
    (
        "Asociación vecinal",
        r"Asociación(es)? Vecinal(es)?",
        r"Asociación De Vecin@s Alto Del Arenal",
        r"Manoteras Asociación Vecinal",
        r"Asociación Vecinal Lucero",
        r"Asociación Vecinal PAU del Ensanche de Vallekas"
    ),
    (
        "EVA",
        r"Espacio Vecinal Arganzuela",
        r"EVA Sigue",
    ),
    (
        "CSA 3 peces 3",
        r"CSA (Tres|3) Peces( (Tres|3))?",
        r"(Tres|3) peces (Tres|3)",
    ),
    (
        "CSA La Cheli",
        r"CSA? La Cheli",
    ),
    (
        "LGTBIQA+",
        r"LGTB[QIA\+]*+",
        r"Docentes LGTB[QI\+]*",
        r"Memoria Feminista Interseccional LGTB[QIA\+]*",
        r"Docentes LGTB[QIA\+]*",
        r"Colectivo Bisexual Taberna Bi",
        r"derechos LG(BT|TB)[QIA\+]*",
    ),
    (
        "Radio",
        r"Radio Libre",
        r"Radio Vallekas",
        r"Radio libre",
        r"Radio Comunitaria",
        r"radio enlace",
        r"radios libres",
        r"Agora Sol( Radio)?",
    ),
    (
        "Feminismo",
        r"Feminista",
        r"Feminosmo",
        r"Feministas prospe",
        r"asamblea feminista agz",
        r"feminismos?",
        r"transfeminismo",
        r"ecofeminismo",
        r"Movimiento Feminista Madrid",
        r"lucha feminista",
        r"Cadena Feminista",
        r"Contra Las Violencias Machistas",
        r"El Machismo Mata",
        r"Yo si te creo",
        r"Vallekas Antipatriar[ck]al",
        r"Sin Nosotras No Se Mueve El Mundo",
        r"NO recortes En Madrid en Igualdad",
        r"Transfeminista",
        r"Garaldea ecofeminista",
        r"Femen",
        r"Ni Una Menos",
    ),
    (
        "Repair café",
        r"Repair Caf[eé]( Madrid)?",
    ),
    (
        "Sindicato de inquilinas",
        r"Sindicato De Inquilin[oax@]s",
    ),
    (
        "Veganismo",
        r"Go Vegan",
        r"Vegano?",
        r"aprende veganismo",
        r"taller cocina vegana",
        r"taller vegano",
        r"Veguiterraneo",
        r"D[ii]eta vegetal",
        r"Transición Dieta Vegetal",
        r"Cocina vegana",
    ),
    (
        "Derechos humanos",
        r"ddhh",
    ),
    (
        "Espacio de Igualdad",
        r"Espacio de Igualdad Elena Arnedo Soriano",
    ),
    (
        "Hacklab",
        r"Hacklab Uni(versidad)? Popular",
        r"hack lab",
        r"AdHack",
    ),
    (
        "Mercadillo",
        r"Mercadillo artesanas",
        r"Mercadillo Solidario",
        r"Artesanias",
    ),
    (
        "Servicios públicos",
        r"Vallekas Por Lo P[uú]blico",
        r"NO recortes servicios públicos",
    ),
    (
        "Coro",
        "Coros",
        "Canto",
    ),
    (
        "Aborto",
        r"aborto( libre)?",
        r"Derecho al Aborto",
    ),
    (
        "8M",
        r"8M(\d+)?",
        r"Comisión 8M",
    ),
    (
        "Trueque",
        r"Tru?eque( Solidario)?",
        r"Intercambio",
        r"Intercambio de Libros",
        r"Intercambio Libros",
    ),
    (
        r"Antimilitarismo",
        r"Antimilitarista",
        r"anti militarista",
        r"Alto El Fuego YA",
        r"Desarma Madrid",
        r"Stop Re Arm Europe",
        r"FIn al comercio de armas",
    ),
    (
        "Comedia",
        "Humor",
        "Stand up",
    ),
    (
        "Guerra civil",
        r"Guerra civil española",
    ),
    (
        "Orgullo loco",
        r"Orgullo loco( Madrid)?",
        r"Orgullo loco prende madrid",
    ),
    (
        "Psiquiatría",
        "Antipsiquiatría"
    ),
    (
        "Vivienda",
        r"PAH",
        r"OVT",
        r"PAH Vallekas",
        r"Vivienda es derecho",
        r"Organizaci[oó]n de Vivienda Tetuán",
        r"Sindicato Vivienda Carabanchel",
        r"Sindicato de Vivienda de Tetu[aá]n",
        r"Asamblea de Vivienda del Pilar",
        r"asamblea de vivienda de villalba",
        r"derecho a la vivienda",
        r"Plataforma De Afectados Por La Hipoteca",
        r"Lucha Inquilina",
        r"AVdP",
        r"Alquiler",
        r"Sin Casa No Hay Vida",
        r"Prorroga Alquiler",
        r"Alquiler seguro",
        r"Desahucio",
        r"Ley del Suelo",
        r"Madrid contra la Lider",
    ),
    (
        "Antipunitivismo",
        r"Anticarcelarias",
        r"Prision(es)?",
        r"Carcel(es)?",
    ),
    (
        "Hip hop",
        "Hip-hop",
        "hiphop"
    ),
    (
        "Solidaridad",
        r"Solidaria",
        r"Actividad Solidaria",
    ),
    (
        "Trans",
        r"Ley trans",
        r"Habra Ley Trans",
        r"Trans en lucha"
    ),
    (
        "Pensiones",
        "Pensionistas",
    ),
    (
        "Migración",
        r"Antifronteras",
        r"Migraci[óo]n(es)?",
        r"Resistencia Migrante",
        r"Cultura Migrante",
        r"La Ollita Migra",
        r"Ollita Migra",
        r"Ollita migrante",
        r"Ninguna persona es ilegal",
        r"Regularización",
        r"Regularizaci[oó]n( extraordinaria)?",
        r"Regularizaci[oó]n Ya",
        r"ILP Regularizaci[óo]n",
        r"Bienvenidxs Refugiadxs",
        r"No Borders",
    ),
    (
        "Música",
        r"Blues",
        r"Jazz",
        r"M[úuù]sica( (Social|Politica))?",
        r"Conciertos?",
        r"conci",
        r"Creaci[óo]n musical",
        r"Musica Cubana",
        r"Musica en directo",
        r"Rap",
        r"Trap",
        r"Afrobeat",
        r"Cumbia",
        r"Salsa",
        r"JAM",
        r"JAMLLECAS",
        r"Technovermu",
        r"Techno",
    ),
    (
        r"Concierto",
        r"Conciertos",
        r"Conci",
    ),
    (
        r"JAM",
        r"JAMLLECAS",
    ),
    (
        "Techno",
        "technovermu"
    ),
    (
        "Baile",
        r"Baile( Social)?",
        r"Cumbia",
        r"Salsa",
        r"Swing",
        r"Swing De Barrio",
        r"swing madrid",
        r"Perreo",
        r"Si no puedo bailar no es mi revolución",
        r"twerk(ing)?",
    ),
    (
        "Lesbianas",
        r"Lesbianas?",
        r"Bloque Bollero",
        r"Bolleras?",
    ),
    (
        "Danza",
        r"Danza Contempor[aá]nea",
        r"Danzas Tradicionales",
        r"Breaking( dance)?",
    ),
    (
        "IA",
        "inteligencia artificial",
    ),
    (
        "Mesa redonda",
        r"Mesas? redondas?",
        r"Jornada y mesas? redondas?",
    ),
    (
        "Jornada",
        r"Jornadas?",
        r"Jornada y mesas? redondas?",
    ),
    (
        "Debate",
        r"debates?",
        r"Debater",
    ),
    (
        "Charla",
        r"Charlas?",
        r"Di[aá]logo",
        r"Coloquio",
        r"Conversatorio",
        r"concersatorio",
    ),
    (
        "Conferencia",
        r"Conferencias?"
    ),
    (
        "Ecologismo",
        r"Ecología",
        r"Ecolog[iìí]a( (social|Real))?",
        r"Tecno ecologismo",
        r"ecofeminismo",
    ),
    (
        "Justicia transformadora",
        r"Justicia transformativa",
    ),
    (
        "Economía",
        r"Econom[ií]a( popular)?",
        r"Economía Socialista Libertaria",
        r"Econonía( social)?"
    ),
    (
        "Wallmapu",
        r"Tu Patio con Wallmapu",
    ),
    (
        "Apoyo mutuo",
        "Acción de apoyo mutuo"
    ),
    (
        "Canarias",
        r"Diaspora canaria en brega",
        r"Canarias tiene un limite",
        r"canarias se agota",
    ),
    (
        "Cañada Real",
        "Cañada Se Queda",
        "Luz para cañada"
    ),
    (
        "Ley mordaza",
        r"Derogación leí mordaza",
    ),
    (
        "Exposición",
        r"Expo( colectiva)?",
    ),
    (
        "Fiesta",
        r"Fiestas?",
        r"Fiestas? popular(es)?",
        r"Fiesta Del Agua",
        r"Fiesta flinta",
        r"Fedifiesta",
        r"Block Party",
        r"Fuestas?",
        r"Revindicación festiva",
    ),
    (
        "flinta",
        "Fiesta flinta"
    ),
    (
        "Vermut",
        r"Vermut? antirrepre",
        r"Vermut? solidario",
        "Technovermu",
    ),
    (
        "Machismo",
        "Contra Las Violencias Machistas",
        "El Machismo Mata"
    ),
    (
        "Transfeminista",
        "Transfeminismo",
    ),
    (
        "Festival",
        r"Festival de artes escénicas",
        r"FestikMAF",
        r"Teta fest",
        r"Aka fest",
    ),
    (
        "Anticapitalismo",
        "capitalismo De Vigilancia"
    ),
    (
        "Literatura",
        r"Encuentro del libro",
        r"Libro anarquista",
        r"Encuentro del Libro Comunista",
        r"Puestos de libros",
        r"Presentación libro",
        r"Presentación( de)? Libro",
        r"Libros?",
        r"Intercambio de Libros",
        r"Intercambio Libros",
        r"editorial(es)?",
    ),
    (
        "Bicicleta",
        r"Bicicletada",
        r"Bicicrítica",
        r"Bicis?",
        r"Bicifestación",
        r"Cicloatelier",
        r"Ciclotaller",
    ),
    (
        "Manifestación",
        "Bicifestación",
    ),
    (
        "Pasa calles",
        r"Passa calles?",
    ),
    (
        "Centro social",
        r"Centros? social(es)?",
        r"Salvemos el Centro Social",
        r"Más centros sociales y más empatía",
    ),
    (
        "Gestión de conflictos",
        r"Resolución de conflictos",
    ),
    (
        "Memoria histórica",
        "Asociación para la Recuperación de la Memoria Histórica",
    ),
    (
        "Autismo",
        "Autista",
        "Asamblea Autista",
        "Soy Autista"
    ),
    (
        "Asamblea",
        r"Asambleas? Abiertas?",
    ),
    (
        "Hacking",
        "Hack",
        "Hacker wars",
    ),
    (
        "Okupación",
        r"Okupa",
        r"Movimiento okupa",
    ),
    "Bicicrítica",
    "Bicicletada",
    "Teatro de la tierra",
    "CSA La Piluka",
    "Despensa solidaria",
    "GNU",
    "Autodefensa",
    "Autogestion",
    "Orgullo vallekano",
    "Orgullo critico",
    "La uni en la calle",
    "Masacre Melilla",
    "Lenguaje inclusivo",
    "En el cafe",
    "Acompañamiento juicio",
    "Transición energética",
    "Madrid no se vende",
    "Centros de datos",
    "Diaspora Canaria en brega",
    "Apoyo acción",
    "Violencia machista",
    "Haciendo Barrio",
    "12 de octubre nada que celebrar",
    "Amigos de la tierra",
    "Espacio seguro",
    "Ateneo libertario Carabanchel Latina",
    "Ecologistas en acción",
    "Recogida solidaria",
    "Rojava Azadi",
    "Soberanía comunicativa",
    "Espacio liberado",
    "La horizontal",
    "Yo defiendo este árbol",
    "Ateneo republicano de Vallekas",
    "Puerto de Vallekas",
    "Derechos humanos y de la Tierra",
    "Salud mental",
    "Soberanía digital",
    "Soberanía tecnológica",
    "Escuela de las periferias",
    "Aprendizaje colectivo",
    "Templo Afro",
    "Ocio Libre",
    "No a la tala",
    "La Villana",
    "Asesoría abierta",
    "Energía comunitaria",
    "La Caba",
    "La Prospe",
    "Madrid verde habitable",
    "Memoria democrática",
    "Seguridad integral",
    "Salvemos nuestros parques",
    "Solución para Charo",
    "Más centros sociales y más empatía",
    "CPK Bancarrota",
    "Casa de campo",
    "Mothers rebellion",
    "No Chat Control",
    "No más recortes",
    "Recupera el espacio público",
    "Metro sí pero no así",
    "La brujula",
    "Auto cuidados",
    "Fridays for future",
    "No mixto",
    "Serigrafia",
    "CSA",
    "Aarteo a presxs",
    "Abrir brecha",
    "Mujer vida libertad",
    "Defensa personal",
    "La Parceria",
    "No sin primaria",
    "Olla común",
    "Casa árabe",
    "Madres protectoras",
    "Mantenla prendida",
    "Consumo responsable",
    "Cultura libre",
    "Delicias para todas",
    "Ficción",
    "CSOA La Enredadera",
    "VIH",
    "Sindicato de manteros",
    "Punto Feminista Atalaya",
    "CNT",
    "DJ Set",
    "Ecofeminismo",
    "Desahucio",
    "Anticolonialismo",
    "Anarcosindicalismo",
    "Desobediencia civil",
    "Carteo a presxs",
    "Autoempleo",
    "Filosofía",
    "Género",
    "Blues",
    "Jazz",
    "Musica cubana",
    "Rap",
    "Salsa",
    "Cumbia",
    "Trap"
)
