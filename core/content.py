"""Institutional content for the public pages. Structure and texts follow the client's mockup
(mejorasweb_Alicia/maqueta_web(estructura)/index.html); logos and photos are paths under static/."""

# Organizers page cards (and the logos / footer list everywhere else).
ORGANIZERS = [
    {
        'name': 'ETSi · Universidad de Sevilla',
        'title': 'Escuela Técnica Superior de Ingeniería de Sevilla (ETSi)',
        'kicker': 'Institución anfitriona',
        'description': 'Centro universitario de la Universidad de Sevilla cuya misión es el estudio, la docencia y la '
                       'investigación en el ámbito de la Ingeniería, formando a casi 6.000 alumnos en 5 programas PARS '
                       '(Aeronáutico, Caminos, Industrial, Químico y Telecomunicación), 3 Grados Andalucía Tech y 7 '
                       'Másteres universitarios, con más de 17.000 titulados en sus más de 50 años de trayectoria.',
        'logo': 'img/organizadores/etsi.png',
        'url': 'https://www.etsi.us.es',
        'links': [('Web oficial: www.etsi.us.es', 'https://www.etsi.us.es')],
    },
    {
        'name': 'EUROAVIA Sevilla',
        'title': 'EUROAVIA Sevilla',
        'kicker': 'Asociación aeroespacial',
        'description': 'Fundada en 2008 dentro de la Asociación Europea de Estudiantes de Ingeniería Aeroespacial (creada '
                       'en 1959, con más de 40 grupos locales en 16 países), EUROAVIA Sevilla es la sede local más '
                       'numerosa de Europa con más de 200 socios. Organiza talleres técnicos (cohetes, aeroplanos, '
                       'CATIA, MATLAB, LaTeX), visitas industriales y congresos internacionales.',
        'logo': 'img/organizadores/euroavia-sevilla-logo.png',
        'url': 'https://sevilla.euroavia.eu',
        'links': [('EUROAVIA Sevilla', 'https://sevilla.euroavia.eu'), ('EUROAVIA Internacional', 'https://euroavia.eu')],
    },
    {
        'name': 'ESTIEM Local Group Seville',
        'title': 'ESTIEM Local Group Seville',
        'kicker': 'Organización Industrial y Gestión',
        'description': 'ESTIEM reúne a más de 60.000 estudiantes europeos de Ingeniería de 77 universidades en 26 países. '
                       'Especializada en el ámbito de la Organización Industrial, impulsa programas como Lean Six Sigma, '
                       'la competición europea de consultoría TIMES y encuentros internacionales como el Council '
                       'Meeting, acercando a futuros ingenieros y empresas de toda Europa.',
        'logo': 'img/organizadores/estiem-sevilla-logo.png',
        'url': 'https://www.estiemlgseville.org',
        'links': [('ESTIEM LG Seville', 'https://www.estiemlgseville.org'), ('ESTIEM Europa', 'https://www.estiem.org')],
    },
    {
        'name': 'VANTUS AeroTeam',
        'title': 'VANTUS AeroTeam',
        'kicker': 'Equipo de competición RPA',
        'description': 'Bajo el lema «Diseña, Crea, Vuela», el equipo de Vehículo Aéreo No Tripulado de la Universidad de '
                       'Sevilla reúne a estudiantes de la ETSi organizados en departamentos técnicos (dinámica de vuelo, '
                       'estructuras, actuaciones y sistemas) y de apoyo para diseñar, fabricar y volar aeronaves ligeras '
                       'radiocontroladas en competiciones universitarias internacionales.',
        'logo': 'img/organizadores/vantus.png',
        'url': 'https://vantusteam.com',
        'links': [('Web oficial: vantusteam.com', 'https://vantusteam.com')],
    },
]

