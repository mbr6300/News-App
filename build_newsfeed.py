#!/usr/bin/env python3
"""Build complete newsfeed index.html by combining partial HTML with complete JS article data."""

# Read the partial HTML up to (but not including) the ARTICLES const
with open('/home/user/workspace/newsfeed/index.partial.617340.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find where ARTICLES starts (we truncate there and replace with complete data)
articles_start = content.find('\n/* ── ARTICLE DATA ── */')
html_before_articles = content[:articles_start]

# The complete article data JS
articles_js = r"""
/* ── ARTICLE DATA ── */
const ARTICLES = {

"iran-chronik": {
  title: "Iran-Krieg Tag 19: Larijani tot, Hormus blockiert, 17 Schiffe angegriffen",
  source: "CNN / Watson.ch / Britannica",
  bias: "Mitte-links / Links-liberal",
  biasClass: "centerleft",
  date: "28. Feb – 18. März 2026",
  img: "https://images.unsplash.com/photo-1580752300992-559f8e0734e0?w=900&q=80&auto=format&fit=crop",
  summary: "Seit dem 28. Februar 2026 führen USA und Israel die «Operation Epic Fury» und «Roaring Lion» gegen den Iran durch. In den ersten 12 Stunden wurden rund 900 Angriffe durchgeführt, Khamenei getötet, sein Sohn Mojtaba als Nachfolger eingesetzt. Stand 18. März: 17 Handelsschiffe um die Hormus-Strasse angegriffen, IRGC blockiert die strategisch wichtige Meerenge. Iranische Raketenangriffe auf israelisches Territorium sind um −90% zurückgegangen im Vergleich zu Woche 1. Israel führt seit dem 3. März eine Bodeninvasion im Libanon durch (900+ Tote, 1 Mio. Vertriebene). 6 US-Soldaten starben bei einem Flugzeugabsturz im Irak. Am 8. März: Schulangriff nahe Bandar Abbas, 168 Kinder getötet. Am 16. März: NATO verweigert Hormus-Militäreinsatz. Am 17. März: Larijani und Basij-Chef Soleimani durch israelische Luftangriffe getötet.",
  criteria: {
    relevanz: 5, relevanzText: "Höchste geopolitische Relevanz: Direkter Einfluss auf Ölpreise, globale Lieferketten, Schweizer Neutralität, US-Innenpolitik. Tangiert nahezu alle Lebensbereiche global.",
    quelltransparenz: 4, quelltransparenzText: "CNN und Watson.ch verlinken Primärberichte, Britannica liefert kontextualisierte Chronologie. ISW als militärische Quelle ist US-strategisch eingebettet, was Transparenzabzug bedeutet.",
    faktenbasis: 4, faktenbasisText: "Zahlen (168 Kinder, 17 Schiffe, 6 US-Soldaten) werden von mehreren unabhängigen Quellen bestätigt. Einzelne Angaben (z.B. exakte Todesopferzahlen Iran) schwer verifizierbar, da keine unabhängige Presse im Land.",
    einordnung: 4, einordnungText: "Gute Chronologie-Struktur. Fehlt: Systematische Einordnung der Kriegsziele, Exit-Strategie, Völkerrechtslage. CNN und Watson beleuchten US-Versagen stärker als Erfolge.",
    interessenkonflikte: 3, interessenkonfliktText: "CNN und MSNBC sind US-Medien mit kommerziellen Interessen. Watson.ch hat klare redaktionelle Links-Ausrichtung. Britannica als Enzyklopädie ist am neutralsten, aber US-amerikanisch geprägt."
  },
  biasTitle: "Medienlandschaft Iran-Krieg",
  biasAnalysis: "CNN (Mitte-links) betont humanitäre Kosten, Verfassungsfragen (War Powers Act) und diplomatisches Versagen. Watson.ch (Links-liberal) fokussiert auf Schweizer Perspektive und systemische Kritik. Beide Quellen tendieren dazu, Misserfolge stärker zu gewichten als militärische Erfolge. Konservative Medien (Fox News, ISW) würden die Darstellung deutlich anders akzentuieren: mehr Betonung militärischer Ziele, weniger humanitäre Kosten.",
  links: [
    {label: "CNN Live-Ticker", url: "https://www.cnn.com/world/live-news/iran-war-us-israel-trump-03-15-26"},
    {label: "Watson.ch Liveticker", url: "https://www.watson.ch/international/liveticker/455779172-krieg-in-nahost-iran-bestaetigt-tod-von-laridschani"},
    {label: "Britannica Chronologie", url: "https://www.britannica.com/event/2026-Iran-Conflict"}
  ]
},

"sprache-krieg": {
  title: "«Kollateralschaden» — wie Sprache den Krieg verschleiert",
  source: "Watson.ch",
  bias: "Links-liberal",
  biasClass: "left",
  date: "16. März 2026",
  img: "https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=900&q=80&auto=format&fit=crop",
  summary: "Watson.ch analysiert, wie Kriegseuphemismen in Talkshows, Nachrichtensendungen und Social Media die Wahrnehmung des Iran-Konflikts verzerren. «Luftschlag» statt «Bombardierung», «Degradierung» statt «Zerstörung», «Kollateralschaden» statt «Zivilopfer» — die Sprache der Militärs und politischen Sprecher übernimmt den medialen Diskurs. Watson-Autorin untersucht, wie diese Begriffe historisch entstanden sind und welche politische Funktion sie erfüllen.",
  criteria: {
    relevanz: 3, relevanzText: "Medienkritisch wichtig, aber keine Primärnachricht. Wertvoll als Metaebene-Analyse für kritische Mediennutzer.",
    quelltransparenz: 4, quelltransparenzText: "Watson verlinkt Originalquellen (Militärstatements, Talkshow-Clips). Sprachbeispiele sind nachprüfbar.",
    faktenbasis: 4, faktenbasisText: "Linguistische Analyse auf Basis von dokumentierten Zitaten. Historische Einordnung der Euphemismen gut belegt.",
    einordnung: 4, einordnungText: "Gutes Metaebene-Stück. Erhöht Medienkompetenz des Lesers. Fehlende Gegenposition: Militärs haben oft sachliche Gründe für Sprachpräzisierung.",
    interessenkonflikte: 2, interessenkonfliktText: "Watson.ch hat explizit links-liberale Ausrichtung. Solche Sprachkritik richtet sich fast ausschliesslich gegen rechts-konservative oder militärische Akteure — selten gegen linke Euphemismen."
  },
  biasTitle: "Watson.ch — Links-liberale Medienkritik",
  biasAnalysis: "Watson.ch ist das explizit progressivste Schweizer Nachrichtenmedium. Artikel wie dieser spiegeln die redaktionelle Überzeugung, dass Militär- und Regierungssprache systematisch Realität verschleiert. Das ist legitime Medienkritik, aber einseitig: Gleichwertiger Artikel über euphemistische Sprache linker Akteure fehlt.",
  links: [
    {label: "Watson.ch — Sprachanalyse", url: "https://www.watson.ch/international/analyse/242255851-luftschlag-oder-bombardierung-so-verschleiert-sprache-den-krieg"}
  ]
},

"trump-bodentruppen": {
  title: "Trump schliesst US-Bodentruppen im Iran nicht aus",
  source: "20min.ch",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "14. März 2026",
  img: "https://images.unsplash.com/photo-1579912437766-7896df6d3cd3?w=900&q=80&auto=format&fit=crop",
  summary: "Donald Trump sagte in einem NBC-Interview: «Ich habe vor gar nichts Angst» — auf die iranische Warnung vor einem «zweiten Vietnam». Trump schloss Bodentruppen nicht explizit aus, betonte aber, die Luftkampagne sei «das Effizienteste». Jeder Kriegstag kostet die USA knapp 1 Milliarde Dollar laut Pentagon-Schätzungen. Iran droht mit Gegenschlägen auf alle US-Stützpunkte in der Region.",
  criteria: {
    relevanz: 5, relevanzText: "Direkt entscheidend für die Kriegseskalation. Bodentruppen würden den Konflikt dramatisch ausweiten — politisch, militärisch und finanziell.",
    quelltransparenz: 3, quelltransparenzText: "20min.ch referenziert NBC-Interview, verlinkt aber keine Originalquelle. Zitat nicht direkt nachprüfbar.",
    faktenbasis: 3, faktenbasisText: "Kostenschätzung ($1 Mrd./Tag) plausibel, aber ohne Quelle. NBC-Interview als Primärquelle nicht direkt verlinkt.",
    einordnung: 3, einordnungText: "Boulevard-nah, emotional. Kontext zu War Powers Act und Kongressgenehmigung fehlt weitgehend.",
    interessenkonflikte: 3, interessenkonfliktText: "20min.ch ist Boulevardformat mit Tamedia-Trägerschaft. Vereinfachende Darstellung liegt im Format begründet, nicht im Quellen-Bias."
  },
  biasTitle: "20min.ch — Boulevard mit Mitte-links-Tendenz",
  biasAnalysis: "20min.ch adressiert ein breites, wenig politisiertes Schweizer Publikum. Die Berichterstattung ist faktennah, aber selten analytisch. Bei Trump-Aussagen tendiert das Medium zur kritischen Einordnung ohne explizit linkspolitische Wertung. Für Hintergrundanalyse sollten Tagi, NZZ oder CNN herangezogen werden.",
  links: [
    {label: "20min.ch", url: "https://www.20min.ch/sitemap/2026/03/14"}
  ]
},

"nato-hormus": {
  title: "Trump: NATO-Verbündete wollen nicht — «grosser Fehler»",
  source: "CNN",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "17. März 2026",
  img: "https://images.unsplash.com/photo-1532375810709-75b1da00537c?w=900&q=80&auto=format&fit=crop",
  summary: "Beim Treffen mit dem irischen Regierungschef sagte Trump, die NATO-Verbündeten lehnten einen Militäreinsatz in der Hormus-Strasse ab. Trump: «Ich brauche sie ohnehin nicht mehr — wir schützen sie, aber sie helfen uns nicht.» Gleichzeitig will Trump ein Xi-Treffen um «einen Monat» verschieben. Das NATO-Nein zu Hormus ist ein schwerer diplomatischer Rückschlag für Trumps Koalitionsstrategie.",
  criteria: {
    relevanz: 5, relevanzText: "Direkte Auswirkung auf Kriegsverlauf, Hormus-Blockade-Dauer, Ölpreise und westliche Bündnisstruktur. Politisch hochrelevant.",
    quelltransparenz: 4, quelltransparenzText: "CNN verlinkt Originalstatements und -video. Kontext zum irischen Treffen gut dokumentiert.",
    faktenbasis: 4, faktenbasisText: "Trumps Aussagen mehrfach belegt. NATO-Verweigerung durch offizielle Statements bestätigt.",
    einordnung: 4, einordnungText: "CNN ordnet gut ein: Völkerrecht, NATO-Artikel-5-Frage, historische Parallelen. Fehlt: europäische Perspektive auf die NATO-Verweigerung.",
    interessenkonflikte: 3, interessenkonfliktText: "CNN ist ein US-Medium, das Trump seit 2015 kritisch begleitet. Die Rahmung 'Trump isoliert sich' entspricht der redaktionellen Linie."
  },
  biasTitle: "CNN — Mitte-links, US-zentriert",
  biasAnalysis: "CNN betont Trumps Isolation und diplomatische Fehler. Eine konservative Quelle würde die NATO-Verweigerung anders rahmen: Als Beweis europäischer Undankbarkeit oder Schwäche. CNNs Berichterstattung ist faktentreu, aber die Auswahl und Gewichtung der Fakten spiegelt eine klare editoriale Haltung.",
  links: [
    {label: "CNN — Trump NATO", url: "https://www.cnn.com/2026/03/17/politics/video/trump-nato-allies-not-involved-iran-war-digvid-vrtc"}
  ]
},

"china-taiwan-pöllath": {
  title: "Historiker Pöllath: Iran-Krieg könnte China von Taiwan-Angriff abhalten",
  source: "20min.ch",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "7. März 2026",
  img: "https://images.unsplash.com/photo-1536431311719-398b6704d4cc?w=900&q=80&auto=format&fit=crop",
  summary: "Historiker und Konfliktforscher Pöllath analysiert im 20min-Interview einen paradoxen Effekt: Die USA sind im Nahen Osten militärisch und diplomatisch gebunden, was Chinas Risikoappetit für eine Taiwan-Invasion 2027 reduziert. Jedoch leidet gleichzeitig die Ukraine-Unterstützung, was Russlands Handlungsspielraum erhöht. Das «Two-War Problem» der USA wird zu einem «Three-Theatre Problem».",
  criteria: {
    relevanz: 4, relevanzText: "Strategisch hochrelevant: Verbindungen zwischen Iran-Konflikt, Taiwan-Dynamik und Ukraine-Krieg werden selten so klar herausgearbeitet.",
    quelltransparenz: 3, quelltransparenzText: "Interview mit einem namentlich genannten Experten — gut. Pöllaths akademische Qualifikation und Quellengrundlage werden nicht explizit benannt.",
    faktenbasis: 3, faktenbasisText: "Geopolitische Prognosen sind naturgemäss spekulativ. Pöllaths Analyse ist plausibel, aber nicht empirisch belegt.",
    einordnung: 4, einordnungText: "Sehr gute Einordnung durch Experteninterview-Format. Multiple geopolitische Ebenen werden verständlich verbunden.",
    interessenkonflikte: 2, interessenkonfliktText: "Keine offensichtlichen Interessenkonflikte. Westlich-liberale Perspektive des Analysten implizit — chinesische oder russische Sichtweise fehlt."
  },
  biasTitle: "20min.ch — Geopolitische Analyse im Boulevardformat",
  biasAnalysis: "20min.ch liefert hier ausnahmsweise Tiefgang durch Experteninterview. Die westlich-liberale Grundannahme (Demokratien gut, Autokratien schlecht) ist implizit, aber nicht manipulativ. Für eine vollständige Analyse wäre eine chinesische oder russische Perspektive ergänzend nötig.",
  links: [
    {label: "20min.ch — Historiker-Interview", url: "https://www.20min.ch/story/interview-schlaegt-china-2027-zu-ist-der-weg-zum-weltkrieg-kurz-103520285"}
  ]
},

"russland-iran-gluecksfall": {
  title: "Russland: Iran-Krieg — Glücksfall und Falle zugleich",
  source: "Watson.ch (AFP)",
  bias: "Links-liberal",
  biasClass: "left",
  date: "11. März 2026",
  img: "https://images.unsplash.com/photo-1568952433726-3896e3881c65?w=900&q=80&auto=format&fit=crop",
  summary: "Urals-Öl ist seit Kriegsbeginn um 60% auf $90/barrel gestiegen — ein Segen für Russlands Kriegsfinanzierung. Aber: Russlands wichtiger Verbündeter Iran ist militärisch gefährdet, eine $25-Milliarden-AKW-Investition Russlands im Iran steht in der Schwebe, und Russlands Image in der arabischen und muslimischen Welt leidet unter dem Neutralitätskurs. Die Ukraine rückt gleichzeitig aus dem Fokus westlicher Aufmerksamkeit.",
  criteria: {
    relevanz: 4, relevanzText: "Wichtige Gegenperspektive: Russland wird meist als eindeutiger Iran-Krieg-Gewinner dargestellt — diese Analyse zeigt die Ambivalenz.",
    quelltransparenz: 4, quelltransparenzText: "AFP-Agenturtext als Grundlage. Einzelne Zahlen ($25 Mrd. AKW, +60% Ölpreis) mit klaren Quellenangaben.",
    faktenbasis: 4, faktenbasisText: "Ölpreisangaben und AKW-Investitionen gut belegt. Reputation-Schäden sind schwerer zu quantifizieren, aber plausibel.",
    einordnung: 4, einordnungText: "Differenzierte Einordnung — Russland nicht als einfacher Gewinner, sondern mit echter Ambivalenz dargestellt.",
    interessenkonflikte: 2, interessenkonfliktText: "AFP ist eine westliche Nachrichtenagentur. Die Einordnung, dass Russland unter dem Iran-Krieg leidet, passt in westliche Narrative — muss aber nicht falsch sein."
  },
  biasTitle: "Watson.ch / AFP — Westliche Perspektive auf Russland",
  biasAnalysis: "AFP und Watson.ch berichten aus westlich-liberaler Perspektive. Die Analyse ist dennoch ungewöhnlich differenziert: Sie widerspricht dem einfachen «Russland profitiert»-Narrativ. Russische Staatsmedien würden den gleichen Sachverhalt ganz anders rahmen — als Beweis westlicher Aggression und iranischer Opferrolle.",
  links: [
    {label: "Watson.ch — Russland Iran", url: "https://www.watson.ch/international/naher-osten/332137849-russland-profitiert-vom-iran-krieg-putins-ansehen-in-der-region-leidet"}
  ]
},

"zoelle-section301": {
  title: "USA bereiten Section-301-Zölle gegen 16 Länder vor",
  source: "Handelsblatt",
  bias: "Wirtschaftsliberal",
  biasClass: "center",
  date: "12. März 2026",
  img: "https://images.unsplash.com/photo-1526304640581-d334cdbbf45e?w=900&q=80&auto=format&fit=crop",
  summary: "US-Handelsbeauftragter Greer hat eine Untersuchung nach Section 301 des Trade Act gegen 16 Handelspartner eröffnet, darunter China, EU, Japan, die Schweiz und Deutschland. Anlass: Vorwürfe von Produktionsüberkapazitäten und staatlichen Subventionen. Nach der Supreme-Court-Niederlage sucht die Administration eine neue Rechtsgrundlage für Strafzölle. Neue Zölle könnten bis Sommer 2026 kommen.",
  criteria: {
    relevanz: 5, relevanzText: "Direkter wirtschaftlicher Impact auf Schweizer Exportwirtschaft und deutsche Industrie. Eskalation des Handelskriegs mit globalen Konsequenzen.",
    quelltransparenz: 4, quelltransparenzText: "Handelsblatt verlinkt US-Regierungsdokumente und Greer-Statements. Hochwertige Quellenbasis.",
    faktenbasis: 4, faktenbasisText: "Section-301-Untersuchung offiziell bestätigt. Supreme-Court-Urteil verifizierbares Faktum. Zeitrahmen «bis Sommer» ist Prognose.",
    einordnung: 4, einordnungText: "Handelsblatt liefert solide wirtschaftliche Einordnung. Fehlt: politischer Kontext — warum jetzt, Iran-Krieg als Ablenkungsmanöver?",
    interessenkonflikte: 2, interessenkonfliktText: "Handelsblatt versteht sich als Stimme der deutschen Wirtschaft. Berichterstattung könnte Bedenken von Exportindustrien verstärkt widerspiegeln."
  },
  biasTitle: "Handelsblatt — Wirtschaftsliberal, exportorientiert",
  biasAnalysis: "Das Handelsblatt berichtet aus Sicht der deutschen und europäischen Exportwirtschaft. Die Rahmung — Zölle als Problem — ist verständlich, aber einseitig. US-Perspektive: Section-301-Zölle schützen amerikanische Industrie vor unfairem Wettbewerb. Eine vollständige Einordnung würde beide Seiten gleichwertig darstellen.",
  links: [
    {label: "Handelsblatt", url: "https://www.handelsblatt.com/politik/international/handelspolitik-usa-bereiten-neue-strafzoelle-gegen-china-und-eu-vor/100207769.html"}
  ]
},

"iran-4000-schweizer": {
  title: "Iran: 787 Tote in ersten Tagen — 4.000 Schweizer gestrandet",
  source: "Tages-Anzeiger",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "3. März 2026",
  img: "https://images.unsplash.com/photo-1474302770737-173ee21bab63?w=900&q=80&auto=format&fit=crop",
  summary: "In den ersten Kriegstagen wurden rund 787 Iraner getötet. Gleichzeitig sassen rund 4.000 Schweizer Staatsbürger im Iran oder in benachbarten Ländern fest. Das EDA (Eidgenössisches Departement für auswärtige Angelegenheiten) organisierte keine aktiven Rückführungen — Swiss Airlines brachte jedoch gestrandete Passagiere zurück. Der diplomatische Druck auf den Bundesrat stieg täglich.",
  criteria: {
    relevanz: 4, relevanzText: "Unmittelbar relevant für Schweizer Bürger und zeigt Konsequenzen des Neutralitätskurses für Auslandschweizer.",
    quelltransparenz: 4, quelltransparenzText: "Tagesanzeiger als Qualitätsmedium. EDA-Statements direkt zitiert. Opferzahlen aus ersten Kriegstagen — quellenkritisch zu bewerten.",
    faktenbasis: 3, faktenbasisText: "787 Tote aus ersten Kriegstagen: Zahl ist plausibel, aber schwer unabhängig verifizierbar. 4.000 Schweizer: EDA-Schätzung.",
    einordnung: 3, einordnungText: "Guter Schweizer-Lokal-Winkel. Fehlt: systematischer Vergleich mit anderen Ländern (DE, FR, UK) und deren Evakuierungsmassnahmen.",
    interessenkonflikte: 2, interessenkonfliktText: "Keine bedeutenden Interessenkonflikte. Tamedia-Trägerschaft, aber redaktionelle Unabhängigkeit ist gegeben."
  },
  biasTitle: "Tages-Anzeiger — Qualitätsjournalismus, Schweiz-fokussiert",
  biasAnalysis: "Der Tagesanzeiger ist Zürichs Leitmedium und eines der qualitätsstärksten Schweizer Printmedien. Die Berichterstattung ist analytisch und betont die Verantwortung der Schweiz gegenüber ihren Bürgern. Leicht kritische Tendenz gegenüber dem Bundesrat, aber ohne polemische Überzeichnung.",
  links: [
    {label: "Tages-Anzeiger", url: "https://www.tagesanzeiger.ch/3-maerz-2026-das-wichtigste-des-tages-542063547449"}
  ]
},

"senat-war-powers": {
  title: "Senat-Demokraten erzwingen War-Powers-Abstimmungen",
  source: "MSNBC",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "17. März 2026",
  img: "https://images.unsplash.com/photo-1541872703-74c5e44368f9?w=900&q=80&auto=format&fit=crop",
  summary: "Senator Cory Booker kündigte in einem Rachel-Maddow-Interview an, dass Senate-Demokraten eine Welle von War Powers Resolutions einreichen werden. Ziel ist es, den Senat zu blockieren, bis Trump Rechenschaft über Kriegsziele, Dauer und Exitstrategie ablegt. Hintergrund: Der War Powers Resolution Act von 1973 verpflichtet den Präsidenten, den Kongress innerhalb von 48 Stunden über militärische Einsätze zu informieren und nach 60 Tagen ohne Kongressgenehmigung die Truppen zurückzuziehen.",
  criteria: {
    relevanz: 4, relevanzText: "Verfassungsrechtlich und demokratiepolitisch hoch relevant: Welche Kontrollmechanismen hat der Kongress über Kriegsführung?",
    quelltransparenz: 4, quelltransparenzText: "MSNBC-Interview mit direkten Zitaten von Senator Booker. Primärquelle (Maddow-Show) klar identifiziert.",
    faktenbasis: 4, faktenbasisText: "War Powers Resolution Act 1973 ist verifiziertes Recht. Bookers Statements sind dokumentiert.",
    einordnung: 4, einordnungText: "MSNBC ordnet gut ein — erklärt War Powers, historische Präzedenzfälle, rechtliche Grenzen. Perspektive: Demokratisch/liberal.",
    interessenkonflikte: 3, interessenkonfliktText: "MSNBC ist ein klar demokratisches Medium. Die Präsentation von Bookers Strategie als legitim und wünschenswert ist redaktionell eingefärbt."
  },
  biasTitle: "MSNBC — Mitte-links, demokratieorientiert",
  biasAnalysis: "MSNBC ist das wichtigste progressive Kabel-Nachrichtennetzwerk der USA. Die Maddow/Booker-Kombination ist ein Statement: Beide stehen für liberale Demokratie-Verteidigung. Eine konservative Quelle würde die War Powers Resolutions als politisches Obstruktionsmanöver darstellen, nicht als Verfassungsschutz.",
  links: [
    {label: "MSNBC / YouTube", url: "https://www.youtube.com/watch?v=CG2J3b7PFoM"}
  ]
},

"bundesrat-krieg": {
  title: "Bundesrat nennt es «Krieg» — Wirtschaft warnt vor Folgen",
  source: "Watson.ch",
  bias: "Links-liberal",
  biasClass: "left",
  date: "16. März 2026",
  img: "https://images.unsplash.com/photo-1569974498991-d3c12a504f95?w=900&q=80&auto=format&fit=crop",
  summary: "Der Schweizer Bundesrat klassifizierte den Iran-Konflikt offiziell als «Krieg» — eine Bezeichnung mit rechtlichen Konsequenzen: Das Neutralitätsrecht greift, Waffenexporte an kriegführende Parteien müssten gestoppt werden. Wirtschaftsminister Parmelin und Aussenminister Cassis sind uneinig über die Konsequenzen. Schweizer Rüstungsexporte in die USA betragen rund CHF 100 Mio. jährlich. Trumps mögliche Gegenmassnahmen halten die Wirtschaft in Atem.",
  criteria: {
    relevanz: 5, relevanzText: "Direkte wirtschaftliche und rechtliche Konsequenzen für die Schweiz. Berührt Neutralitätsdoktrin, Exportwirtschaft und diplomatische Beziehungen zu den USA.",
    quelltransparenz: 4, quelltransparenzText: "Watson verlinkt Bundesrat-Statements und Wirtschaftsverbände. Zahlen (CHF 100 Mio.) aus offiziellen SECO-Daten.",
    faktenbasis: 4, faktenbasisText: "Bundesrats-Klassfizierung ist dokumentiert. CHF-Zahlen sind SECO-Statistiken. Interne Differenzen Parmelin/Cassis aus mehreren Quellen bestätigt.",
    einordnung: 4, einordnungText: "Watson beleuchtet den Widerspruch zwischen Neutralitätsrecht und wirtschaftlichen Interessen klar. Konservative/wirtschaftsliberale Perspektive fehlt.",
    interessenkonflikte: 2, interessenkonfliktText: "Watson.ch vertritt links-liberale Werte und betont tendenziell Spannungen zwischen Neutralität und Wirtschaftsinteressen."
  },
  biasTitle: "Watson.ch — Links-liberal, pro Neutralitätsrecht",
  biasAnalysis: "Watson.ch framt die Situation aus Neutralitäts- und Friedensperspektive. Ein wirtschaftsliberales Medium (NZZ) würde stärker die Handelsinteressen und die Gefahr von Trump-Gegenmassnahmen betonen. Beide Perspektiven sind legitim — die Wahrheit liegt im Spannungsfeld zwischen beiden.",
  links: [
    {label: "Watson.ch", url: "https://www.watson.ch/international/schweiz/970659524-krieg-weshalb-die-schweizer-wirtschaft-keine-freude-an-dem-wort-hat"}
  ]
},

"ueberfluggesuche": {
  title: "Bundesrat lehnt zwei US-Überfluggesuche ab",
  source: "20min.ch / SRF",
  bias: "Staatsnah / Mitte-links",
  biasClass: "state",
  date: "14. März 2026",
  img: "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=900&q=80&auto=format&fit=crop",
  summary: "Der Bundesrat lehnte zwei US-Gesuche für Überflüge von Aufklärungsflugzeugen über die Schweiz ab. Transportflüge wurden hingegen genehmigt. Die SRF-Arena zeigte: 50% der Schweizer Bevölkerung befürworten eine strikte Neutralität. Parteipolitisch ist die Debatte gespalten: SVP und SP für Neutralität, FDP und Mitte eher pragmatisch. Der gestiegene Ölpreis kostet Schweizer Haushalte bis zu CHF 750 zusätzlich pro Jahr.",
  criteria: {
    relevanz: 5, relevanzText: "Kernfrage der Schweizer Neutralitätspolitik in der Praxis. Direkte Auswirkung auf US-Schweiz-Beziehungen und Kriegsverlauf.",
    quelltransparenz: 3, quelltransparenzText: "20min referenziert Bundesratsentscheid, aber verlinkt keine Originaldokumente. SRF-Arena-Umfrage nicht direkt zugänglich.",
    faktenbasis: 4, faktenbasisText: "Bundesratsentscheid ist amtlich. Haushaltskosten (+CHF 750) plausibel auf Basis Ölpreisanstieg. Umfragezahl (50%) ohne Methodenangabe.",
    einordnung: 3, einordnungText: "Faktennah, aber wenig analytisch. Völkerrechtliche Grundlagen (Haager Konvention, Neutralitätsgesetz) werden kaum erklärt.",
    interessenkonflikte: 2, interessenkonfliktText: "SRF als staatsnaher Sender hat strukturelle Tendenz zur Regierungsfreundlichkeit. 20min ist Boulevardformat ohne ausgeprägte politische Agenda."
  },
  biasTitle: "SRF / 20min — Staatsnah und boulevardnah",
  biasAnalysis: "SRF berichtet ausgewogen, aber mit leichter Tendenz zur Bundesrats-Perspektive. 20min vereinfacht für Breitmassenpublikum. Beide vermitteln den Bundesratsentscheid als verantwortungsvollen Kompromiss. Eine kritische Einordnung — entweder «zu wenig Neutralität» (SVP) oder «zu viel Neutralität» (FDP) — fehlt.",
  links: [
    {label: "20min.ch", url: "https://www.20min.ch/sitemap/2026/03/14"},
    {label: "SRF Arena", url: "https://www.srf.ch/play/tv/arena/video/neutralitaet-wegen-iran-krieg-unter-druck"}
  ]
},

"ch-neutralitaet-doppel": {
  title: "CH-Neutralität: Glaubwürdigkeitsproblem zwischen Iran und Ukraine",
  source: "Watson.ch",
  bias: "Links-liberal",
  biasClass: "left",
  date: "7. März 2026",
  img: "https://images.unsplash.com/photo-1574169208507-84376144848b?w=900&q=80&auto=format&fit=crop",
  summary: "Watson-Kommentar: Die Schweiz blockierte nach 2022 Waffenlieferungen an die Ukraine aus Neutralitätsgründen — belieferte die USA aber weiterhin mit Rüstungsgütern ($76 Mio./Jahr). Dieser Doppelstandard untergrabe die Glaubwürdigkeit der Schweizer Neutralitätsdoktrin fundamental. USA als 2. grösster Abnehmer von CH-Rüstungsgütern: Der Handelsdeal mit Washington steht in der Schwebe.",
  criteria: {
    relevanz: 4, relevanzText: "Trifft den Kern der Schweizer Neutralitätsdebatte: Ist Neutralität heute noch glaubwürdig definierbar?",
    quelltransparenz: 3, quelltransparenzText: "Watson-Kommentar ohne vollständige Quellenangaben. $76 Mio.-Zahl ohne direkten SECO-Link.",
    faktenbasis: 3, faktenbasisText: "Die Grundthese (Doppelstandard Ukraine vs. Iran) ist faktisch nachvollziehbar. Zahlen plausibel, nicht direkt verifiziert.",
    einordnung: 4, einordnungText: "Starke, klare journalistische These. Herausfordert Status quo. Gegenmeinung (Neutralität als Wert an sich) nicht ausreichend gewürdigt.",
    interessenkonflikte: 3, interessenkonfliktText: "Watson.ch vertritt links-progressiv-europäische Werte. Der Artikel plädiert implizit für eine proukrainische, weniger US-affine Neutralitätspolitik."
  },
  biasTitle: "Watson.ch — Kommentar mit klarer Wertehaltung",
  biasAnalysis: "Watson.ch macht keinen Hehl aus seiner Meinung: Die Schweizer Neutralität ist unglaubwürdig, wenn sie selektiv angewandt wird. Das ist legitime Kommentarjournalismus — aber kein Faktenreporting. NZZ würde dasselbe Thema anders angehen: wirtschaftliche Realpolitik als Neutralitäts-Pragmatismus rechtfertigen.",
  links: [
    {label: "Watson.ch — Doppeldilemma", url: "https://www.watson.ch/schweiz/international/130566848-iran-krieg-wie-haelt-es-der-bundesrat-bei-den-usa-mit-der-neutralitaet"}
  ]
},

"ruestungsbranche-zwickmuehle": {
  title: "Neutralitätsrecht und Rüstungsbranche: CH in der Zwickmühle",
  source: "20min.ch",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "5. März 2026",
  img: "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=900&q=80&auto=format&fit=crop",
  summary: "Die Schweiz befindet sich in einer strukturellen Zwickmühle: Die USA sind der zweitwichtigste Abnehmer von Schweizer Rüstungsgütern ($76 Mio. p.a.). Das SECO erarbeitet Entscheidgrundlagen für die Waffenexport-Frage. Gleichzeitig drohen bei einer Blockade Trumps Vergeltungsmassnahmen. Militärexperten warnen: Ohne rechtliche Klarheit sind Schweizer Rüstungsunternehmen in einem unlösbaren Dilemma.",
  criteria: {
    relevanz: 4, relevanzText: "Direkter wirtschaftlicher Impact auf Schweizer Rüstungsindustrie. Präzedenzfall für künftige Konflikte.",
    quelltransparenz: 3, quelltransparenzText: "SECO als Quelle zitiert, aber nicht direkt verlinkt. $76 Mio. ohne genaue Jahresangabe.",
    faktenbasis: 3, faktenbasisText: "Zahlen sind plausibel. Trumps Vergeltungsdrohung ist implizit, nicht direkt belegt.",
    einordnung: 3, einordnungText: "Guter Überblick, aber Boulevard-Tiefe. Rechtliche Details des Neutralitätsgesetzes fehlen.",
    interessenkonflikte: 2, interessenkonfliktText: "20min ohne starke Agenda in dieser Frage. Wirtschaftliche Interessen der Rüstungsbranche werden eher sachlich dargestellt."
  },
  biasTitle: "20min.ch — Sachlich, wirtschaftsnah",
  biasAnalysis: "20min ordnet die Zwickmühle eher aus wirtschaftlicher Perspektive ein — Rüstungsexporte als wirtschaftliche Realität, nicht als moralische Frage. Watson würde die ethische Dimension stärker betonen, NZZ die wirtschaftliche Notwendigkeit.",
  links: [
    {label: "20min.ch — Rüstungsbranche", url: "https://www.20min.ch/story/neutralitaetsrecht-ruestungsbranche-alarmiert-verbietet-bund-waffenexporte-an-usa-103519377"}
  ]
},

"abstimmung-maerz": {
  title: "Schweizer Abstimmungssonntag: Individualbesteuerung, SRG, Bargeld",
  source: "Tages-Anzeiger",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "8. März 2026",
  img: "https://images.unsplash.com/photo-1587515090286-6c69e573c817?w=900&q=80&auto=format&fit=crop",
  summary: "Trotz Iran-Krise fand der Schweizer Abstimmungssonntag normal statt. FDP jubelt: Individualbesteuerung wurde angenommen — grosser symbolischer Sieg für Gleichstellung und wirtschaftsliberale Steuerpolitik. SRG-Initiative klar abgelehnt: Öffentlich-rechtlicher Rundfunk bleibt. Bargeld-Initiative und Klimafonds: weitere Resultate im Dashboard.",
  criteria: {
    relevanz: 3, relevanzText: "Innenpolitisch wichtig, besonders Individualbesteuerung und SRG-Initiative. Im Iran-Krieg-Kontext eher Nebennachricht.",
    quelltransparenz: 5, quelltransparenzText: "Tagesanzeiger verlinkt offizielles Abstimmungsdashboard. Ergebnisse direkt verifizierbar auf admin.ch.",
    faktenbasis: 5, faktenbasisText: "Abstimmungsergebnisse sind amtlich und präzise dokumentiert.",
    einordnung: 3, einordnungText: "Berichterstattung ist faktenorientiert. Politische Auswirkungen (was bedeutet Individualbesteuerung für wen?) wenig analysiert.",
    interessenkonflikte: 2, interessenkonfliktText: "Tages-Anzeiger ist strukturell gegen SRG-Abbau (Konkurrenz). Bei SRG-Initiative daher möglicher Interessenkonflikt."
  },
  biasTitle: "Tages-Anzeiger — Qualitätsjournalismus, leichte SRG-Tendenz",
  biasAnalysis: "Der Tagesanzeiger berichtet sachlich zu Abstimmungen. Bei der SRG-Initiative ist ein struktureller Interessenkonflikt denkbar (Printmedium profitiert von schwächerem ORF-Konkurrenten). Individualbesteuerung wird eher neutral kommentiert, obwohl das Medium strukturell eher FDP-kritisch ist.",
  links: [
    {label: "Tages-Anzeiger Abstimmung", url: "https://www.tagesanzeiger.ch/abstimmungsdashboard-vom-8-maerz-2026-445517262328"}
  ]
},

"srf-arena": {
  title: "Arena-Debatte: Soll CH Waffen an USA liefern?",
  source: "SRF Arena",
  bias: "Staatsnah",
  biasClass: "state",
  date: "13. März 2026",
  img: "https://images.unsplash.com/photo-1529107386315-e1a2ed48a620?w=900&q=80&auto=format&fit=crop",
  summary: "Sechs Parteispitzen debattierten im SRF-Studio über Schweizer Rüstungsexporte in die USA (~CHF 100 Mio. jährlich) im Kontext des Iran-Kriegs. Kernfrage: Neutralitätspflicht vs. wirtschaftliche Verflechtung. USA sind zweitwichtigster Abnehmer. SVP und SP vertraten Neutralitätsstandpunkt, FDP und Mitte plädierten für wirtschaftlichen Pragmatismus.",
  criteria: {
    relevanz: 5, relevanzText: "Kernfrage der Schweizer Innen- und Aussenpolitik. Breites gesellschaftliches Interesse.",
    quelltransparenz: 4, quelltransparenzText: "SRF liefert vollständige Sendungsaufzeichnung. Parteipositionen klar dokumentiert.",
    faktenbasis: 4, faktenbasisText: "CHF 100 Mio. Rüstungsexporte: Offiziell bestätigt. Parteipositionen direkt aus Aussagen ableitbar.",
    einordnung: 4, einordnungText: "Arena-Format zeigt breites Meinungsspektrum. Moderation durch SRF neutral-ausgewogen. Tiefgehende juristische Analyse fehlt.",
    interessenkonflikte: 2, interessenkonfliktText: "SRF ist gebührenfinanzierter Staatssender. Könnte strukturell Bundesrats-freundlich sein, bemüht sich aber um Ausgewogenheit."
  },
  biasTitle: "SRF — Staatsnah, demokratisch legitimiert",
  biasAnalysis: "SRF gilt in der Schweiz als weitgehend ausgewogen und unabhängig, wird aber von rechts (SVP) als strukturell linksliberal kritisiert. Das Arena-Format bietet genuine Meinungsvielfalt durch Parteiensystem. Im Vergleich: Deutsches ZDF oder ORF ähnlich positioniert.",
  links: [
    {label: "SRF Arena", url: "https://www.srf.ch/play/tv/arena/video/neutralitaet-wegen-iran-krieg-unter-druck"}
  ]
},

"kriegsinflation": {
  title: "«Kriegsinflation hat erst begonnen» — 4. Schock in 6 Jahren",
  source: "Watson.ch",
  bias: "Links-liberal",
  biasClass: "left",
  date: "15. März 2026",
  img: "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?w=900&q=80&auto=format&fit=crop",
  summary: "IEA-Analyse: Ölmarkt vor dem «grössten Schock seiner Geschichte». 16 Tanker getroffen, Hormus-Transit nahezu stillgelegt. Watson-Analyse: Trump weiss nicht, was er im Iran eigentlich will. Wirtschaftsexpertin Rampell bezeichnet «Short-term disruption» als politische Sprechblase. Prognosen: Brent könnte bei anhaltender Blockade auf $130–150 steigen.",
  criteria: {
    relevanz: 5, relevanzText: "Direkte Auswirkung auf Inflation, Kaufkraft und Konjunktur weltweit. Betrifft jeden Haushalt.",
    quelltransparenz: 3, quelltransparenzText: "IEA als Quelle zitiert, aber Link fehlt. Rampell-Zitat nicht direkt verlinkt.",
    faktenbasis: 4, faktenbasisText: "16 Tanker, Hormus-Blockade: mehrfach bestätigt. Preisszenarien ($130–150) sind Prognosen, keine Fakten.",
    einordnung: 4, einordnungText: "Gute Einordnung in historischen Kontext (4 Ölschocks in 6 Jahren). Fehlt: Gegenposition — Szenario ohne langfristige Eskalation.",
    interessenkonflikte: 3, interessenkonfliktText: "Watson neigt dazu, wirtschaftliche Konsequenzen als Argument gegen Krieg zu nutzen — legitim, aber mit klarer politischer Agenda."
  },
  biasTitle: "Watson.ch — Anti-Kriegs-Framing bei Wirtschaftsthemen",
  biasAnalysis: "Watson.ch nutzt Wirtschaftsdaten konsistent, um den Iran-Krieg zu delegitimieren. Das ist zulässiger Meinungsjournalismus, aber kein neutrales Wirtschaftsreporting. Handelsblatt oder FuW würden dieselben Daten sachlicher ohne politische Wertung präsentieren.",
  links: [
    {label: "Watson.ch — Preisschock", url: "https://www.watson.ch/international/usa/571338293-trumps-krieg-im-iran-weshalb-der-wahre-preisschock-noch-bevorsteht"}
  ]
},

"elbit-ruestung": {
  title: "Rüstungskonzerne als Kriegsgewinner: Elbit +30%, Gaspreis ×2",
  source: "Watson.ch",
  bias: "Links-liberal",
  biasClass: "left",
  date: "12. März 2026",
  img: "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=900&q=80&auto=format&fit=crop",
  summary: "Der israelische Rüstungskonzern Elbit Systems verzeichnete seit Kriegsbeginn einen Aktienkursanstieg von +30%. Der Gaspreis in Europa hat sich nahezu verdoppelt. Watson analysiert, wer von dem Konflikt profitiert: Rüstungskonzerne, Ölproduzenten (inkl. Russland) und einige US-Energieunternehmen. 1.300+ Tote im Iran seit dem 28. Februar.",
  criteria: {
    relevanz: 4, relevanzText: "Wichtige Gegenperspektive: Kriegsgewinner versus Kriegsverlierer. Relevant für gesellschaftliche Debatte über Militär und Kapital.",
    quelltransparenz: 3, quelltransparenzText: "Kursdaten verifizierbbar, aber ohne direkten Börsenlink. Quellenangaben für 1.300+ Tote fehlen.",
    faktenbasis: 3, faktenbasisText: "Elbit +30%: verifizierbar über Börsendaten. Gaspreis ×2: plausibel. Todesopferzahlen Iran: schwer verifizierbar.",
    einordnung: 3, einordnungText: "Wichtige gesellschaftspolitische Perspektive. Fehlt: Einordnung, warum das volkswirtschaftlich relevant ist — Rüstungsaktien sind globale Investmentklasse.",
    interessenkonflikte: 3, interessenkonfliktText: "Watson.ch verfolgt eine links-progressive Kapitalismuskritik. Das Framing 'Kriegsgewinner' ist eine politische Wertung."
  },
  biasTitle: "Watson.ch — Kapitalismuskritische Kriegs-Berichterstattung",
  biasAnalysis: "Watson.ch positioniert Rüstungsaktien-Gewinne als moralisches Argument gegen den Krieg. Aus wirtschaftsliberaler Perspektive (NZZ, Handelsblatt) sind steigende Rüstungsaktien ein normales Marktphänomen. Beide Sichtweisen haben ihre Berechtigung — wichtig ist, den Framing-Unterschied zu erkennen.",
  links: [
    {label: "Watson.ch — Kriegsgewinner", url: "https://www.watson.ch/international/iran/976099133-ruestungskonzerne-wer-vom-krieg-profitiert"}
  ]
},

"iran-oeldrohung": {
  title: "Iran droht: Alle Öl-/Gasanlagen der Alliierten vernichten",
  source: "20min.ch",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "11. März 2026",
  img: "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=900&q=80&auto=format&fit=crop",
  summary: "IRGC-Sprecher Schekartschi drohte: Bei weiteren Angriffen auf die Ölraffinerie Kharg würden Energieanlagen aller beteiligten Staaten zerstört. Bahrain meldete 32 Verletzte durch einen Drohnenangriff auf ein Wohngebiet. Die Drohung erhöht das Risiko einer massiven Energiekrise in der Golfregion.",
  criteria: {
    relevanz: 5, relevanzText: "Direkte Eskalationsdrohung mit globalem Energiemarkt-Impact. Höchst relevant.",
    quelltransparenz: 3, quelltransparenzText: "IRGC-Statement über 20min wiedergegeben, keine Primärquelle verlinkt.",
    faktenbasis: 3, faktenbasisText: "Drohung plausibel und von anderen Medien bestätigt. Bahrain-Verletzte: 32 ist konkrete Zahl, Quelle unklar.",
    einordnung: 2, einordnungText: "Boulevard-Berichterstattung: Drohung wiedergegeben, aber kaum eingeordnet. Wie ernst ist sie? Welche Kapazitäten hat Iran noch?",
    interessenkonflikte: 2, interessenkonfliktText: "20min hat keine Interessenkonflikte in dieser Frage. Iran-Statements werden ohne Wertung wiedergegeben."
  },
  biasTitle: "20min.ch — Faktennah, wenig einordnend",
  biasAnalysis: "20min.ch gibt die iranische Drohung faktennah wieder, ohne sie zu kontextualisieren. Das ist Boulevard-Journalismus: schnell, zugänglich, aber ohne Tiefenanalyse. Für Einordnung empfehlen sich CNNs Sicherheitsexperten-Analysen oder ISW.",
  links: [
    {label: "20min.ch", url: "https://www.20min.ch/sitemap/2026/03/11"}
  ]
},

"fcc-zensur": {
  title: "FCC bedroht TV-Sender wegen «Fake News» — Verfassungsexperten: illegal",
  source: "CNN",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "14. März 2026",
  img: "https://images.unsplash.com/photo-1576672843344-f01907a9d40c?w=900&q=80&auto=format&fit=crop",
  summary: "FCC-Vorsitzender Carr warnte US-TV-Sender, deren Lizenzen zu widerrufen, wegen angeblicher Falschberichterstattung über den Iran-Krieg. CNNs Anwälte: «Unconstitutional». Ari Melber (MSNBC): «Zensur-Versuch». Verfassungsrechtler sehen klaren Verstoss gegen den 1. Zusatzartikel der US-Verfassung. Ex-FBI-Anwalt Weissmann: Wahrscheinlich illegal, aber noch nicht gerichtlich entschieden.",
  criteria: {
    relevanz: 5, relevanzText: "Pressefreiheit als demokratisches Grundrecht. FCC-Drohungen gegen TV-Sender sind ein historisch einmaliger Angriff auf die Medienfreiheit.",
    quelltransparenz: 4, quelltransparenzText: "CNN zitiert direkt aus FCC-Schreiben und eigenen Anwaltsaussagen. Primärquelle (FCC-Brief) nicht direkt verlinkt.",
    faktenbasis: 4, faktenbasisText: "FCC-Drohungen mehrfach von unabhängigen Quellen bestätigt. Verfassungsrechtliche Bewertungen von namentlich genannten Experten.",
    einordnung: 4, einordnungText: "CNN ordnet gut ein: Historischer Kontext (Nixon, Fairness Doctrine), rechtliche Einordnung, verfassungsrechtliche Fragen.",
    interessenkonflikte: 4, interessenkonfliktText: "CNN ist direkt betroffen — eigene Lizenz könnte gefährdet sein. Starker Interessenkonflikt: CNN berichtet über eine Drohung, die gegen CNN selbst gerichtet ist."
  },
  biasTitle: "CNN — Interessenkonflikt bei eigener Betroffenheit",
  biasAnalysis: "CNN berichtet hier über Drohungen gegen sich selbst — maximaler Interessenkonflikt. Die Berichterstattung ist faktentreu und gut eingeordnet, aber die Rahmung als «Zensur» und «illegal» ist nicht neutral. Eine konservative Perspektive würde FCC-Massnahmen als legitime Regulierung von Medienverantwortlichkeit darstellen.",
  links: [
    {label: "CNN — FCC Drohung", url: "https://www.cnn.com/world/live-news/iran-war-us-israel-trump-03-15-26"}
  ]
},

"ukraine-dnipro": {
  title: "Ukraine: Russland erstmals in Dnipropetrowsk — 500+ Drohnen/Nacht",
  source: "LPB Baden-Württemberg",
  bias: "Staatsnah",
  biasClass: "state",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1612036782180-6f0822045d55?w=900&q=80&auto=format&fit=crop",
  summary: "Russland ist erstmals in zwei Dörfer ausserhalb der bislang beanspruchten Gebiete in der Region Dnipropetrowsk eingedrungen — ein symbolischer, aber strategisch bedeutsamer Einmarsch. Selenskyj kündigt «tief ins Land reichende» Gegenschläge an. 500+ russische Drohnen pro Nacht. Trilaterale Gespräche (USA-Ukraine-Russland) wurden auf unbestimmte Zeit verschoben. Iran-Krieg lenkt westliche Aufmerksamkeit ab.",
  criteria: {
    relevanz: 4, relevanzText: "Ukraine-Krieg läuft parallel zum Iran-Konflikt weiter. Gefahr, dass Ukraine aus dem westlichen Blickfeld fällt.",
    quelltransparenz: 3, quelltransparenzText: "LPB ist Bildungseinrichtung, keine Nachrichtenorganisation. Sekundärquelle, die primäre Berichte aggregiert.",
    faktenbasis: 3, faktenbasisText: "Dnipropetrowsk-Einmarsch bestätigt. 500+ Drohnen: ISW-nahe Schätzung, plausibel. Trilaterale Gespräche-Verschiebung bestätigt.",
    einordnung: 3, einordnungText: "LPB liefert Bildungskontext, keine Echtzeitanalyse. ISW wäre für tiefere militärische Einordnung besser geeignet.",
    interessenkonflikte: 1, interessenkonfliktText: "Keine erkennbaren Interessenkonflikte. Staatliche Bildungseinrichtung ohne kommerzielle Agenda."
  },
  biasTitle: "LPB — Bildungsorientiert, westlich-demokratisch",
  biasAnalysis: "Die Landeszentrale für Politische Bildung bietet politisch neutrale Hintergrundinformationen. Für Echtzeitberichterstattung sind ISW, Kyiv Independent oder ukrainische Quellen besser geeignet — mit eigenem Bias-Check.",
  links: [
    {label: "LPB Baden-Württemberg", url: "https://www.lpb-bw.de/ukrainekonflikt"}
  ]
},

"cia-warnung": {
  title: "US-Geheimdienst warnte — Trump griff trotzdem an",
  source: "Watson.ch",
  bias: "Links-liberal",
  biasClass: "left",
  date: "11. März 2026",
  img: "https://images.unsplash.com/photo-1572021335469-31706a17aaef?w=900&q=80&auto=format&fit=crop",
  summary: "Interne CIA-Warnungen vor dem Iran-Angriff wurden ignoriert: Der Geheimdienst hatte vor Hormus-Eskalation und einem «zweiten Vietnam»-Szenario gewarnt. Trump ignorierte diese Briefings und ordnete die Operation an. Jetzt bittet er NATO-Verbündete um Hilfe, die er zuvor öffentlich degradiert hat. Die Parallele zu Bush/Irak 2003 (ignorierte WMD-Zweifel) ist offensichtlich.",
  criteria: {
    relevanz: 4, relevanzText: "Wichtig für Accountability: Wer wusste was, und warum wurden Warnungen ignoriert?",
    quelltransparenz: 2, quelltransparenzText: "CIA-Warnungen durch Watson/20min ohne Primärquelle oder Insider-Zitat. Nicht direkt verifizierbar.",
    faktenbasis: 2, faktenbasisText: "CIA-Warnungs-Behauptung nicht eindeutig belegt. Plausibel, aber ohne dokumentierten Beleg.",
    einordnung: 3, einordnungText: "Bush/Irak-Parallele ist historisch plausibel, aber vereinfacht. Trump-Kritik als Rahmen.",
    interessenkonflikte: 3, interessenkonfliktText: "Watson nutzt diesen Artikel als weiteres Anti-Kriegs-Argument. Klare politische Agenda."
  },
  biasTitle: "Watson.ch — Anti-Trump, anti-Kriegs-Framing",
  biasAnalysis: "Watson.ch platziert diese Geschichte, um Trumps Kompetenz und Integrität in Frage zu stellen. Das ist legitime kritische Berichterstattung, aber ohne Primärbeleg problematisch. Eine konservative Quelle würde betonen, dass CIA-Warnungen immer konservativ sind und oft falsch liegen.",
  links: [
    {label: "Watson.ch", url: "https://www.watson.ch/international/naher-osten/332137849-russland-profitiert-vom-iran-krieg-putins-ansehen-in-der-region-leidet"}
  ]
},

"melber-zensur": {
  title: "MSNBC: Trumps «illegaler» Versuch, Kriegskritik zu zensieren",
  source: "MSNBC / Ari Melber",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "14. März 2026",
  img: "https://images.unsplash.com/photo-1588681664899-f142ff2dc9b1?w=900&q=80&auto=format&fit=crop",
  summary: "Ari Melber analysiert mit Ex-FBI-Anwalt Andrew Weissmann: Trump soll Druck auf Rupert Murdochs Medien ausüben. David Ellison soll CNN übernehmen. FCC droht TV-Lizenzen. Melber: «Likely illegal» — aber noch nicht gerichtlich entschieden. Historischer Kontext: Nixon und die Washington Post, Reagan und die Fairness Doctrine.",
  criteria: {
    relevanz: 4, relevanzText: "Medienfreiheit als demokratisches Grundrecht. MSNBCs Analyse ist Pflichtlektüre für Medienfreiheits-Debatten.",
    quelltransparenz: 3, quelltransparenzText: "MSNBC verlinkt auf Sendungsausschnitt. Weissmanns Analyse ist gut dokumentiert, aber Primärquellen (FCC-Briefe) nicht direkt zugänglich.",
    faktenbasis: 3, faktenbasisText: "FCC-Drohungen bestätigt. Ellison/CNN-Übernahme ist Gerücht/Analyse, kein Fakt. Murdoch-Druck ist unbewiesene Behauptung.",
    einordnung: 4, einordnungText: "Melber liefert guten historischen Kontext (Nixon, Fairness Doctrine). Verfassungsrechtliche Einordnung mit anerkanntem Experten.",
    interessenkonflikte: 4, interessenkonfliktText: "MSNBC ist direkt betroffen. Wie CNN berichtet MSNBC über Drohungen gegen sich selbst — maximaler Interessenkonflikt."
  },
  biasTitle: "MSNBC — Mitte-links, starker Eigeninteresse-Effekt",
  biasAnalysis: "MSNBC berichtet akkurat und tiefgründig, aber als direkt betroffenes Medium ist die Neutralität strukturell begrenzt. Die Einordnung 'illegal' durch Weissmann ist Expertenmeinung, keine Tatsache. Fox News würde FCC-Aktivismus als legitime Medienaufsicht darstellen.",
  links: [
    {label: "MSNBC / YouTube", url: "https://www.youtube.com/watch?v=rOHdsEYXilc"}
  ]
},

"dax-hormus": {
  title: "Alle Augen auf Hormus: DAX −0,7% wöchentlich",
  source: "Tagesschau",
  bias: "Mitte-links (staatsnah DE)",
  biasClass: "centerleft",
  date: "13. März 2026",
  img: "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?w=900&q=80&auto=format&fit=crop",
  summary: "Hohe Ölpreise drücken die europäischen Börsen. DAX verlor in der Woche −0,7%. Dow Jones −1,6%. EZB-Zinserhöhungen werden wieder diskutiert — trotz konjunktureller Schwäche. Raiffeisen-Analystin: «Importierte Inflation» ist für Europa besonders problematisch, da Europa stärker von Nahost-Öl abhängig ist als die USA.",
  criteria: {
    relevanz: 4, relevanzText: "Direkte Marktauswirkungen des Iran-Kriegs gut dokumentiert. Relevant für Anleger und Wirtschaftspolitik.",
    quelltransparenz: 4, quelltransparenzText: "Tagesschau verlinkt Marktdaten und EZB-Statements. Raiffeisen-Zitat namentlich attribuiert.",
    faktenbasis: 4, faktenbasisText: "DAX-Zahlen verifizierbar. EZB-Diskussionen bestätigt. Ölabhängigkeits-These ist faktenbasiert.",
    einordnung: 4, einordnungText: "Solide Einordnung: Verbindet Ölpreis, Inflation, Zinsen und Börsen. Fehlt: Mittel- bis langfristige Szenarien.",
    interessenkonflikte: 2, interessenkonfliktText: "Tagesschau/ARD als öffentlich-rechtliches Medium ohne kommerzielle Anlageinteressen. Strukturell staatsnah."
  },
  biasTitle: "Tagesschau — Staatlich, sozialdemokratisch geprägt",
  biasAnalysis: "Tagesschau berichtet wirtschaftlich ausgewogen. Im Vergleich zu Handelsblatt (wirtschaftsliberal) oder FAZ (konservativ) betont Tagesschau eher soziale Konsequenzen von Marktturbulenzen. Aber keine wesentliche Verzerrung.",
  links: [
    {label: "Tagesschau Marktbericht", url: "https://www.tagesschau.de/wirtschaft/finanzen/marktberichte/marktbericht-dax-dow-notenbanken-geldpolitik-oel-100.html"}
  ]
},

"dws-prognose": {
  title: "DWS: Trotz Nahost — S&P 500-Ziel 2027: 7.500 Punkte",
  source: "DWS Marktausblick",
  bias: "Institutionell",
  biasClass: "state",
  date: "16. März 2026",
  img: "https://images.unsplash.com/photo-1590283603385-17ffb3a7f29f?w=900&q=80&auto=format&fit=crop",
  summary: "DWS-Strategen sehen trotz Nahost-Konflikt eine solide mittelfristige Perspektive für US-Aktien: S&P 500-Ziel 2027 bei 7.500 Punkten. Fed: 2 Zinssenkungen auf 3,25% erwartet. EZB stabil (Zinserhöhung nicht ausgeschlossen). US-Inflation 2026: 2,6%. KI-Investitionsimpulse stützen US-Technologieaktien. Eurozone besonders energieexponiert.",
  criteria: {
    relevanz: 4, relevanzText: "Institutionelle Prognosen von DWS (Deutsche Bank Asset Management) sind marktrelevant und werden von professionellen Anlegern beachtet.",
    quelltransparenz: 4, quelltransparenzText: "DWS publiziert Marktausblicke transparent. Annahmen explizit dargestellt.",
    faktenbasis: 3, faktenbasisText: "Prognosen sind naturgemäss unsicher. DWS-Modellannahmen nachvollziehbar, aber 2027-Ziele spekulativ.",
    einordnung: 3, einordnungText: "Institutionelle Perspektive ohne explizite politische Wertung. Fehlt: Alternative Szenarien (What if Hormus bleibt blockiert?).",
    interessenkonflikte: 3, interessenkonfliktText: "DWS ist Asset Manager — hat kommerzielles Interesse daran, Anleger investiert zu halten. Bullische Prognosen stützen das eigene Geschäftsmodell."
  },
  biasTitle: "DWS — Institutionell, kommerziell interessiert",
  biasAnalysis: "Asset-Manager-Prognosen sind systematisch zu optimistisch — wer pessimistisch ist, rät zum Rückzug aus dem Markt (und verliert Kundenvermögen). DWS hat ein strukturelles Interesse an positiven Ausblicken. Die Analyse ist dennoch wertvoll als Indikator für professionellen Konsens.",
  links: [
    {label: "DWS Marktausblick", url: "https://www.dws.de/informieren/maerkte/marktausblick/markt-makro/"}
  ]
},

"ki-modelle": {
  title: "12 neue KI-Modelle in 7 Tagen — März-Flut",
  source: "Dr. Web",
  bias: "Tech-Presse",
  biasClass: "center",
  date: "15. März 2026",
  img: "https://images.unsplash.com/photo-1677442135703-1787eea5ce01?w=900&q=80&auto=format&fit=crop",
  summary: "GPT-5.4 mit 1,05 Millionen Token-Fenster und −33% weniger Fehler. Alibaba Qwen 3.5 Small (9 Milliarden Parameter) schlägt 13-mal grössere Modelle und läuft auf einem Smartphone. LTX 2.3 als Open-Source-4K-Video-Generator. Die KI-Modell-Erscheinungsrate hat 2026 eine neue Dimension erreicht: Wöchentliche Releases statt monatliche.",
  criteria: {
    relevanz: 3, relevanzText: "Relevant für Tech-affine Leser und Investoren. Gesellschaftlich wichtig, aber nicht Breaking News in Kriegszeiten.",
    quelltransparenz: 3, quelltransparenzText: "Dr. Web verlinkt auf Entwickler-Quellen. Modell-Specs direkt verifizierbar.",
    faktenbasis: 4, faktenbasisText: "Technische Spezifikationen verifizierbar. −33% Fehler-Behauptung ist OpenAI-interne Messung, nicht unabhängig bestätigt.",
    einordnung: 3, einordnungText: "Gute Übersicht. Fehlt: Gesellschaftliche Einordnung — was bedeuten diese Modelle für Arbeit, Bildung, Demokratie?",
    interessenkonflikte: 2, interessenkonfliktText: "Dr. Web ist Tech-affines Medium ohne direkte Interessenkonflikte zu den beschriebenen Unternehmen."
  },
  biasTitle: "Dr. Web — Tech-enthusiastisch, unkritisch",
  biasAnalysis: "Tech-Publikationen neigen dazu, KI-Fortschritte enthusiastisch zu berichten, ohne kritische gesellschaftliche Folgeanalyse. Die Berichterstattung ist sachlich korrekt, aber die gesellschaftlichen Risiken (Jobverluste, Deepfakes, KI-gestützte Kriegsführung) bleiben unerwähnt.",
  links: [
    {label: "Dr. Web — 12 KI-Modelle", url: "https://www.drweb.de/12-neue-ki-modelle-in-einer-woche-willkommen-in-2026/"}
  ]
},

"gemini-nutzer": {
  title: "Google Gemini: 750 Mio. Nutzer — Alphabet überholt OpenAI",
  source: "Reuters",
  bias: "Zentrum",
  biasClass: "center",
  date: "Februar/März 2026",
  img: "https://images.unsplash.com/photo-1573804633927-bfcbcd909acd?w=900&q=80&auto=format&fit=crop",
  summary: "Google Gemini 3.0 erreicht 750 Millionen Nutzer. Alphabets Cloud-Segment wuchs um +48% in Q4 2025. $185 Milliarden Capex-Plan für 2026. Wall Street sieht Alphabet als KI-Leader. Meta «Avocado» wurde auf Mai verschoben — erreicht das Gemini-3.0-Niveau nicht. OpenAI kämpft mit der Konkurrenz aus mehreren Richtungen gleichzeitig.",
  criteria: {
    relevanz: 3, relevanzText: "Relevant für Tech-Investoren und KI-Beobachter. Zeigt Machtverhältnisse im KI-Markt.",
    quelltransparenz: 5, quelltransparenzText: "Reuters ist Nachrichtenagentur mit strengen Quellenstandards. Direkte Zitate aus Google-Quartalsbericht.",
    faktenbasis: 4, faktenbasisText: "Alphabet-Zahlen sind im Quartalsbericht verifizierbar. 750 Mio. Nutzer: Google-Selbstauskunft.",
    einordnung: 3, einordnungText: "Reuters liefert Fakten, wenig Analyse. Gesellschaftliche Konsequenzen von Google-KI-Dominanz fehlen.",
    interessenkonflikte: 2, interessenkonfliktText: "Reuters hat strukturell wenige Interessenkonflikte bei Tech-Berichterstattung. Agenturnews sind sachlich, aber oft unkritisch."
  },
  biasTitle: "Reuters — Agenturstil, faktenorientiert",
  biasAnalysis: "Reuters ist eine der vertrauenswürdigsten Nachrichtenagenturen weltweit. Berichterstattung ist sachlich und quellenorientiert. Fehlt: kritische Perspektive auf Alphabets Marktdominanz, Kartellrisiken, Datenschutzfragen.",
  links: [
    {label: "Reuters — Alphabet KI", url: "https://www.reuters.com/business/google-goes-laggard-leader-it-pulls-ahead-openai-with-stellar-ai-growth-2026-02-05/"}
  ]
},

"openai-funding": {
  title: "OpenAI: $110 Mrd. Finanzierung — Amazon, Nvidia, SoftBank",
  source: "Mean CEO",
  bias: "Tech-freundlich",
  biasClass: "right",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=900&q=80&auto=format&fit=crop",
  summary: "OpenAI schliesst die bislang grösste private KI-Finanzierungsrunde ab: $110 Milliarden von Amazon, Nvidia und SoftBank. $100 Milliarden davon für AWS-Infrastruktur-Kooperation. Anwendungsfelder: Energie, Fintech, Logistik. Das Gesamtvolumen übersteigt den gesamten Schweizer Bundeshaushalt.",
  criteria: {
    relevanz: 3, relevanzText: "Wichtig für KI-Ökosystem und Tech-Investoren. Zeigt Kapitalkonzentration in KI.",
    quelltransparenz: 2, quelltransparenzText: "Mean CEO ist ein Blog/Newsletter, kein Leitmedium. Quellenangaben zu $110 Mrd. nicht direkt verifizierbar.",
    faktenbasis: 3, faktenbasisText: "Finanzierungsrunde plausibel und von anderen Quellen grob bestätigt. Genaue Zahlen sollten mit Bloomberg/FT verifiziert werden.",
    einordnung: 2, einordnungText: "Blog-Stil: Enthusiastisch, wenig kritisch. Gesellschaftliche Konsequenzen der Kapitalkonzentration in einer privaten Firma fehlen.",
    interessenkonflikte: 2, interessenkonfliktText: "Mean CEO ist tech-freundliches Medium ohne explizite Interessenkonflikte, aber mit positiver Grundhaltung zu KI-Investitionen."
  },
  biasTitle: "Mean CEO — Tech-enthusiastisch, unkritisch",
  biasAnalysis: "Tech-Blogs und KI-fokussierte Newsletter berichten über Investmentrunden fast ausschliesslich positiv — entspricht der Zielgruppe (Gründer, Investoren, Tech-Interessierte). Für kritische Analyse sollte man Bloomberg, FT oder MIT Technology Review heranziehen.",
  links: [
    {label: "Mean CEO — OpenAI News", url: "https://blog.mean.ceo/open-ai-news-march-2026/"}
  ]
},

"secular-talk-verliert": {
  title: "Ex-Verteidigungsminister: USA verlieren den Iran-Krieg",
  source: "Secular Talk / YouTube",
  bias: "Links-progressiv",
  biasClass: "left",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1587614382346-4ec70e388b28?w=900&q=80&auto=format&fit=crop",
  summary: "Kyle Kulinski interviewt Prof. John Mearsheimer (University of Chicago): Ein hochrangiger ehemaliger Verteidigungsminister sagt offen, die USA werden den Iran-Krieg verlieren. Fehlende klare Kriegsziele, das unlösbare Hormus-Problem, Irans Fähigkeit zum asymmetrischen Langzeitkrieg. MAGA-Koalition spaltet sich: «No more foreign wars» war ein Kernversprechen Trumps.",
  criteria: {
    relevanz: 4, relevanzText: "Mearsheimer ist einer der renommiertesten Geopolitik-Analysten der USA. Seine Einschätzung hat erhebliches Gewicht.",
    quelltransparenz: 4, quelltransparenzText: "Interview mit namentlich genanntem, akademisch anerkanntem Experten. Klare Quellenlage.",
    faktenbasis: 3, faktenbasisText: "Mearsheimers Einschätzung ist geopolitische Analyse, kein empirischer Fakt. Historische Parallelen (Vietnam, Irak) sind belegt.",
    einordnung: 3, einordnungText: "Kulinski ist kein neutraler Moderator — er teilt Mearsheimers Perspektive. Gegenposition nicht vertreten.",
    interessenkonflikte: 3, interessenkonfliktText: "Secular Talk ist links-progressiver Kanal. Mearsheimer ist Realist und bekannt anti-interventionistisch. Beide teilen die Grundhaltung."
  },
  biasTitle: "Secular Talk — Links-progressiv, anti-interventionistisch",
  biasAnalysis: "Kyle Kulinski ist einer der prominentesten linken Podcast-Moderatoren der USA. Die Auswahl von Mearsheimer als Gast ist kein Zufall — Mearsheimer ist der akademische Experte, der am besten zur links-progressiven Anti-Kriegs-Haltung passt. Eine konservative Perspektive würde einen Militärstrategen einladen, der US-Kriegsziele verteidigt.",
  links: [
    {label: "YouTube — Secular Talk", url: "https://www.youtube.com/watch?v=WS9xyCkAZv0"}
  ]
},

"colbert-bomb-fun": {
  title: "Trump: Ich bomb Iran «just for fun» — Hegseth will Kapitulation",
  source: "Late Show with Stephen Colbert",
  bias: "Satire/links-liberal",
  biasClass: "satire",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1598515214211-89d3c73ae83b?w=900&q=80&auto=format&fit=crop",
  summary: "Colbert präsentiert eine Satire-Montage zu Trumps NBC-Interview, in dem Trump sagte, er habe Kharg «just for fun» ein paar mal mehr bombardiert. Pete Hegseth forderte offenbar in einem abgehörten Gespräch Irans «terms of surrender». Colbert kombiniert reale Zitate mit satirischer Einordnung.",
  criteria: {
    relevanz: 2, relevanzText: "Als Satire primär Unterhaltung. Trotzdem: Satire zeigt echte Aussagen Trumps in einem anderen Licht und erreicht junge Zielgruppen.",
    quelltransparenz: 3, quelltransparenzText: "Colbert zitiert aus dokumentierten Quellen (NBC-Interview). Satirische Rahmung klar erkennbar.",
    faktenbasis: 2, faktenbasisText: "Zitate aus realen Interviews. Satirische Übertreibung muss als solche erkannt werden.",
    einordnung: 2, einordnungText: "Satire ist keine neutrale Einordnung. Aber Satire erfüllt eine demokratische Funktion: Macht zum Lachen bringen und kritisch hinterfragen.",
    interessenkonflikte: 2, interessenkonfliktText: "Colbert ist explizit links-liberal. CBS hat kommerzielle Interessen. Late-Night-Format ist strukturell anti-konservativ."
  },
  biasTitle: "Late Show — Satire, demokratisch-funktional",
  biasAnalysis: "Satire ist kein Journalismus und sollte nicht als solcher konsumiert werden. Aber Colbert, Kimmel und Co. erfüllen eine wichtige demokratische Funktion: Sie machen Mächtige lächerlich und sprechen politisierte Jungwähler an. Vollständig zu ignorieren wäre ein Fehler — aber als Primärquelle zu nutzen ebenfalls.",
  links: [
    {label: "YouTube — Colbert", url: "https://www.youtube.com/watch?v=EegiHAKC8qM"}
  ]
},

"meidas-top-official": {
  title: "Trump PANICS: Top-Official tritt wegen Krieg zurück",
  source: "MeidasTouch",
  bias: "Links-liberal",
  biasClass: "left",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1529107386315-e1a2ed48a620?w=900&q=80&auto=format&fit=crop",
  summary: "Ben Meiselas berichtet über einen hochrangigen Regierungsbeamten, der wegen des Iran-Kriegs zurückgetreten ist. Wachsender interner Druck auf Trump aus dem eigenen Lager. Meidas argumentiert: Der Rücktritt zeigt, dass der Krieg intern als Fehler betrachtet wird.",
  criteria: {
    relevanz: 3, relevanzText: "Interne Regierungsdynamiken sind wichtig, aber MeidasTouch's Einordnung ist stark politisch gefärbt.",
    quelltransparenz: 2, quelltransparenzText: "Rücktritts-Behauptung ohne klar benannte Primärquelle. MeidasTouch macht häufig reisserische Behauptungen ohne vollständige Belege.",
    faktenbasis: 2, faktenbasisText: "Rücktritt plausibel, aber ohne vollständige Verifikation. MeidasTouch hat Tendenz zur Übertreibung.",
    einordnung: 2, einordnungText: "Stark parteiische Rahmung. 'Trump PANICS' ist keine journalistische Einordnung.",
    interessenkonflikte: 3, interessenkonfliktText: "MeidasTouch ist explizit anti-trumpische Aktivisten-Media. Alle Inhalte dienen dem Ziel, Trump zu schädigen."
  },
  biasTitle: "MeidasTouch — Aktivisten-Media, nicht Journalismus",
  biasAnalysis: "MeidasTouch ist keine journalistische Organisation im traditionellen Sinne — es ist ein demokratisch ausgerichtetes Medien-Activism-Projekt. Ben Meiselas ist Anwalt, nicht Journalist. Die Inhalte sind für politische Mobilisierung gemacht, nicht für objektive Information. Mit dieser Einordnung ist MeidasTouch wertvoll als Spiegel des linken Diskurses — aber nicht als primäre Informationsquelle.",
  links: [
    {label: "YouTube — MeidasTouch", url: "https://www.youtube.com/watch?v=BG0jOcGHj8Y"}
  ]
},

"predictive-gametheory": {
  title: "Game Theory #9: Der US-Iran-Krieg — Prof. Jiang Xueqin",
  source: "Predictive History / YouTube",
  bias: "Akademisch/neutral",
  biasClass: "mixed",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1534972195531-d756b9bfa9f2?w=900&q=80&auto=format&fit=crop",
  summary: "Prof. Jiang Xueqin (Yale/Singapur) analysiert den Iran-Konflikt aus spieltheoretischer und historisch-analytischer Perspektive. 4,1 Millionen Views. Jiang argumentiert, die USA unterschätzen Irans Resilienz systematisch. Geopolitische Langzeitfolgen für die China-Taiwan-Dynamik werden detailliert analysiert.",
  criteria: {
    relevanz: 4, relevanzText: "Seltene nicht-westliche akademische Perspektive auf den Konflikt mit hoher Reichweite und Tiefe.",
    quelltransparenz: 4, quelltransparenzText: "Akademiker mit institutioneller Zugehörigkeit (Yale). Methodologisch transparent (Spieltheorie explizit).",
    faktenbasis: 4, faktenbasisText: "Akademische Argumentation mit historischen Belegen. Prognosen klar als solche markiert.",
    einordnung: 5, einordnungText: "Ausgezeichnete Einordnung: Verbindet Spieltheorie, Geopolitik und Geschichte. Schwäche: akademische Distanz kann politische Realität ausblenden.",
    interessenkonflikte: 2, interessenkonfliktText: "Als chinesisch-kanadischer Forscher bringt Jiang eine nicht-westliche Perspektive. Möglicher Bias: China-Taiwan-Analyse aus chinesisch-kanadischer Sicht."
  },
  biasTitle: "Predictive History — Akademisch, nicht-westliche Perspektive",
  biasAnalysis: "Predictive History ist der qualitativ stärkste Kanal in diesem Feed. Jiang bietet echte analytische Tiefe ohne offensichtliche politische Agenda. Die nicht-westliche Perspektive ist eine wertvolle Ergänzung zu US- und CH-zentrierter Berichterstattung. Empfehlung: Bei diesem Video besonders auf die China-Implikationen achten.",
  links: [
    {label: "YouTube — Predictive History", url: "https://www.youtube.com/watch?v=jIS2eB-rGv0"}
  ]
},

"secular-mearsheimer": {
  title: "Prof. Mearsheimer: Die dunkle Wahrheit, die Trump verbirgt",
  source: "Secular Talk / YouTube",
  bias: "Links-progressiv",
  biasClass: "left",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1587614382346-4ec70e388b28?w=900&q=80&auto=format&fit=crop",
  summary: "Kyle Kulinski interviewt Mearsheimer erneut: Strukturelle Gründe, warum die USA den Iran-Krieg verlieren werden. Keine klaren Kriegsziele definiert. Hormus-Problem ohne militärische Lösung. Iran kann einen asymmetrischen Krieg über Jahre führen, ohne zu kapitulieren.",
  criteria: {
    relevanz: 4, relevanzText: "Mearsheimers realist-geopolitische Analyse ist substanziell. Relevant für strategische Debatte.",
    quelltransparenz: 4, quelltransparenzText: "Bekannter Akademiker mit nachprüfbarer Publikationsliste. Argumente transparent dargelegt.",
    faktenbasis: 3, faktenbasisText: "Geopolitische Einschätzung — nicht empirisch verifizierbar, aber theoretisch fundiert.",
    einordnung: 3, einordnungText: "Einseitig: Kulinski teilt Mearsheimers Position. Gegenstimmen nicht präsentiert.",
    interessenkonflikte: 3, interessenkonfliktText: "Kulinski ist politischer Aktivist, nicht Journalist. Mearsheimer ist bekannt anti-interventionistisch."
  },
  biasTitle: "Secular Talk — Links-progressiv, anti-interventionistisch",
  biasAnalysis: "Mearsheimers Analyse ist akademisch wertvoll und sollte bekannt sein. Aber Kulinski als Moderator filtet und rahmt die Argumente durch seine politische Linse. Mearsheimers Originalvorlesungen (YouTube: Uni Chicago) bieten dieselbe Analyse ohne politischen Filter.",
  links: [
    {label: "YouTube — Secular Talk Mearsheimer", url: "https://www.youtube.com/watch?v=t_RIYHkzcAM"}
  ]
},

"tyt-maga": {
  title: "Trump schmilzt wegen Iran-Krieg zusammen",
  source: "The Young Turks / YouTube",
  bias: "Links-progressiv",
  biasClass: "left",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1529107386315-e1a2ed48a620?w=900&q=80&auto=format&fit=crop",
  summary: "TYT analysiert, wie die MAGA-Koalition durch den Iran-Krieg gespalten wird. «No more foreign wars» war ein Kernversprechen — Megyn Kelly und Joe Rogan wenden sich gegen den Krieg. Trumps Midterm-Risiko wächst täglich. Wettmärkte: 50/50 Demokraten vs. Republikaner.",
  criteria: {
    relevanz: 3, relevanzText: "US-Innenpolitik und MAGA-Dynamiken sind wichtig, aber TYT's Einordnung ist stark gefärbt.",
    quelltransparenz: 2, quelltransparenzText: "TYT referenziert Wettmärkte und Rogan/Kelly-Aussagen, ohne direkte Quellenlinks.",
    faktenbasis: 3, faktenbasisText: "Wettmarkt-Daten verifizierbar. Rogan/Kelly-Aussagen bestätigt. 'Trumps Koalition spaltet sich' ist Interpretation.",
    einordnung: 2, einordnungText: "TYT framt alle Entwicklungen als Trump-Niederlage. Selektive Faktenauswahl.",
    interessenkonflikte: 3, interessenkonfliktText: "TYT ist explizit demokratisch-progressives Medium. Alle Inhalte haben das Ziel, die Rechte zu schwächen."
  },
  biasTitle: "The Young Turks — Links-progressiv, partisan",
  biasAnalysis: "TYT ist das älteste progressive Internet-Nachrichtenformat der USA. Cenk Uygur und Ana Kasparian sind explizit politisch. Der Wert des Formats liegt im linken Diskurs-Spiegel, nicht in neutraler Information. Eine MAGA-Sichtweise auf denselben Sachverhalt wäre diametral entgegengesetzt.",
  links: [
    {label: "YouTube — Young Turks", url: "https://www.youtube.com/watch?v=HdM6sNMRYmQ"}
  ]
},

"btc-midterms": {
  title: "Trump erhält Albtraum-Nachrichten inmitten des Iran-Kriegs",
  source: "Brian Tyler Cohen / YouTube",
  bias: "Links-liberal",
  biasClass: "left",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=900&q=80&auto=format&fit=crop",
  summary: "Brian Tyler Cohen: Wettmärkte zeigen 50/50 für Demokraten und Republikaner bei den Midterms 2026. Trump-eigene Wähler wenden sich ab. Ölpreise treffen gerade die MAGA-Wähler am stärksten — ländliche Gebiete mit hohem Benzin-Verbrauch. Innere Partei-Spaltung eskaliert.",
  criteria: {
    relevanz: 3, relevanzText: "Midterm-Dynamiken sind politisch relevant. Ölpreis als MAGA-Problem ist interessante These.",
    quelltransparenz: 2, quelltransparenzText: "Wettmärkte zitiert, aber ohne direkte Links. Selektive Faktenauswahl.",
    faktenbasis: 3, faktenbasisText: "Wettmarkt-50/50 plausibel. These, dass Ölpreise MAGA-Wähler stärker treffen, ist empirisch prüfbar.",
    einordnung: 2, einordnungText: "Stark parteiisch. Jede Entwicklung wird als Trump-Niederlage interpretiert.",
    interessenkonflikte: 3, interessenkonfliktText: "BTC ist explizit anti-trumpisches Medienformat ohne journalistische Neutralitätsansprüche."
  },
  biasTitle: "Brian Tyler Cohen — Links-liberal, aktivistisch",
  biasAnalysis: "Cohen produziert inhaltsreich, aber mit dezidiert demokratischer Parteinahme. Für faktische Hintergrundinformation zu US-Wahlmärkten sind FiveThirtyEight, Polymarket oder Nate Silver besser geeignet.",
  links: [
    {label: "YouTube — Brian Tyler Cohen", url: "https://www.youtube.com/watch?v=U1il4q9-AgY"}
  ]
},

"pakman-danger": {
  title: "Trump war noch nie so gefährlich",
  source: "David Pakman Show / YouTube",
  bias: "Links-liberal",
  biasClass: "left",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=900&q=80&auto=format&fit=crop",
  summary: "David Pakman: Die Kombination aus Iran-Krieg, Zensurversuchen und systematischer Verfassungsunterwanderung ergibt ein historisch einmaliges Gefährdungsszenario für die US-Demokratie. «Declaring victory when you're losing is a bad idea.» Pakman analysiert Parallelen zu historischen Demokratieabbau-Mustern.",
  criteria: {
    relevanz: 3, relevanzText: "Demokratiepolitisch wichtige Fragen, aber Pakman's Rahmen ist stark wertend.",
    quelltransparenz: 3, quelltransparenzText: "Pakman zitiert dokumentierbare Ereignisse, deutet sie aber konsistent als Demokratiegefährdung.",
    faktenbasis: 3, faktenbasisText: "Einzelereignisse (FCC, Zolldrohungen, Krieg) faktisch korrekt. Gesamtthese 'historisch gefährlichste Trump-Phase' ist Werturteil.",
    einordnung: 3, einordnungText: "Pakman ist analytischer als TYT oder BTC. Bezieht sich auf historische Parallelen (Ungarn, Türkei). Gegenstimmen fehlen.",
    interessenkonflikte: 3, interessenkonfliktText: "Pakman ist explizit demokratisch, aber betont Unabhängigkeit von beiden Parteien. Progressiver als zentrist."
  },
  biasTitle: "David Pakman — Links-liberal, analytischer Stil",
  biasAnalysis: "Pakman ist einer der analytischsten linken YouTuber — er unterscheidet zwischen Fakten und Meinungen deutlicher als TYT oder BTC. Die Grundhaltung ist dennoch klar links. Sein Wert liegt im systematischen Aufzeigen demokratischer Gefährdungsmuster — auch wenn die Selektion einseitig ist.",
  links: [
    {label: "YouTube — David Pakman", url: "https://www.youtube.com/watch?v=Wz0kJnklPn4"}
  ]
},

"meidas-live": {
  title: "LIVE: Trump versagt kläglich im Iran-Krieg — 3/16/26",
  source: "MeidasTouch / YouTube",
  bias: "Links-liberal",
  biasClass: "left",
  date: "16. März 2026",
  img: "https://images.unsplash.com/photo-1593508512255-86ab42a8e620?w=900&q=80&auto=format&fit=crop",
  summary: "Ben Meiselas mit 232.000 Views in einem Live-Stream zu Trumps Iran-Kriegsführung. Top-Official-Rücktritt. Wachsender Kongress-Druck. Meidas-Filmproduktion deckt Kriegsfehler auf. Analyse des politischen Schadens für Trumps zweite Amtszeit.",
  criteria: {
    relevanz: 2, relevanzText: "MeidasTouch-Livestreams haben politische Mobilisierungsfunktion, aber geringen journalistischen Nachrichtenwert.",
    quelltransparenz: 1, quelltransparenzText: "Livestream-Format mit wenig Quellenangaben. 'Meidas-Film deckt auf' ohne klare Beschreibung.",
    faktenbasis: 2, faktenbasisText: "Gemisch aus bestätigten Fakten und Interpretation. Reisserische Titel ('kläglich versagt') sind Meinung.",
    einordnung: 1, einordnungText: "Keine neutrale Einordnung. Aktivisten-Media.",
    interessenkonflikte: 4, interessenkonfliktText: "MeidasTouch wurde mit dem expliziten Ziel gegründet, Trump zu schaden. Starker struktureller Bias."
  },
  biasTitle: "MeidasTouch — Aktivisten-Media, nicht Journalismus",
  biasAnalysis: "MeidasTouch ist das transparenteste Beispiel für Aktivisten-Media in diesem Feed: explizit anti-Trump, keine Neutralitätsansprüche. Der Wert liegt im Verständnis des linken Aktivismus-Diskurses, nicht in der Information über Ereignisse selbst.",
  links: [
    {label: "YouTube — MeidasTouch Live", url: "https://www.youtube.com/watch?v=VKnSwSFiLA8"}
  ]
},

"msnbc-booker-yt": {
  title: "Sen. Booker: Demokraten erzwingen War-Powers-Abstimmungen",
  source: "MSNBC / Rachel Maddow",
  bias: "Mitte-links",
  biasClass: "centerleft",
  date: "17. März 2026",
  img: "https://images.unsplash.com/photo-1541872703-74c5e44368f9?w=900&q=80&auto=format&fit=crop",
  summary: "Maddow/Booker: Demokraten reichen War Powers Resolutions ein, um den Senat zu blockieren bis Trump Rechenschaft über Exitstrategie ablegt. Verfassungsrechtliche Frage: Kann Trump unilateral Krieg führen? 60-Tage-Regel des War Powers Act verletzt?",
  criteria: {
    relevanz: 4, relevanzText: "Verfassungsrechtlich und demokratiepolitisch hoch relevant.",
    quelltransparenz: 4, quelltransparenzText: "MSNBC-Interview mit direkten Zitaten. Primärquelle klar.",
    faktenbasis: 4, faktenbasisText: "War Powers Act klar dokumentiert. Bookers Aussagen sind direkte Zitate.",
    einordnung: 4, einordnungText: "Gute rechtliche Einordnung. Fehlt: republikanische Perspektive auf War Powers.",
    interessenkonflikte: 3, interessenkonfliktText: "MSNBC ist direkt betroffen von FCC-Drohungen — sympathisiert strukturell mit demokratischen Kritikern."
  },
  biasTitle: "MSNBC — Verfassungsschutz-Narrativ",
  biasAnalysis: "MSNBC rahmt War Powers Resolutions als Verfassungsschutz — legitim aus demokratischer Perspektive. Republikanische Sicht: Demokraten nutzen War Powers als politisches Obstruktionswerkzeug. Beide Perspektiven sind legitim.",
  links: [
    {label: "YouTube — MSNBC Maddow/Booker", url: "https://www.youtube.com/watch?v=CG2J3b7PFoM"}
  ]
},

"colbert-nato-hormus": {
  title: "Verbündete passen beim Iran-Krieg — MarineTraffic zeigt Hormus",
  source: "Late Show with Stephen Colbert",
  bias: "Satire/links-liberal",
  biasClass: "satire",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1534183001804-b82a10dfecce?w=900&q=80&auto=format&fit=crop",
  summary: "Colbert über NATO-Verweigerung: «Everybody passed.» Satirische Analyse der Hormus-Blockade anhand von MarineTraffic-Echtzeitdaten. Standup-Routine kombiniert mit echten Datenschnipseln und politischer Einordnung. Zeigt, wie Satire mit journalistischen Mitteln arbeiten kann.",
  criteria: {
    relevanz: 2, relevanzText: "Als Satire unterhaltsam und demokratisch funktional. Kein Nachrichtenwert im journalistischen Sinne.",
    quelltransparenz: 3, quelltransparenzText: "MarineTraffic-Daten sind verifizierbar. Satirische Rahmung klar erkennbar.",
    faktenbasis: 2, faktenbasisText: "Fakten korrekt eingestreut. Satirische Übertreibung muss erkannt werden.",
    einordnung: 2, einordnungText: "Satire ist kein Journalismus.",
    interessenkonflikte: 2, interessenkonfliktText: "CBS/Colbert ist kommerziell und links-liberal. Late-Night-Format strukturell kritisch gegenüber Konservativen."
  },
  biasTitle: "Late Show — Demokratisch-liberale Satire",
  biasAnalysis: "Colbert ist der intellektuellste der Late-Night-Hosts und arbeitet regelmässig mit echten Datensätzen. Das macht seine Satire informativer als Kimmel oder Fallon. Dennoch: Satire ist keine Nachricht.",
  links: [
    {label: "YouTube — Colbert NATO", url: "https://www.youtube.com/watch?v=3ZiRkfHzPRg"}
  ]
},

"kimmel-epstein": {
  title: "Trump lenkt von Epstein mit Iran-Krieg ab — MAGA-Reaktionen",
  source: "Jimmy Kimmel Live",
  bias: "Satire/links-liberal",
  biasClass: "satire",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1592609931041-40265b692757?w=900&q=80&auto=format&fit=crop",
  summary: "Kimmel: «Trump started a war to change the subject from Epstein.» Woche 3 des Kriegs — Trump hatte ihn nach einer Stunde für gewonnen erklärt. MAGA-Basis-Reaktionen eingespielt. Satirische Einordnung des Ablenkungsmanöver-Narrativs.",
  criteria: {
    relevanz: 2, relevanzText: "Satirisch unterhaltend. Das Epstein-Ablenkungs-Narrativ ist politisch verbreitet, aber unbewiesen.",
    quelltransparenz: 1, quelltransparenzText: "Satirisches Format ohne Quellenangaben.",
    faktenbasis: 1, faktenbasisText: "Kimmel präsentiert politische Behauptungen als Comedy. Epstein-Ablenkungsthese ist unbewiesen.",
    einordnung: 1, einordnungText: "Satire, keine journalistische Einordnung.",
    interessenkonflikte: 2, interessenkonfliktText: "Kimmel ist kommerzielles Entertainment, explizit links-liberal."
  },
  biasTitle: "Jimmy Kimmel Live — Unterhaltungs-Satire",
  biasAnalysis: "Kimmel ist weniger politisch analytisch als Colbert, dafür breiter erreichbar. Die Epstein-Ablenkungs-These ist ein linkes Narrativ ohne Beweise — aber als Satire-Rahmen legitim. Für faktische Information ist Kimmel keine geeignete Quelle.",
  links: [
    {label: "YouTube — Kimmel Epstein", url: "https://www.youtube.com/watch?v=41zwxsvPW-w"}
  ]
},

"kimmel-desaster": {
  title: "Trump: absolutes Desaster — Iran plant Angriff auf Kalifornien",
  source: "Jimmy Kimmel Live",
  bias: "Satire/links-liberal",
  biasClass: "satire",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1593508512255-86ab42a8e620?w=900&q=80&auto=format&fit=crop",
  summary: "Kimmel: Oscars-Recap kombiniert mit Iran-Woche-3-Update. «Everything is a great success.» Iranische Drohung gegen die US-Westküste satirisch eingeordnet. Standup-Routine über Trumps widersprüchliche Aussagen in einer Woche.",
  criteria: {
    relevanz: 1, relevanzText: "Reine Unterhaltung mit politischem Rahmen.",
    quelltransparenz: 1, quelltransparenzText: "Satirisches Format.",
    faktenbasis: 1, faktenbasisText: "Satirische Übertreibungen dominieren. Iranische Westküsten-Drohung wurde medial verbreitet, ist aber unklar.",
    einordnung: 1, einordnungText: "Satire.",
    interessenkonflikte: 2, interessenkonfliktText: "Kommerzielles Entertainment, links-liberal."
  },
  biasTitle: "Jimmy Kimmel Live — Unterhaltungs-Satire",
  biasAnalysis: "Kimmels Stärke ist das populäre Breitenpublikum. Politisch wenig differenziert, aber Reichweite ist Faktor: Kimmel erreicht Wähler, die sonst keine Nachrichtenformate konsumieren.",
  links: [
    {label: "YouTube — Kimmel Desaster", url: "https://www.youtube.com/watch?v=o8iGulIQtQQ"}
  ]
},

"colbert-iran-fist": {
  title: "Irans neuer «Iron Fist» — Trump: unwürdige Iran-Berichterstattung",
  source: "Late Show with Stephen Colbert",
  bias: "Satire/links-liberal",
  biasClass: "satire",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1598515214211-89d3c73ae83b?w=900&q=80&auto=format&fit=crop",
  summary: "Colbert über Mojtaba Khamenei als neuem Obersten Führer («Iron Fist»). Trump greift Late-Night-Moderatoren an — FCC-Drohung gegen TV-Sender satirisch eingeordnet. Colbert: «Thank you, Mr. President, for the material.»",
  criteria: {
    relevanz: 2, relevanzText: "Die FCC-Drohungen gegen Late Night sind journalistisch relevant — das Satirik-Format macht sie zugänglich.",
    quelltransparenz: 2, quelltransparenzText: "Echte FCC-Drohungen mit satirischer Verpackung.",
    faktenbasis: 2, faktenbasisText: "FCC-Fakten korrekt. Satirische Rahmung muss erkannt werden.",
    einordnung: 2, einordnungText: "Satire als demokratische Funktion — Mächtigen mit Lachen begegnen.",
    interessenkonflikte: 3, interessenkonfliktText: "Colbert ist direkt durch FCC-Drohungen bedroht — berichtet über eigene Situation als Satire."
  },
  biasTitle: "Late Show — Satire bei Eigenbetroffenheit",
  biasAnalysis: "Interessant: Colbert berichtet satirisch über Drohungen, die gegen ihn selbst gerichtet sind. Das ist demokratisch wertvoll, aber journalistisch ist der Eigeninteresse-Effekt maximal.",
  links: [
    {label: "YouTube — Colbert Iron Fist", url: "https://www.youtube.com/watch?v=hdgFxZ6J5Wo"}
  ]
},

"colbert-shellfish": {
  title: "Trump sagt: Krieg ist vorbei — Hegseth will Shellfish-Splurge",
  source: "Late Show with Stephen Colbert",
  bias: "Satire/links-liberal",
  biasClass: "satire",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1527866959252-deab85ef7d1b?w=900&q=80&auto=format&fit=crop",
  summary: "Colbert: Trump erklärt den Iran-Krieg für beendet — der Krieg läuft aber noch. Hegseth-Spesenskandal: Angebliche Luxusessen auf Regierungskosten. Satirische Zusammenfassung von Widersprüchen zwischen Trumps öffentlichen Aussagen und der militärischen Realität.",
  criteria: {
    relevanz: 2, relevanzText: "Hegseth-Spesenskandal hat Nachrichtenwert. Trumps falsche Kriegsende-Erklärung ebenfalls. Satirische Verpackung macht es zugänglicher.",
    quelltransparenz: 2, quelltransparenzText: "Hegseth-Spensenvorwürfe aus anderen Quellen bestätigt. Satirisches Format.",
    faktenbasis: 2, faktenbasisText: "Faktenbasis vorhanden, aber satirisch verpackt.",
    einordnung: 2, einordnungText: "Satire-Einordnung: demokratisch wertvoll, journalistisch begrenzt.",
    interessenkonflikte: 2, interessenkonfliktText: "CBS/Colbert kommerziell und links-liberal."
  },
  biasTitle: "Late Show — Satire mit echtem Nachrichtenkern",
  biasAnalysis: "Dieser Colbert-Clip hat einen echten Nachrichtenkern (Hegseth-Spensenvorwürfe, falsche Kriegsende-Erklärung). Das macht ihn journalistisch relevanter als reine Comedy-Clips.",
  links: [
    {label: "YouTube — Colbert Shellfish", url: "https://www.youtube.com/watch?v=5zv2WYrK0yg"}
  ]
},

"kimmel-award": {
  title: "Trumps gemischte Botschaften über Iran — er bekommt einen Preis",
  source: "Jimmy Kimmel Live",
  bias: "Satire/links-liberal",
  biasClass: "satire",
  date: "März 2026",
  img: "https://images.unsplash.com/photo-1592609931041-40265b692757?w=900&q=80&auto=format&fit=crop",
  summary: "Kimmel: Trump sagt, Iran will Waffenstillstand — Iran dementiert. Trump bekommt trotzdem einen imaginären Preis. Satirische Montage von Trumps widersprüchlichen Statements zum Iran in einer Woche: Sieg, Niederlage, Waffenstillstand, Weiterbomben.",
  criteria: {
    relevanz: 2, relevanzText: "Trumps widersprüchliche Kommunikation ist journalistisch relevant. Kimmel macht sie satirisch sichtbar.",
    quelltransparenz: 2, quelltransparenzText: "Widersprüche aus dokumentierten Trumps Aussagen. Satirisches Format.",
    faktenbasis: 2, faktenbasisText: "Fakten (Trump-Aussagen) korrekt, Wertung satirisch.",
    einordnung: 1, einordnungText: "Satire.",
    interessenkonflikte: 2, interessenkonfliktText: "Kommerzielles Entertainment, links-liberal."
  },
  biasTitle: "Jimmy Kimmel Live — Unterhaltungs-Satire",
  biasAnalysis: "Kimmel zeigt effektiv Widersprüche in Trumps Kommunikation auf — das ist auch journalistisch relevant. Aber die Verpackung als Comedy hat nicht den analytischen Tiefgang von Pakman oder Predictive History.",
  links: [
    {label: "YouTube — Kimmel Award", url: "https://www.youtube.com/watch?v=GfanWG7f-NE"}
  ]
}

}; // end ARTICLES

</script>
</body>
</html>"""

# Combine: take the partial HTML up to (not including) the ARTICLES comment, then add complete JS
final_content = html_before_articles + articles_js

with open('/home/user/workspace/newsfeed/index.html', 'w', encoding='utf-8') as f:
    f.write(final_content)

print(f"Written {len(final_content)} chars, approx {final_content.count(chr(10))} lines")
print("Checking for key article IDs...")
import re
article_ids = re.findall(r'"(\w[\w-]*)": \{', articles_js)
print(f"Total articles: {len(article_ids)}")
print("IDs:", article_ids[:10])
