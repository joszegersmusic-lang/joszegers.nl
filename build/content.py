# Teksten voor joszegers.nl, per taal. Na een wijziging: python3 build/build.py
# Bronnen: defensie.nl (Fanfare 'Bereden Wapens'), philharmonie.nl, conservatoriummaastricht.nl,
# maestropodcast.nl en eerder door Jos goedgekeurde teksten.

SPOTIFY = "https://open.spotify.com/show/6qAP26fsxaBlMo9mdwS8JP"
APPLE = "https://podcasts.apple.com/nl/podcast/maestro-d%C3%A9-podcast-over-dirigeren/id6809125230"
PODIMO = "https://podimo.com/s/higsXTka"
INSTAGRAM = "https://www.instagram.com/demaestropodcast/"
MAESTRO_SITE = "https://www.maestropodcast.nl"
PIXIE = "https://open.spotify.com/artist/0kSqe2dBbt8rg07yfEBnjR"

ARTISTS = [
    "Amsterdam Klezmer Band", "Barry Hay", "Benjamin Herman", "Catalijne", "Danny Vera", "De Maastreechter Staar",
    "Dinand Woesthoff", "Do", "Elske DeWall", "Eric Vloeimans", "Floor Bosman", "Gé Reinders", "Guus Meeuwis",
    "Het Goede Doel", "Jack Poels", "Johan van Iersel", "John Helliwell", "Kraantje Pappie",
    "Lode Smeets", "Maan", "Miss Montreal", "Nederlands Blazers Ensemble", "Piter Wilkens", "Renée van Wegberg", "S10",
    "Syb van der Ploeg", "The Rosenbergs", "Wolfram Schmitt-Leonardy",
]
BANDS = [
    "Jeugdorkest Philharmonie Bocholtz", "Harmonie Noorbeek", "Harmonie Nederweert",
    "Harmonie Nieuwenhagen", "Fanfare SDG Ommen", "Fanfare Akkrum", "Fanfare Eensgezindheid Maasbracht",
]

# Contactadres op de site
CONTACT = "info@joszegers.nl"

LANGS = {}