# From https://etsi.us.es/empresas-practicas/catedras-de-empresas (logos downloaded from that page).
CHAIRS_URL = 'https://etsi.us.es/empresas-practicas/catedras-de-empresas'
_CHAIR = 'https://etsi.us.es/empresas-practicas/catedras'
CHAIRS = [
    {'name': 'Cátedra INERCO', 'logo': 'img/catedras/inerco.png', 'url': f'{_CHAIR}/catedra-inerco'},
    {'name': 'Cátedra ENDESA RED', 'logo': 'img/catedras/endesa-red.png', 'url': f'{_CHAIR}/catedra-endesa-red'},
    {'name': 'Cátedra MP', 'logo': 'img/catedras/mp.png', 'url': f'{_CHAIR}/catedra-mp'},
    {'name': 'Cátedra Aeroespacial AIRBUS GROUP', 'logo': 'img/catedras/airbus.png',
     'url': f'{_CHAIR}/catedra-aeroespacial-airbus-group'},
    {'name': 'Cátedra de Prevención de Riesgos Laborales PRL', 'logo': 'img/catedras/prl.png',
     'url': f'{_CHAIR}/catedra-de-prevencion-de-riesgos-laborales-prl'},
    {'name': 'Cátedra Moeve Energía', 'logo': 'img/catedras/moeve.jpg', 'url': f'{_CHAIR}/catedra-cepsa-energia'},
    {'name': 'Cátedra del Agua de EMASESA', 'logo': 'img/catedras/emasesa.png',
     'url': f'{_CHAIR}/catedra-del-agua-de-emasesa'},
    {'name': 'Cátedra Economía Circular', 'logo': 'img/catedras/economia-circular.svg',
     'url': f'{_CHAIR}/catedra-economia-circular'},
    {'name': 'Cátedra de IoT (Internet de las Cosas)', 'logo': 'img/catedras/iot.jpg',
     'url': f'{_CHAIR}/catedra-de-lot-internet-de-las-cosas_'},
    {'name': 'Cátedra de Ingeniería y Modelos de Negocio', 'logo': 'img/catedras/ingenieria-modelos-negocio.jpg',
     'url': f'{_CHAIR}/catedra-de-ingenieria-y-modelos-de-negocio'},
    {'name': 'Cátedra INDRA de Vigilancia Espacial', 'logo': 'img/catedras/indra.png',
     'url': f'{_CHAIR}/catedra-INDRA-Vigilancia-Espacial'},
    {'name': 'Cátedra Hitachi Energy', 'logo': 'img/catedras/hitachi-energy.png',
     'url': f'{_CHAIR}/catedra-hitachi-energy'},
    {'name': 'Cátedra Hitachi Energy PCS', 'logo': 'img/catedras/hitachi-energy-pcs.png',
     'url': f'{_CHAIR}/catedra-hitachi-energy-PCS'},
    {'name': 'Cátedra de Ciberseguridad y Ciberinteligencia BeOneSec', 'logo': 'img/catedras/beonesec.png',
     'url': f'{_CHAIR}/catedra-de-ciberseguridad-y-ciberinteligencia-beonesec'},
    {'name': 'Cátedra Schneider Electric: Digitalización e inteligencia artificial industrial',
     'logo': 'img/catedras/schneider.png', 'url': f'{_CHAIR}/catedra_schneider_electric'},
    {'name': 'Cátedra GHENOVA de proyectos integrados de la Universidad de Sevilla', 'logo': 'img/catedras/ghenova.png',
     'url': f'{_CHAIR}/catedra-ghenova-de-proyectos-integrados-de-la-universidad-de-sevilla'},
    {'name': 'Cátedra Wingenia-Energía', 'logo': 'img/catedras/wingenia.png', 'url': f'{_CHAIR}/catedra-Wingenia-Energia'},
    {'name': 'Cátedra Azvi', 'logo': 'img/catedras/azvi.png', 'url': f'{_CHAIR}/catedra-Azvi'},
    {'name': 'Cátedra Lantania: Ingeniería y Tecnología del Agua', 'logo': 'img/catedras/lantania.jpg',
     'url': f'{_CHAIR}/catedra-lantania'},
    {'name': 'Cátedra évo de Movilidad de Nueva Generación', 'logo': 'img/catedras/evo.jpeg'},
]

# General mailbox of the organization (footer, exhibitors page, «Escríbenos» links).
GENERAL_EMAIL = 'esiem-etsi@us.es'

CONTACT_EMAILS = [
    {'label': 'Email', 'email': GENERAL_EMAIL},
    {'label': 'Dirección', 'email': 'direccion-esiem-etsi@us.es'},
]

# People on the «Contacto» page.
CONTACT_PEOPLE = [
    {'kicker': 'Coordinación General ESIEM', 'name': 'Secretaría y Organización ESIEM',
     'role': 'Gestión de empresas, stands, catálogo y mesas redondas', 'email': GENERAL_EMAIL, 'phone': ''},
    {'kicker': 'Dirección', 'name': 'Dirección de ESIEM', 'role': '', 'email': 'direccion-esiem-etsi@us.es', 'phone': ''},
    {'kicker': 'Gestión Administrativa y Facturación', 'name': 'Sra. Rosa Vela',
     'role': '', 'email': 'relemp-etsi@us.es', 'phone': '954 487 310'},
]

# Icons: simple-icons (CC0) in static/img/redes/; `brand` is the CSS background of the icon tile.
SOCIAL_LINKS = [
    {'name': 'LinkedIn', 'title': 'LinkedIn Oficial', 'handle': 'ESIEM', 'url': 'https://www.linkedin.com/company/esiem/',
     'icon': 'img/redes/linkedin.svg', 'brand': '#0A66C2', 'tagline': 'Empresas, ponentes y red profesional'},
    {'name': 'Instagram', 'title': 'Instagram (@esiem_etsi)', 'handle': '@esiem_etsi',
     'url': 'https://www.instagram.com/esiem_etsi/', 'icon': 'img/redes/instagram.svg',
     'brand': 'linear-gradient(45deg, #F58529, #DD2A7B 50%, #8134AF 75%, #515BD4)', 'tagline': 'Día a día, avisos y ambiente'},
]

# «Sobre la ETSi» figures (ESIEM dossier): (value, label).
ETSI_FIGURES = [
    ('+50 años', 'De historia y excelencia académica'),
    ('+17.000', 'Ingenieros titulados en sus aulas'),
    ('~6.000', 'Estudiantes activos y +500 profesores'),
    ('~900 / año', 'Nuevos egresados de Grado y Máster'),
]

# Figures bar floating under the home hero (copy of the aesthetic mockup): (prefix, number, bold label, rest).
HOME_FIGURES = [
    ('+', '20 años', 'De trayectoria', 'conectando alumnos y empresas'),
    ('+', '60', 'Empresas y entidades', 'referentes en cada edición'),
    ('+', '4.000', 'Estudiantes', 'convocados de Grado y Máster'),
    ('+', '15', 'Titulaciones de Grado y Máster', 'en 8 especialidades'),
]

# Photos of past editions in the home carousel (static paths); the second one starts centred.
HOME_CAROUSEL = [
    ('img/web/carrusel-1.jpg', 'Stand de empresa en ESIEM'),
    ('img/web/carrusel-2.jpg', 'Ponencia y encuentro empresarial en ESIEM'),
    ('img/web/carrusel-3.jpg', 'Estudiantes en la zona de stands de la ETSi'),
    ('img/web/carrusel-4.jpg', 'Punto de información de ESIEM'),
]

# Horizontal photo gallery («Información» of the edition and «Ediciones anteriores»): (path, title).
GALLERY = [
    ('img/galeria/esiem2026-stands01.jpg', 'El hall de la ETSi lleno de stands'),
    ('img/galeria/17.jpg', 'Conversaciones en el stand de Airbus'),
    ('img/galeria/19.jpg', 'Mesas redondas temáticas'),
    ('img/galeria/7.jpg', 'Estudiantes recorriendo la zona de stands'),
    ('img/galeria/27.jpg', 'Aulas llenas durante las ponencias'),
    ('img/galeria/22.jpg', 'Presentaciones de empresa'),
    ('img/galeria/13.jpg', 'El equipo de Cox con los estudiantes'),
    ('img/galeria/esiem2026-interaccion03.jpg', 'Dudas resueltas cara a cara'),
    ('img/galeria/18.jpg', 'De visita en el stand de Carrier'),
    ('img/galeria/12.jpg', 'Proyectos de ingeniería en el stand de Sener'),
    ('img/galeria/esiem2026-interaccion04.jpg', 'Primer contacto con la empresa'),
    ('img/galeria/15.jpg', 'Networking entre stands'),
    ('img/galeria/esiem2026-voluntarios03.jpg', 'El equipo de alumnos colaboradores'),
]