# ---------------------------------------------------------------- Nederlands
LANGS["nl"] = {
    "path": "/",
    "locale": "nl_NL",
    "job": "Dirigent",
    "title": "Jos Zegers, dirigent",
    "description": "Jos Zegers is dirigent van de Fanfare Bereden Wapens en hoofdvakdocent HaFaBra-directie aan Conservatorium Maastricht. Daarnaast is hij chef-dirigent van het Kerkraads Symfonie Orkest en dirigent van Philharmonie Sittard.",
    "ui": {"skip": "Naar de inhoud", "menu": "Menu", "nav": "Hoofdmenu", "count": "Geen cookies, alleen een anonieme bezoekerstelling.", "dark": "Nachtmodus aan", "light": "Nachtmodus uit",
           "night": "Nacht", "day": "Dag",
           "intro": "Introductie"},
    "sections": [("functies", "Functies"), ("musicalise", "Musicalise"), ("biografie", "Biografie"), ("onderwijs", "Onderwijs"), ("maestro", "Maestro"),
                 ("projecten", "Projecten"), ("samenwerkingen", "Samenwerkingen"), ("contact", "Contact")],
    "lead": "Dirigent van de Fanfare Bereden Wapens en hoofdvakdocent HaFaBra-directie aan Conservatorium Maastricht. Daarnaast chef-dirigent van het Kerkraads Symfonie Orkest en dirigent van Philharmonie Sittard.",
    "hero_alt": "Jos Zegers dirigeert een symfonieorkest.",
    "positions": [
        {"name": "Fanfare Bereden Wapens", "role": "Dirigent sinds oktober 2022",
         "text": [
             "De Fanfare Bereden Wapens is een fanfareorkest: een professioneel militair orkest van de Koninklijke Landmacht, met 22 musici. Het orkest verzorgt de muziek bij militair ceremonieel, van beëdigingen en herdenkingen tot Prinsjesdag. Jos Zegers is er dirigent, met de rang van ritmeester.",
             "Daarnaast geeft het orkest concerten in de regio's rond de landmachtkazernes en speelt het op taptoes in binnen- en buitenland. Het repertoire loopt van marsen en koralen tot jazz, pop en filmmuziek. Op concerten voor veteranen vertelt de fanfare met muziek hun verhaal. Bijzonder zijn de optredens op de fiets, in de traditie van het Korps Wielrijders.",
             "De fanfare ontstond na de bezuinigingen van 1992 en 2012, waarbij de vier fanfares van de landmacht verdwenen: de Kapel van de Limburgse Jagers, de Genie Kapel en de trompetterkorpsen van de cavalerie en de artillerie. Met de 21 musici die overbleven werd de Fanfare Bereden Wapens gevormd, die hun tradities voortzet. Binnen het orkest spelen ook een koperkwintet en een combo.",
         ],
         "photo": "fbw", "alt": "Jos Zegers dirigeert in militair tenue, in zijlicht tegen een donkere achtergrond."},
        {"name": "Conservatorium Maastricht", "role": "Hoofdvakdocent HaFaBra-directie sinds september 2022",
         "text": [
             "Aan Conservatorium Maastricht, onderdeel van Zuyd Hogeschool, leidt Jos Zegers dirigenten op voor harmonie, fanfare en brassband, tot en met het masterniveau. Zijn studenten komen uit Nederland en daarbuiten.",
             "De hoofdvaklessen zijn maatwerk: slagtechniek, partituurstudie en vooral de repetitie zelf. Studenten staan zo vaak mogelijk voor een echt orkest. In klasconcerten dirigeren de masterstudenten het blaasorkest van het conservatorium, onder zijn begeleiding.",
         ],
         "link": ("#onderwijs", "Meer over het onderwijs"),
         "cls": "is-land", "photo": "repetitie", "alt": "Jos Zegers tijdens een repetitie, in T-shirt, met de baton naar het orkest gericht."},
        {"name": "Kerkraads Symfonie Orkest", "role": "Chef-dirigent sinds 2023", "cls": "is-wide",
         "text": [
             "Het Kerkraads Symfonie Orkest is een symfonieorkest uit Kerkrade met bijna zeventig musici: amateurs en professionals die samen op hoog niveau spelen. Het orkest is vaste gast in Parkstad Limburg Theaters.",
             "De nieuwjaars- en carnavalsconcerten zijn er elk jaar uitverkocht. Daarnaast speelt het orkest themaconcerten, zoals een benefietavond voor UNICEF. Als chef-dirigent stelt Jos Zegers de programma's samen: klassiek repertoire naast lichtere muziek, vaak met solisten.",
         ],
         "photo": "kso", "alt": "Applaus na een concert van het Kerkraads Symfonie Orkest. Jos Zegers staat rechts, naast de solist met bloemen.",
         "caption": "Slotapplaus met het Kerkraads Symfonie Orkest"},
        {"name": "Philharmonie Sittard", "role": "Dirigent sinds 2022",
         "text": [
             "Philharmonie Sittard begon in 1887 met twaalf muzikanten. Inmiddels is het een groot harmonieorkest van meer dan 75 musici, dat speelt op het hoogste niveau.",
             "Het orkest is het hart van een muziekvereniging met bijna 250 leden, vier orkesten, een slagwerkensemble en een eigen opleiding voor nieuwe muzikanten. Thuisbasis is het Phillokaal, een voormalige balzaal in Sittard.",
         ],
         "quote": ("Ons zal de vriendschap steeds verbinden,", "de kunst in ons vereerders vinden."),
         "quote_note": "Motto uit de begintijd van het orkest"},
    ],
    "bio": {
        "lead": "Jos Zegers (1983) begon op zijn achtste met hobo. Inmiddels staat hij voor symfonieorkest, militaire fanfare en harmonie, en leidt hij aan Conservatorium Maastricht dirigenten op.",
        "early": [
            "Vanaf 2001 studeerde hij hobo aan Conservatorium Maastricht, naast een studie Business Economics aan de Universiteit Maastricht. In 2006 studeerde hij in Maastricht met onderscheiding af. Daarna ging hij naar het Koninklijk Conservatorium in Den Haag, voor hobo bij Hans Roerade, solohoboïst van het Residentie Orkest, en voor HaFaBra-directie. Die laatste opleiding rondde hij in 2011 cum laude af.",
            "Sinds 2007 dirigeert hij orkesten, en hij werkt geregeld als repetitor. In 2009 haalde hij als jongste deelnemer de halve finale van de internationale dirigentenwedstrijd van het World Music Contest in Kerkrade. In 2015 won hij de internationale dirigentenwedstrijd Con Brio in Innsbruck, opnieuw als jongste deelnemer.",
        ],
        "munich_title": "München, 2016–2022",
        "munich": [
            "Van 2016 tot 2022 was hij chef-dirigent van het Bundespolizeiorchester München, een professioneel orkest van 46 musici. Hij was er niet alleen dirigent, maar ook leidinggevende van het hele orkest.",
            "Het orkest gaf meer dan negentig optredens per seizoen: concerten, ceremonies van de Bundespolizei en benefietconcerten in Beieren.",
            "In die jaren werkte hij ook als gastdirigent, onder meer bij het Polizeiorchester Bayern, het Bundespolizeiorchester Hannover en de Münchener Symphoniker, waar hij in 2019 debuteerde.",
        ],
        "back_title": "Terug in Nederland",
        "back": [
            "In 2022 keerde hij terug naar Nederland. In september begon hij als hoofdvakdocent aan Conservatorium Maastricht, in oktober als dirigent van de Fanfare Bereden Wapens. Datzelfde jaar werd hij dirigent van Philharmonie Sittard, in 2023 volgde het Kerkraads Symfonie Orkest.",
            "Hij is jurylid bij concoursen voor blaasorkesten, in Nederland voor de KNMO en in Duitsland voor de Bayerischer Blasmusikverband.",
        ],
        "facts": [
            ("2006", "Hobo, Conservatorium Maastricht, met onderscheiding"),
            ("2009", "Jongste halvefinalist, dirigentenwedstrijd World Music Contest, Kerkrade"),
            ("2010", "Jongste halvefinalist, Con Brio, Innsbruck"),
            ("2011", "HaFaBra-directie cum laude, Koninklijk Conservatorium Den Haag"),
            ("2015", "Winnaar Con Brio, Innsbruck"),
            ("2016–2022", "Chef-dirigent Bundespolizeiorchester München"),
            ("2019", "Debuut bij de Münchener Symphoniker"),
            ("2022", "Hoofdvakdocent Conservatorium Maastricht, dirigent Fanfare Bereden Wapens en Philharmonie Sittard"),
            ("2023", "Chef-dirigent Kerkraads Symfonie Orkest"),
        ],
        "alt": "Portret van Jos Zegers tegen een donkere achtergrond.",
    },
    "teaching": {
        "lead": "Sinds september 2022 is Jos Zegers hoofdvakdocent HaFaBra-directie aan Conservatorium Maastricht (Zuyd Hogeschool). Eerder bekleedden Jan Cober en Yvan Meylemans die functie.",
        "text": [
            "Hij leidt dirigenten op voor harmonie, fanfare en brassband. In de lessen draait het om slagtechniek, partituurstudie en de repetitie zelf: hoe bereid je een werk voor, wat zeg je tegen een orkest en wat laat je weg. Sinds 2023 vertegenwoordigt hij de vakgroep directie en zit hij in de curriculumcommissie.",
            "Hij pleit voor structureel muziekonderwijs op de basisschool. Daar begint de leerlijn die uiteindelijk naar het conservatorium leidt, en die leerlijn is op veel plekken niet meer vanzelfsprekend.",
        ],
        "coach_title": "Coaching voor dirigenten",
        "coach": "Ook buiten het conservatorium begeleidt hij dirigenten, individueel en afgestemd op hun vraag. Dat kan een amateurdirigent zijn die verder wil, of een professional die aan één onderdeel wil werken: slagtechniek, de voorbereiding van een partituur of de opbouw van een repetitie.",
        "coach_link": "Vraag een kennismakingsgesprek aan",
    },
    "maestro": {
        "lead": "Maestro is een podcast over dirigeren, die Jos Zegers maakt met dirigent Sander Teepen.",
        "text": [
            "In elke aflevering praten ze met elkaar of met een gast over het vak: hoe je een repetitie opbouwt, hoe je een programma samenstelt, wat een concours van een orkest vraagt en wat amateurs en beroepsmusici van elkaar kunnen leren.",
            "Het eerste seizoen begon in februari 2026, het tweede in september. Onderwerpen waren onder meer de vraag hoe je dirigent wordt, het World Music Contest in Kerkrade en de Nationale Taptoe. Gasten waren onder anderen Dominic Seldis, Johan de Meij, Ab Nieuwdorp en Louis Buskens.",
        ],
        "invite": "Luister de afleveringen terug en volg Maestro, dan mis je geen nieuwe aflevering.",
        "links": [
            ("Spotify", "Luisteren en volgen", SPOTIFY),
            ("Apple Podcasts", "Luisteren en abonneren", APPLE),
            ("Podimo", "Luisteren", PODIMO),
            ("Instagram", "Volgen", INSTAGRAM),
            ("maestropodcast.nl", "Alle afleveringen", MAESTRO_SITE),
        ],
    },
    "musicalise": {
        "lead": "Musicalise is een app om muziektheorie, gehoor, ritme en muziekgeschiedenis te oefenen. Jos Zegers heeft de app bedacht en ontwikkelt hem zelf.",
        "what": "Er zijn leerlijnen voor klassiek, jazz en pop, van de eerste muziekles tot het conservatorium. Je oefent op je eigen niveau en hoort meteen wat je leest. Een stemapparaat, metronoom en intonatietrainer zitten erbij. Voor kinderen vanaf zeven jaar is er een eigen deel, Junior.",
        "why": "De aanleiding ligt in de repetitie en de les. Wie begrijpt hoe muziek in elkaar zit, speelt vrijer, maar in een repetitie is daar te weinig tijd voor en een theorieboek gaat thuis zelden open. De app werkt met korte oefeningen, tien minuten per dag.",
        "when": "Vanaf 1 januari 2027 in de App Store en op Google Play, gratis te downloaden en te proberen.",
        "button": "Naar Musicalise.nl",
        "alts": ["Musicalise op de telefoon: het startscherm met de les van vandaag.", "Musicalise op de telefoon: het leerpad met de stappen van een niveau.", "Musicalise Junior op de telefoon: een reis langs eilanden voor kinderen."],
    },
    "projects": [
        {"name": "Pixie Dust", "meta": "Elektronische muziek",
         "text": "Onder de naam Pixie Dust produceert hij jazz-hop: instrumentale muziek met jazzharmonieën op hiphopritmes. De nummers zijn samen meer dan vijftig miljoen keer gestreamd. Live trad hij onder meer op tijdens het WMC 2022 in Kerkrade.",
         "link": (PIXIE, "Pixie Dust op Spotify"),
         "photo": "pixie", "alt": "Jos Zegers achter keyboard en computer in de studio, met een trompettist op de achtergrond."},
        {"name": "Mit d'r kop in de wolke", "meta": "Musical, 2026",
         "text": "Muzikale leiding van de dialectmusical rond de liedjes van de Kerkraadse band Ummer d'r Neaver, met een live orkest van twaalf musici. Vier voorstellingen in Theater Kerkrade, juni 2026."},
    ],
    "together": {
        "artists_title": "Solisten en artiesten",
        "artists_note": "Onder meer bij Vrienden van Amstel Live in Ahoy (2023).",
        "artists": ARTISTS + ["Thomas Acda en Paul de Munnik"],
        "bands_title": "Harmonie en fanfare",
        "bands": BANDS,
        "alt": "Jos Zegers op het podium, naast een saxofonist.",
    },
    "contact": {
        "lead": "Voor concerten, gastdirecties, coaching en jurywerk. Kies hieronder waar je vraag over gaat; je mailprogramma opent dan met het juiste onderwerp.",
        "options": [
            ("Concert of gastdirectie", "Aanvraag concert of gastdirectie"),
            ("Coaching", "Aanvraag coaching"),
            ("Jurywerk", "Aanvraag jurywerk"),
            ("Iets anders", "Vraag via joszegers.nl"),
        ],
        "alt": "Zwart-witfoto van Jos Zegers en profil, de baton geheven.",
    },
}