# «Mesas redondas»: photos of the ESIEM 2026 round tables (path, title).
ROUND_TABLE_GALLERY = [
    ('img/galeria/19.jpg', 'Mesa redonda en el aula 008'),
    ('img/galeria/20.jpg', 'Ponentes de empresas líderes'),
    ('img/galeria/esiem2026-mesaredonda01.jpg', 'Debate con los estudiantes'),
    ('img/galeria/22.jpg', 'Presentación de Ghenova'),
    ('img/galeria/23.jpg', 'Retos tecnológicos del sector'),
    ('img/galeria/24.jpg', 'Ponencia ante los estudiantes'),
    ('img/galeria/25.jpg', 'Aulas llenas de alumnos'),
    ('img/galeria/26.jpg', 'Turno de preguntas'),
    ('img/galeria/28.jpg', 'Perfiles más demandados'),
]

# «Ediciones anteriores»: cumulative figures (value, label), timeline and companies wall.
PAST_FIGURES = [
    ('23', 'Ediciones anuales'),
    ('+75', 'Empresas en ESIEM 2026'),
    ('+4.000', 'Asistentes por jornada'),
    ('+150', 'Entidades a lo largo de su trayectoria'),
]

PAST_EDITIONS = [
    {'name': 'ESIEM 2026', 'date': '19 de marzo de 2026', 'companies': '+75 empresas', 'highlight': True,
     'title': 'Récord de stands en el hall y consolidación de las mesas redondas temáticas',
     'text': 'Participación masiva de alumnos de Grado y Máster con mesas redondas simultáneas '
             'sobre Energía Renovable, Sistemas Eléctricos Inteligentes y Automatización e Industria 4.0.',
     'link': ('Catálogo ESIEM 2026 (PDF)', 'https://www.esiem.es/ESIEM_CATALOGO.pdf'), 'note': ''},
    {'name': 'ESIEM 2025', 'date': 'Marzo de 2025', 'companies': '70 empresas', 'highlight': False,
     'title': 'Impulso a los eventos exclusivos empresa-alumno durante todo el curso',
     'text': 'Ampliación de la zona expositiva a las galerías superiores de la ETSi e incorporación de talleres prácticos '
             'sobre habilidades transversales, procesos de selección técnica y certificaciones.',
     'link': None, 'note': 'Archivo histórico 2025'},
    {'name': 'ESIEM 2024', 'date': 'Marzo de 2024', 'companies': '65 empresas', 'highlight': False,
     'title': 'XXI Edición · Consolidación del formato de mesas redondas por especialidad',
     'text': 'Gran protagonismo del sector aeroespacial, energético, consultoría tecnológica e infraestructuras, '
             'fortaleciendo la colaboración entre la Dirección de la Escuela y las asociaciones estudiantiles.',
     'link': None, 'note': 'Archivo histórico 2024'},
    {'name': 'ESIEM 2023 · XX Aniversario', 'date': 'Marzo de 2023', 'companies': '+60 empresas', 'highlight': False,
     'title': 'Celebración de los 20 años de ESIEM en la ETSi',
     'text': 'Edición conmemorativa de dos décadas acercando oportunidades laborales reales a miles de egresados de la '
             'Universidad de Sevilla.',
     'link': None, 'note': 'Edición XX Aniversario'},
]

# (name, logo) for «Algunas de las empresas que han participado»; logos trimmed from estilo/Empresas.
# A company without logo ('') shows its name only.
PAST_COMPANIES = [
    ('Airbus', 'img/empresas/airbus.png'), ('Moeve', 'img/empresas/moeve.png'), ('Indra Group', 'img/empresas/indra.png'),
    ('Hitachi', 'img/empresas/hitachi.png'), ('Ghenova', 'img/empresas/ghenova.png'), ('Ineco', 'img/empresas/ineco.png'),
    ('Carrier', 'img/empresas/carrier.png'), ('Alten', 'img/empresas/alten.png'),
    ('Schneider Electric', 'img/empresas/schneider.png'), ('Endesa', 'img/empresas/endesa.png'),
    ('CT Ingenieros', 'img/empresas/ct-ingenieros.png'), ('Accenture', 'img/empresas/accenture.png'),
    ('Acciona', 'img/empresas/acciona.png'), ('Aertec', 'img/empresas/aertec.png'), ('Ayesa', 'img/empresas/ayesa.png'),
    ('Capgemini', 'img/empresas/capgemini.png'), ('Huawei', 'img/empresas/huawei.png'), ('Minsait', 'img/empresas/minsait.png'),
]