# ---------------------------------------------------------------- English
LANGS["en"] = {
    "path": "/en/",
    "locale": "en_GB",
    "job": "Conductor",
    "title": "Jos Zegers, conductor",
    "description": "Jos Zegers is conductor of the Fanfare Bereden Wapens of the Royal Netherlands Army and professor of wind band conducting at Conservatorium Maastricht. He is also chief conductor of the Kerkraads Symfonie Orkest and conductor of Philharmonie Sittard.",
    "ui": {"skip": "Skip to content", "menu": "Menu", "nav": "Main menu", "count": "No cookies, only an anonymous visitor count.", "dark": "Night mode on", "light": "Night mode off",
           "night": "Night", "day": "Day",
           "intro": "Introduction"},
    "sections": [("positions", "Positions"), ("musicalise", "Musicalise"), ("biography", "Biography"), ("teaching", "Teaching"), ("maestro", "Maestro"),
                 ("projects", "Projects"), ("collaborations", "Collaborations"), ("contact", "Contact")],
    "lead": "Conductor of the Fanfare Bereden Wapens and professor of wind band conducting at Conservatorium Maastricht. Also chief conductor of the Kerkraads Symfonie Orkest and conductor of Philharmonie Sittard.",
    "hero_alt": "Jos Zegers conducting a symphony orchestra.",
    "positions": [
        {"name": "Fanfare Bereden Wapens", "role": "Conductor since October 2022",
         "text": [
             "The Fanfare Bereden Wapens is a fanfare band: a professional military band of the Royal Netherlands Army, with 22 musicians. It provides the music for military ceremonies, from swearing-in ceremonies and commemorations to Prinsjesdag, the state opening of the Dutch parliament. Jos Zegers conducts the band with the rank of ritmeester (captain).",
             "The band also gives concerts in the regions around army barracks and plays at military tattoos in the Netherlands and abroad. Its repertoire ranges from marches and chorales to jazz, pop and film music. At concerts for veterans, the band tells their story in music. It also performs on bicycles, in the tradition of the Korps Wielrijders, the army's former cyclist corps.",
             "The band was formed after the budget cuts of 1992 and 2012, which ended the army's four fanfare bands: the band of the Limburgse Jagers, the Engineers' band and the trumpet corps of the cavalry and the artillery. The 21 musicians who remained formed the Fanfare Bereden Wapens, which carries on their traditions. Within the band, a brass quintet and a combo also perform.",
         ],
         "photo": "fbw", "alt": "Jos Zegers conducting in military uniform, side-lit against a dark background."},
        {"name": "Conservatorium Maastricht", "role": "Wind Band Conducting Professor since September 2022",
         "text": [
             "At Conservatorium Maastricht, part of Zuyd University of Applied Sciences, Jos Zegers trains conductors for wind orchestra, fanfare band and brass band, up to master's level. His students come from the Netherlands and abroad.",
             "Principal study lessons are tailored to each student: baton technique, score study and above all the rehearsal itself. Students stand in front of a real orchestra as often as possible. In class concerts, the master's students conduct the conservatoire's wind orchestra under his supervision.",
         ],
         "link": ("#teaching", "More about teaching"),
         "cls": "is-land", "photo": "repetitie", "alt": "Jos Zegers in rehearsal, wearing a T-shirt, pointing the baton towards the orchestra."},
        {"name": "Kerkraads Symfonie Orkest", "role": "Chief conductor since 2023", "cls": "is-wide",
         "text": [
             "The Kerkraads Symfonie Orkest is a symphony orchestra from Kerkrade with nearly seventy musicians: amateurs and professionals playing together at a high level. The orchestra is a regular guest at Parkstad Limburg Theaters.",
             "Its New Year and carnival concerts sell out every year. The orchestra also gives themed concerts, such as a benefit evening for UNICEF. As chief conductor, Jos Zegers puts the programmes together: classical repertoire alongside lighter music, often with soloists.",
         ],
         "photo": "kso", "alt": "Applause after a concert by the Kerkraads Symfonie Orkest. Jos Zegers stands on the right, next to the soloist holding flowers.",
         "caption": "Final applause with the Kerkraads Symfonie Orkest"},
        {"name": "Philharmonie Sittard", "role": "Conductor since 2022",
         "text": [
             "Philharmonie Sittard started in 1887 with twelve musicians. Today it is a large wind orchestra of more than 75 musicians, playing at the highest level.",
             "The orchestra is the heart of a music society with nearly 250 members, four orchestras, a percussion ensemble and its own training programme for new players. Its home is the Phillokaal, a former ballroom in Sittard.",
         ],
         "quote": ("Ons zal de vriendschap steeds verbinden,", "de kunst in ons vereerders vinden."),
         "quote_note": "The orchestra's motto from its early days: “Friendship will always unite us, and art will find admirers in us.”"},
    ],
    "bio": {
        "lead": "Jos Zegers (born 1983) took up the oboe at the age of eight. Today he conducts a symphony orchestra, a military fanfare band and a wind orchestra, and trains conductors at Conservatorium Maastricht.",
        "early": [
            "From 2001 he studied oboe at Conservatorium Maastricht alongside a degree in Business Economics at Maastricht University, graduating from the conservatoire with honours in 2006. He then went to the Royal Conservatoire in The Hague to study oboe with Hans Roerade, principal oboe of the Residentie Orkest, and wind band conducting. He completed his conducting studies cum laude in 2011.",
            "He has been conducting since 2007 and also works regularly as a rehearsal coach. In 2009, as the youngest participant, he reached the semi-finals of the international conducting competition at the World Music Contest in Kerkrade. In 2015 he won the international conducting competition Con Brio in Innsbruck, again as the youngest participant.",
        ],
        "munich_title": "Munich, 2016–2022",
        "munich": [
            "From 2016 to 2022 he was chief conductor of the Bundespolizeiorchester München, a professional orchestra of 46 musicians. Besides conducting, he was in charge of the orchestra as a whole.",
            "The orchestra gave more than ninety performances a season: concerts, ceremonies of the German Federal Police and charity concerts in Bavaria.",
            "During those years he also worked as a guest conductor, with the Polizeiorchester Bayern, the Bundespolizeiorchester Hannover and the Münchener Symphoniker, with whom he made his debut in 2019, among others.",
        ],
        "back_title": "Back in the Netherlands",
        "back": [
            "He returned to the Netherlands in 2022. In September he started as professor of wind band conducting at Conservatorium Maastricht, and in October as conductor of the Fanfare Bereden Wapens. The same year he became conductor of Philharmonie Sittard, followed in 2023 by the Kerkraads Symfonie Orkest.",
            "He adjudicates at wind band competitions, for the KNMO in the Netherlands and the Bayerischer Blasmusikverband in Germany.",
        ],
        "facts": [
            ("2006", "Oboe, Conservatorium Maastricht, with honours"),
            ("2009", "Youngest semi-finalist, conducting competition, World Music Contest, Kerkrade"),
            ("2010", "Youngest semi-finalist, Con Brio, Innsbruck"),
            ("2011", "Wind band conducting, cum laude, Royal Conservatoire The Hague"),
            ("2015", "Winner, Con Brio, Innsbruck"),
            ("2016–2022", "Chief conductor, Bundespolizeiorchester München"),
            ("2019", "Debut with the Münchener Symphoniker"),
            ("2022", "Professor, Conservatorium Maastricht; conductor of the Fanfare Bereden Wapens and Philharmonie Sittard"),
            ("2023", "Chief conductor, Kerkraads Symfonie Orkest"),
        ],
        "alt": "Portrait of Jos Zegers against a dark background.",
    },
    "teaching": {
        "lead": "Since September 2022 Jos Zegers has been professor of wind band conducting at Conservatorium Maastricht (Zuyd University of Applied Sciences), a post previously held by Jan Cober and Yvan Meylemans.",
        "text": [
            "He trains conductors for wind orchestra, fanfare band and brass band. Lessons focus on baton technique, score study and the rehearsal itself: how to prepare a work, what to tell an orchestra and what to leave out. Since 2023 he has represented the conducting department and sat on the curriculum committee.",
            "He argues for structural music education in primary schools. That is where the path towards the conservatoire begins, and in many places that path can no longer be taken for granted.",
        ],
        "coach_title": "Coaching for conductors",
        "coach": "He also coaches conductors outside the conservatoire, one to one and tailored to their questions. That might be an amateur conductor who wants to develop further, or a professional working on one specific area: baton technique, score preparation or the structure of a rehearsal.",
        "coach_link": "Request an introductory meeting",
    },
    "maestro": {
        "lead": "Maestro is a Dutch-language podcast about conducting, made by Jos Zegers and conductor Sander Teepen.",
        "text": [
            "In each episode they talk with each other or with a guest about the craft: how to build a rehearsal, how to put a programme together, what a competition asks of an orchestra and what amateur and professional musicians can learn from each other.",
            "The first season started in February 2026, the second in September. Topics have included how to become a conductor, the World Music Contest in Kerkrade and the Nationale Taptoe. Guests have included Dominic Seldis, Johan de Meij, Ab Nieuwdorp and Louis Buskens.",
        ],
        "invite": "Listen to past episodes and follow Maestro so you don't miss a new one.",
        "links": [
            ("Spotify", "Listen and follow", SPOTIFY),
            ("Apple Podcasts", "Listen and subscribe", APPLE),
            ("Podimo", "Listen", PODIMO),
            ("Instagram", "Follow", INSTAGRAM),
            ("maestropodcast.nl", "All episodes", MAESTRO_SITE),
        ],
    },
    "musicalise": {
        "lead": "Musicalise is a Dutch-language app for practising music theory, ear training, rhythm and music history. Jos Zegers devised it and develops it himself.",
        "what": "There are learning paths for classical music, jazz and pop, from the first music lesson to conservatoire level. You practise at your own level and hear straight away what you read. A tuner, metronome and intonation trainer are included. Children aged seven and over have a section of their own, Junior.",
        "why": "The idea came from rehearsals and lessons. Musicians who understand how music is put together play more freely, but a rehearsal leaves too little time for that and a theory book rarely gets opened at home. The app works with short exercises, ten minutes a day.",
        "when": "Available from 1 January 2027 in the App Store and on Google Play, free to download and try.",
        "button": "Go to Musicalise.nl",
        "alts": ["Musicalise on a phone: the start screen with today's lesson.", "Musicalise on a phone: the learning path with the steps of one level.", "Musicalise Junior on a phone: a journey past islands for children."],
    },
    "projects": [
        {"name": "Pixie Dust", "meta": "Electronic music",
         "text": "Under the name Pixie Dust he produces jazz-hop: instrumental music with jazz harmonies over hip-hop beats. His tracks have been streamed more than fifty million times. He has performed live at, among others, WMC 2022 in Kerkrade.",
         "link": (PIXIE, "Pixie Dust on Spotify"),
         "photo": "pixie", "alt": "Jos Zegers at the keyboard and computer in the studio, with a trumpeter in the background."},
        {"name": "Mit d'r kop in de wolke", "meta": "Musical, 2026",
         "text": "Musical director of the dialect musical built around the songs of the Kerkrade band Ummer d'r Neaver, with a live orchestra of twelve musicians. Four performances at Theater Kerkrade, June 2026."},
    ],
    "together": {
        "artists_title": "Soloists and artists",
        "artists_note": "Including at Vrienden van Amstel Live, Ahoy Rotterdam (2023).",
        "artists": ARTISTS + ["Thomas Acda and Paul de Munnik"],
        "bands_title": "Wind and fanfare bands",
        "bands": BANDS,
        "alt": "Jos Zegers on stage, next to a saxophonist.",
    },
    "contact": {
        "lead": "For concerts, guest conducting, coaching and adjudication. Choose what your question is about; your email program opens with the right subject.",
        "options": [
            ("Concert or guest conducting", "Request: concert or guest conducting"),
            ("Coaching", "Request: coaching"),
            ("Adjudication", "Request: adjudication"),
            ("Something else", "Question via joszegers.nl"),
        ],
        "alt": "Black-and-white photo of Jos Zegers in profile, baton raised.",
    },
}