# Postal address of the ETSi (footer, «Te esperamos en la ETSi», contact page) and how to get there.
ADDRESS_LINES = ['Camino de los Descubrimientos, s/n', 'Isla de la Cartuja · 41092 Sevilla']
# Place name as Google Maps lists it, so the embed drops the pin and shows the ETSi's place card.
MAP_EMBED_URL = ('https://www.google.com/maps?q=ETSI+(Escuela+T%C3%A9cnica+Superior+de+Ingenier%C3%ADa),+Camino+de+los+Descubrimientos,+Sevilla'
                 '&z=16&output=embed')
TRANSPORT = [
    ('🚌', 'Autobuses urbanos (TUSSAM):', 'Líneas C1, C2 y 02 (parada Camino de los Descubrimientos).'),
    ('🚲', 'Carril bici y Sevici:', 'Estaciones en la puerta principal de la Escuela.'),
]

# «Documentación del evento» on the edition page; `url` empty shows «Próximamente».
EVENT_DOCUMENTS = [
    {'title': 'Catálogo oficial', 'text': 'Fichas de empresas, perfiles y ofertas', 'url': ''},
    {'title': 'Plano de ubicación de stands', 'text': 'Distribución por pasillos y hall de la ETSi', 'url': ''},
    {'title': 'Programa de mesas redondas', 'text': 'Temáticas confirmadas, aulas y horarios', 'url': ''},
]

# Academic offer, from https://etsi.us.es/estudios-y-titulaciones (programmes marked "no se oferta" left out).
_STUDIES = 'https://etsi.us.es/estudios-y-titulaciones'
ETSI_STUDIES_URL = _STUDIES
ETSI_PARS_URL = f'{_STUDIES}/programas-academicos-con-recorrido-sucesivo-pars'

# PARS (Programas Académicos con Recorrido Sucesivo): a grado followed by its qualifying máster.
ETSI_PARS = [
    {
        'area': 'Ingeniería Industrial',
        'degree': ('Grado en Ingeniería de Tecnologías Industriales',
                   f'{_STUDIES}/grados/grado-en-ingenieria-de-tecnologias-industriales-plan-2024'),
        'master': ('Máster Universitario en Ingeniería Industrial',
                   f'{_STUDIES}/masteres/master-universitario-en-ingenieria-industrial-plan-2024'),
    },
    {
        'area': 'Ingeniería de Telecomunicación',
        'degree': ('Grado en Ingeniería de las Tecnologías de Telecomunicación',
                   f'{_STUDIES}/grados/grado-en-ingenieria-de-las-tecnologias-de-telecomunicacion'),
        'master': ('Máster Universitario en Ingeniería de Telecomunicación',
                   f'{_STUDIES}/masteres/master-universitario-en-ingenieria-de-telecomunicacion'),
    },
    {
        'area': 'Ingeniería Aeronáutica',
        'degree': ('Grado en Ingeniería Aeroespacial',
                   f'{_STUDIES}/grados/grado-en-ingenieria-aeroespacial'),
        'master': ('Máster Universitario en Ingeniería Aeronáutica',
                   f'{_STUDIES}/masteres/master-universitario-en-ingenieria-aeronautica'),
    },
    {
        'area': 'Ingeniería de Caminos, Canales y Puertos',
        'degree': ('Grado en Ingeniería Civil',
                   f'{_STUDIES}/grados/grado-en-ingenieria-civil'),
        'master': ('Máster Universitario en Ingeniería de Caminos, Canales y Puertos',
                   f'{_STUDIES}/masteres/master-universitario-en-ingenieria-de-caminos-canales-y-puertos'),
    },
    {
        'area': 'Ingeniería Química',
        'degree': ('Grado en Ingeniería Química',
                   f'{_STUDIES}/grados/grado-en-ingenieria-quimica'),
        'master': ('Máster Universitario en Ingeniería Química',
                   f'{_STUDIES}/masteres/master-universitario-en-ingenieria-quimica'),
    },
]

# Grados outside the PARS (Campus de Excelencia Internacional Andalucía Tech).
ETSI_DEGREES = [
    ('Grado en Ingeniería de Organización Industrial', f'{_STUDIES}/grados/grado-en-ingenieria-de-organizacion-industrial'),
    ('Grado en Ingeniería de la Energía', f'{_STUDIES}/grados/grado-en-ingenieria-de-la-energia'),
    ('Grado en Ingeniería Electrónica, Robótica y Mecatrónica',
     f'{_STUDIES}/grados/grado-en-ingenieria-electronica-robotica-y-mecatronica'),
]

ETSI_MASTERS = [
    ('Máster Universitario en Ingeniería Industrial',
     f'{_STUDIES}/masteres/master-universitario-en-ingenieria-industrial-plan-2024'),
    ('Máster Universitario en Ingeniería de Telecomunicación',
     f'{_STUDIES}/masteres/master-universitario-en-ingenieria-de-telecomunicacion'),
    ('Máster Universitario en Ingeniería Aeronáutica', f'{_STUDIES}/masteres/master-universitario-en-ingenieria-aeronautica'),
    ('Máster Universitario en Ingeniería de Caminos, Canales y Puertos',
     f'{_STUDIES}/masteres/master-universitario-en-ingenieria-de-caminos-canales-y-puertos'),
    ('Máster Universitario en Ingeniería Química', f'{_STUDIES}/masteres/master-universitario-en-ingenieria-quimica'),
    ('Máster Universitario en Diseño Avanzado en Ingeniería Mecánica',
     f'{_STUDIES}/masteres/master-universitario-en-diseno-avanzado-en-ingenieria-mecanica'),
    ('Máster Universitario en Ingeniería en Electrónica, Robótica y Automática',
     f'{_STUDIES}/masteres/master-universitario-en-ingenieria-en-electronica-robotica-y-automatica'),
    ('Máster Universitario en Organización Industrial y Gestión de Empresas',
     f'{_STUDIES}/masteres/master-universitario-en-organizacion-industrial-y-gestion-de-empresas'),
    ('Máster Universitario en Sistemas de Energía Eléctrica',
     f'{_STUDIES}/masteres/master-universitario-en-sistemas-de-energia-electrica'),
    ('Máster Universitario en Sistemas de Energía Térmica',
     f'{_STUDIES}/masteres/master-universitario-en-sistemas-de-energia-termica'),
    ('Máster Universitario en Ingeniería Ambiental', f'{_STUDIES}/masteres/master-universitario-en-ingenieria-ambiental'),
    ("Master's Degree in Operation of Space Systems", f'{_STUDIES}/masteres/masters-degree-operation-space-systems'),
]

ETSI_DOUBLE_MASTERS = [
    ('Doble Máster Universitario en Ingeniería Química e Ingeniería Ambiental',
     f'{_STUDIES}/masteres/doble-master-universitario-en-ingenieria-quimica-e-ingenieria-ambiental'),
    ("Joint Master's Degree in Aeronautic Engineering and Operation of Space Systems",
     f'{_STUDIES}/masteres/joint-masters-degree-aeronautic-engineering-and-operation-space-systems'),
]

ETSI_DOCTORATES = [
    ('Doctorado en Ingeniería Automática, Electrónica y Telecomunicación',
     f'{_STUDIES}/doctorados/doctorado-en-ingenieria-automatica-electronica-y-telecomunicacion'),
    ('Doctorado en Ingeniería Mecánica y de Organización Industrial',
     f'{_STUDIES}/doctorados/doctorado-en-ingenieria-mecanica-y-de-organizacion-industrial'),
    ('Doctorado en Ingeniería Energética, Química y Ambiental',
     f'{_STUDIES}/doctorados/doctorado-en-ingenieria-energetica-quimica-y-ambiental'),
    ('Doctorado en Sistemas de Energía Eléctrica', f'{_STUDIES}/doctorados/doctorado-en-sistemas-de-energia-electrica'),
]