# ---------------------------------------------------------------- Deutsch
LANGS["de"] = {
    "path": "/de/",
    "locale": "de_DE",
    "job": "Dirigent",
    "title": "Jos Zegers, Dirigent",
    "description": "Jos Zegers ist Dirigent der Fanfare Bereden Wapens des Königlich Niederländischen Heeres und Hauptfachlehrer für Blasorchesterdirigieren am Conservatorium Maastricht. Außerdem ist er Chefdirigent des Kerkraads Symfonie Orkest und Dirigent der Philharmonie Sittard.",
    "ui": {"skip": "Zum Inhalt", "menu": "Menü", "nav": "Hauptmenü", "count": "Keine Cookies, nur eine anonyme Besucherzählung.", "dark": "Nachtmodus an", "light": "Nachtmodus aus",
           "night": "Nacht", "day": "Tag",
           "intro": "Einleitung"},
    "sections": [("positionen", "Positionen"), ("musicalise", "Musicalise"), ("biografie", "Biografie"), ("unterricht", "Unterricht"), ("maestro", "Maestro"),
                 ("projekte", "Projekte"), ("zusammenarbeit", "Zusammenarbeit"), ("kontakt", "Kontakt")],
    "lead": "Dirigent der Fanfare Bereden Wapens und Hauptfachlehrer für Blasorchesterdirigieren am Conservatorium Maastricht. Außerdem Chefdirigent des Kerkraads Symfonie Orkest und Dirigent der Philharmonie Sittard.",
    "hero_alt": "Jos Zegers dirigiert ein Sinfonieorchester.",
    "positions": [
        {"name": "Fanfare Bereden Wapens", "role": "Dirigent seit Oktober 2022",
         "text": [
             "Die Fanfare Bereden Wapens ist ein Fanfareorchester: ein professionelles Militärorchester des Königlich Niederländischen Heeres mit 22 Musikerinnen und Musikern. Es gestaltet die Musik bei militärischen Zeremonien, von Vereidigungen und Gedenkfeiern bis zum Prinsjesdag, der Eröffnung des niederländischen Parlamentsjahres. Jos Zegers leitet das Orchester im Rang eines Rittmeisters.",
             "Außerdem gibt das Orchester Konzerte in den Regionen rund um die Kasernen des Heeres und spielt bei Tattoos im In- und Ausland. Das Repertoire reicht von Märschen und Chorälen bis zu Jazz, Pop und Filmmusik. Bei Konzerten für Veteranen erzählt die Fanfare deren Geschichte mit Musik. Besonders sind die Auftritte auf dem Fahrrad, in der Tradition des früheren Radfahrerkorps (Korps Wielrijders).",
             "Die Fanfare entstand nach den Sparrunden von 1992 und 2012, mit denen die vier Fanfaren des Heeres aufgelöst wurden: die Kapelle der Limburgse Jagers, die Pionierkapelle und die Trompeterkorps der Kavallerie und der Artillerie. Aus den 21 verbliebenen Musikern wurde die Fanfare Bereden Wapens gebildet, die deren Traditionen fortführt. Innerhalb des Orchesters spielen auch ein Blechbläserquintett und eine Combo.",
         ],
         "photo": "fbw", "alt": "Jos Zegers dirigiert in Uniform, im Seitenlicht vor dunklem Hintergrund."},
        {"name": "Conservatorium Maastricht", "role": "Hauptfachlehrer für Blasorchesterdirigieren seit September 2022",
         "text": [
             "Am Conservatorium Maastricht, Teil der Zuyd Hogeschool, bildet Jos Zegers Dirigentinnen und Dirigenten für Blasorchester, Fanfare und Brass Band aus, bis zum Masterniveau. Seine Studierenden kommen aus den Niederlanden und dem Ausland.",
             "Der Hauptfachunterricht ist individuell: Schlagtechnik, Partiturstudium und vor allem die Probe selbst. Die Studierenden stehen so oft wie möglich vor einem echten Orchester. In Klassenkonzerten dirigieren die Masterstudierenden das Blasorchester des Konservatoriums unter seiner Anleitung.",
         ],
         "link": ("#unterricht", "Mehr zum Unterricht"),
         "cls": "is-land", "photo": "repetitie", "alt": "Jos Zegers bei einer Probe, im T-Shirt, den Taktstock zum Orchester gerichtet."},
        {"name": "Kerkraads Symfonie Orkest", "role": "Chefdirigent seit 2023", "cls": "is-wide",
         "text": [
             "Das Kerkraads Symfonie Orkest ist ein Sinfonieorchester aus Kerkrade mit knapp siebzig Musikerinnen und Musikern: Amateure und Profis, die gemeinsam auf hohem Niveau spielen. Das Orchester ist regelmäßig zu Gast in den Parkstad Limburg Theaters.",
             "Die Neujahrs- und Karnevalskonzerte sind dort jedes Jahr ausverkauft. Daneben spielt das Orchester Themenkonzerte, etwa einen Benefizabend für UNICEF. Als Chefdirigent stellt Jos Zegers die Programme zusammen: klassisches Repertoire neben leichterer Musik, oft mit Solisten.",
         ],
         "photo": "kso", "alt": "Applaus nach einem Konzert des Kerkraads Symfonie Orkest. Jos Zegers steht rechts neben der Solistin mit Blumen.",
         "caption": "Schlussapplaus mit dem Kerkraads Symfonie Orkest"},
        {"name": "Philharmonie Sittard", "role": "Dirigent seit 2022",
         "text": [
             "Die Philharmonie Sittard begann 1887 mit zwölf Musikern. Heute ist sie ein großes Blasorchester mit mehr als 75 Musikerinnen und Musikern, das auf höchstem Niveau spielt.",
             "Das Orchester ist das Herz eines Musikvereins mit fast 250 Mitgliedern, vier Orchestern, einem Schlagzeugensemble und einer eigenen Ausbildung für neue Musiker. Zuhause ist das Phillokaal, ein ehemaliger Ballsaal in Sittard.",
         ],
         "quote": ("Ons zal de vriendschap steeds verbinden,", "de kunst in ons vereerders vinden."),
         "quote_note": "Motto aus der Anfangszeit des Orchesters: „Die Freundschaft wird uns stets verbinden, die Kunst in uns Verehrer finden.“"},
    ],
    "bio": {
        "lead": "Jos Zegers (geb. 1983) begann mit acht Jahren Oboe zu spielen. Heute dirigiert er ein Sinfonieorchester, eine Militärfanfare und ein Blasorchester und bildet am Conservatorium Maastricht Dirigentinnen und Dirigenten aus.",
        "early": [
            "Ab 2001 studierte er Oboe am Conservatorium Maastricht, parallel zu einem Studium der Business Economics an der Universität Maastricht. 2006 schloss er in Maastricht mit Auszeichnung ab. Danach ging er an das Königliche Konservatorium Den Haag, wo er Oboe bei Hans Roerade, Solooboist des Residentie Orkest, und Blasorchesterdirigieren studierte. Das Dirigierstudium schloss er 2011 mit Auszeichnung (cum laude) ab.",
            "Seit 2007 dirigiert er Orchester und arbeitet regelmäßig als Probenleiter. 2009 erreichte er als jüngster Teilnehmer das Halbfinale des internationalen Dirigierwettbewerbs beim World Music Contest in Kerkrade. 2015 gewann er den internationalen Dirigierwettbewerb Con Brio in Innsbruck, erneut als jüngster Teilnehmer.",
        ],
        "munich_title": "München, 2016–2022",
        "munich": [
            "Von 2016 bis 2022 war er Chefdirigent des Bundespolizeiorchesters München, eines professionellen Orchesters mit 46 Musikerinnen und Musikern. Neben der künstlerischen Leitung war er für das Orchester als Ganzes verantwortlich.",
            "Das Orchester gab mehr als neunzig Auftritte pro Saison: Konzerte, Zeremonien der Bundespolizei und Benefizkonzerte in Bayern.",
            "In diesen Jahren war er auch als Gastdirigent tätig, unter anderem beim Polizeiorchester Bayern, beim Bundespolizeiorchester Hannover und bei den Münchener Symphonikern, wo er 2019 debütierte.",
        ],
        "back_title": "Zurück in den Niederlanden",
        "back": [
            "2022 kehrte er in die Niederlande zurück. Im September begann er als Hauptfachlehrer am Conservatorium Maastricht, im Oktober als Dirigent der Fanfare Bereden Wapens. Im selben Jahr übernahm er die Philharmonie Sittard, 2023 folgte das Kerkraads Symfonie Orkest.",
            "Er ist Juror bei Blasorchesterwettbewerben, in den Niederlanden für die KNMO und in Deutschland für den Bayerischen Blasmusikverband.",
        ],
        "facts": [
            ("2006", "Oboe, Conservatorium Maastricht, mit Auszeichnung"),
            ("2009", "Jüngster Halbfinalist, Dirigierwettbewerb World Music Contest, Kerkrade"),
            ("2010", "Jüngster Halbfinalist, Con Brio, Innsbruck"),
            ("2011", "Blasorchesterdirigieren mit Auszeichnung, Königliches Konservatorium Den Haag"),
            ("2015", "Sieger Con Brio, Innsbruck"),
            ("2016–2022", "Chefdirigent Bundespolizeiorchester München"),
            ("2019", "Debüt bei den Münchener Symphonikern"),
            ("2022", "Hauptfachlehrer Conservatorium Maastricht; Dirigent der Fanfare Bereden Wapens und der Philharmonie Sittard"),
            ("2023", "Chefdirigent Kerkraads Symfonie Orkest"),
        ],
        "alt": "Porträt von Jos Zegers vor dunklem Hintergrund.",
    },
    "teaching": {
        "lead": "Seit September 2022 ist Jos Zegers Hauptfachlehrer für Blasorchesterdirigieren am Conservatorium Maastricht (Zuyd Hogeschool). Vor ihm hatten Jan Cober und Yvan Meylemans diese Stelle inne.",
        "text": [
            "Er bildet Dirigentinnen und Dirigenten für Blasorchester, Fanfare und Brass Band aus. Im Unterricht geht es um Schlagtechnik, Partiturstudium und die Probe selbst: Wie bereitet man ein Werk vor, was sagt man einem Orchester und was lässt man weg? Seit 2023 vertritt er die Fachgruppe Dirigieren und gehört dem Curriculumausschuss an.",
            "Er setzt sich für festen Musikunterricht an Grundschulen ein. Dort beginnt der Weg, der am Ende zum Konservatorium führt, und dieser Weg ist vielerorts nicht mehr selbstverständlich.",
        ],
        "coach_title": "Coaching für Dirigenten",
        "coach": "Auch außerhalb des Konservatoriums begleitet er Dirigentinnen und Dirigenten, einzeln und abgestimmt auf ihre Fragen. Das kann ein Amateurdirigent sein, der weiterkommen möchte, oder ein Profi, der an einem bestimmten Punkt arbeiten will: Schlagtechnik, Partiturvorbereitung oder der Aufbau einer Probe.",
        "coach_link": "Kennenlerngespräch anfragen",
    },
    "maestro": {
        "lead": "Maestro ist ein niederländischsprachiger Podcast über das Dirigieren, den Jos Zegers mit dem Dirigenten Sander Teepen macht.",
        "text": [
            "In jeder Folge sprechen die beiden miteinander oder mit einem Gast über das Handwerk: wie man eine Probe aufbaut, wie man ein Programm zusammenstellt, was ein Wettbewerb von einem Orchester verlangt und was Amateure und Berufsmusiker voneinander lernen können.",
            "Die erste Staffel begann im Februar 2026, die zweite im September. Themen waren unter anderem der Weg zum Dirigentenberuf, der World Music Contest in Kerkrade und die Nationale Taptoe. Zu Gast waren unter anderem Dominic Seldis, Johan de Meij, Ab Nieuwdorp und Louis Buskens.",
        ],
        "invite": "Hören Sie die bisherigen Folgen und folgen Sie Maestro, damit Sie keine neue Folge verpassen.",
        "links": [
            ("Spotify", "Hören und folgen", SPOTIFY),
            ("Apple Podcasts", "Hören und abonnieren", APPLE),
            ("Podimo", "Hören", PODIMO),
            ("Instagram", "Folgen", INSTAGRAM),
            ("maestropodcast.nl", "Alle Folgen", MAESTRO_SITE),
        ],
    },
    "musicalise": {
        "lead": "Musicalise ist eine niederländischsprachige App zum Üben von Musiktheorie, Gehör, Rhythmus und Musikgeschichte. Jos Zegers hat sie entworfen und entwickelt sie selbst.",
        "what": "Es gibt Lernwege für Klassik, Jazz und Pop, von der ersten Musikstunde bis zur Musikhochschule. Man übt auf dem eigenen Niveau und hört sofort, was man liest. Stimmgerät, Metronom und Intonationstrainer sind dabei. Für Kinder ab sieben Jahren gibt es einen eigenen Bereich, Junior.",
        "why": "Der Anlass liegt in der Probe und im Unterricht. Wer versteht, wie Musik aufgebaut ist, spielt freier. In einer Probe fehlt dafür aber die Zeit, und ein Theoriebuch wird zu Hause selten aufgeschlagen. Die App arbeitet mit kurzen Übungen, zehn Minuten am Tag.",
        "when": "Ab 1. Januar 2027 im App Store und bei Google Play, kostenlos zum Herunterladen und Ausprobieren.",
        "button": "Zu Musicalise.nl",
        "alts": ["Musicalise auf dem Smartphone: der Startbildschirm mit der Lektion von heute.", "Musicalise auf dem Smartphone: der Lernweg mit den Schritten eines Niveaus.", "Musicalise Junior auf dem Smartphone: eine Reise zu Inseln für Kinder."],
    },
    "projects": [
        {"name": "Pixie Dust", "meta": "Elektronische Musik",
         "text": "Unter dem Namen Pixie Dust produziert er Jazz-Hop: instrumentale Musik mit Jazzharmonien über Hip-Hop-Beats. Seine Tracks wurden zusammen mehr als fünfzig Millionen Mal gestreamt. Live trat er unter anderem beim WMC 2022 in Kerkrade auf.",
         "link": (PIXIE, "Pixie Dust auf Spotify"),
         "photo": "pixie", "alt": "Jos Zegers an Keyboard und Computer im Studio, im Hintergrund ein Trompeter."},
        {"name": "Mit d'r kop in de wolke", "meta": "Musical, 2026",
         "text": "Musikalische Leitung des Mundartmusicals rund um die Lieder der Kerkrader Band Ummer d'r Neaver, mit einem Live-Orchester aus zwölf Musikern. Vier Vorstellungen im Theater Kerkrade, Juni 2026."},
    ],
    "together": {
        "artists_title": "Solisten und Künstler",
        "artists_note": "Unter anderem bei Vrienden van Amstel Live in Ahoy Rotterdam (2023).",
        "artists": ARTISTS + ["Thomas Acda und Paul de Munnik"],
        "bands_title": "Blasorchester und Fanfaren",
        "bands": BANDS,
        "alt": "Jos Zegers auf der Bühne, neben einem Saxofonisten.",
    },
    "contact": {
        "lead": "Für Konzerte, Gastdirigate, Coaching und Jurytätigkeit. Wählen Sie, worum es geht; Ihr E-Mail-Programm öffnet sich mit dem passenden Betreff.",
        "options": [
            ("Konzert oder Gastdirigat", "Anfrage: Konzert oder Gastdirigat"),
            ("Coaching", "Anfrage: Coaching"),
            ("Jurytätigkeit", "Anfrage: Jurytätigkeit"),
            ("Etwas anderes", "Frage über joszegers.nl"),
        ],
        "alt": "Schwarzweißfoto von Jos Zegers im Profil, den Taktstock erhoben.",
    },
}
