#!/usr/bin/env python3
"""Add follow-up questions with answers to each article and update the modal template."""

with open('/home/user/workspace/newsfeed/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# ── 1. Add CSS for questions accordion ──────────────────────────────────────
new_css = """
  /* FOLLOW-UP QUESTIONS */
  .fq-list{display:flex;flex-direction:column;gap:var(--space-2);margin-top:var(--space-2);}
  .fq-item{border:1px solid var(--border);border-radius:8px;overflow:hidden;}
  .fq-question{display:flex;align-items:flex-start;justify-content:space-between;gap:var(--space-3);padding:var(--space-4) var(--space-5);cursor:pointer;background:var(--bg-2);transition:background 0.15s;user-select:none;}
  .fq-question:hover{background:var(--bg-3);}
  .fq-q-text{font-size:var(--text-sm);font-weight:600;color:var(--text-1);line-height:1.4;}
  .fq-chevron{flex-shrink:0;width:18px;height:18px;color:var(--text-3);transition:transform 0.2s;margin-top:1px;}
  .fq-item.open .fq-chevron{transform:rotate(180deg);}
  .fq-answer{display:none;padding:0 var(--space-5) var(--space-4);background:var(--bg-2);border-top:1px solid var(--border);}
  .fq-item.open .fq-answer{display:block;}
  .fq-answer p{font-size:var(--text-sm);color:var(--text-2);line-height:1.65;padding-top:var(--space-3);}
"""

# Insert before closing </style>
content = content.replace('</style>\n</head>', new_css + '</style>\n</head>', 1)

# ── 2. Extend modal template to include questions section ───────────────────
old_sources_block = """      <div class="modal-section-title">Quellen &amp; Links</div>
      <div class="modal-sources">
        ${data.links.map(l=>`<a href="${l.url}" target="_blank" class="modal-source-link">${l.label} →</a>`).join('')}
      </div>
    </div>
  `;"""

new_sources_block = """      <div class="modal-section-title">Quellen &amp; Links</div>
      <div class="modal-sources">
        ${data.links.map(l=>`<a href="${l.url}" target="_blank" class="modal-source-link">${l.label} →</a>`).join('')}
      </div>

      ${data.questions && data.questions.length ? `
      <div class="modal-section-title">Folgefragen</div>
      <div class="fq-list">
        ${data.questions.map((q,i)=>`
        <div class="fq-item" id="fq-${i}">
          <div class="fq-question" onclick="toggleFQ(this)">
            <span class="fq-q-text">${q.q}</span>
            <svg class="fq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"/></svg>
          </div>
          <div class="fq-answer"><p>${q.a}</p></div>
        </div>`).join('')}
      </div>` : ''}
    </div>
  `;"""

content = content.replace(old_sources_block, new_sources_block)

# ── 3. Add toggleFQ function before closeDetail ─────────────────────────────
toggle_fn = """function toggleFQ(btn){
  const item=btn.closest('.fq-item');
  item.classList.toggle('open');
}

"""
content = content.replace('function closeDetail(){', toggle_fn + 'function closeDetail(){')

# ── 4. Questions data for each article ──────────────────────────────────────
questions_map = {
    'iran-chronik': [
        ('Was genau ist die "Hormus-Strasse" und warum ist sie so strategisch?',
         'Die Strasse von Hormus ist eine 54 km breite Meerenge zwischen dem Iran und dem Oman. Täglich passieren rund 20–21 Millionen Barrel Öl — etwa 20% des weltweiten Ölhandels. Wer Hormus blockiert, hält die Ölversorgung von Japan, Südkorea, Indien, China und Europa in der Hand. Eine vollständige Blockade würde innert Wochen zu einer globalen Rezession führen. Die USA haben deshalb die 5th Fleet mit Hauptquartier in Bahrain stationiert.'),
        ('Wer ist Mojtaba Khamenei und warum ist seine Nachfolge umstritten?',
         'Mojtaba Khamenei (geb. 1969) ist der zweite Sohn des getöteten Obersten Führers Ali Khamenei. Er gilt als ultrakonservativer Hardliner ohne die religiöse Qualifikation eines Grossayatollahs — was seine Legitimität im schiitischen System untergräbt. Für die Position des Obersten Führers ist traditionell ein Grossayatollah nötig. Kritiker inner- und ausserhalb des Iran sehen seine Einsetzung als dynastischen Machterhalt in einer Kriegskrise, nicht als religiöse Legitimierung.'),
        ('Was besagt der War Powers Resolution Act und verletzt Trump ihn?',
         'Der War Powers Resolution Act von 1973 (nach dem Vietnam-Krieg verabschiedet) verpflichtet den US-Präsidenten, den Kongress innerhalb von 48 Stunden über militärische Einsätze zu informieren und nach 60 Tagen ohne Kongressgenehmigung die Truppen zurückzuziehen. Der Konflikt überschreitet diese 60-Tage-Grenze ab dem 28. April 2026. Ob Trump den Act verletzt, ist rechtlich umstritten: Alle Präsidenten seit Nixon haben die Bindungswirkung des Gesetzes bestritten. Aktuell laufen Senate-Abstimmungen der Demokraten, um Trump zur Rechenschaft zu zwingen.')
    ],
    'sprache-krieg': [
        ('Welche anderen Kriegseuphemismen werden aktuell verwendet?',
         'Neben "Kollateralschaden" (Zivilisten als Nebenprodukt) und "Degradierung" (systematische Zerstörung) sind im Iran-Krieg folgende Begriffe auffällig: "Präzisionsangriff" (impliziert Unfehlbarkeit, obwohl Schulen getroffen werden), "Neutralisierung" (statt Tötung), "kinetische Massnahmen" (Bombeneinsatz in Bürokratensprache), "Interims-Führungsrat" (statt Machtvakuum nach Khamenei-Tötung). Linguisten wie George Lakoff haben gezeigt, dass Kriegssprache nie neutral ist: Sie prägt, was als legitim, was als Verbrechen wahrgenommen wird.'),
        ('Gibt es historische Parallelen zu dieser Sprachanalyse?',
         'Ja. Der Begriff "Kollateralschaden" wurde während des Vietnamkriegs von US-Militärstrategen eingeführt. "Pacification" (Pazifizierung) bezeichnete die Zerstörung von Dörfern. Im Irak-Krieg 2003 sprach das Pentagon von "Shock and Awe" statt Bombardierung. George Orwells Essay "Politics and the English Language" (1946) analysierte bereits, wie politische Sprache Gräueltaten verharmlost. Aktuell zeigt sich dasselbe Muster: Je brutaler ein Krieg, desto technischer und nüchterner die offizielle Sprache.'),
        ('Wie unterscheidet sich die iranische Kriegssprache von der amerikanischen?',
         'Der Iran verwendet spiegelbildliche Euphemismen: "Verteidigung der heiligen Stätten" (Angriffe auf Israel), "Märtyrer" (Soldatentode), "Widerstandsachse" (IRGC-Netzwerk in Libanon, Irak, Jemen). Der Iran-Krieg zeigt damit das universelle Muster: Beide Seiten bezeichnen ihre Aktionen als defensiv, gerecht und präzise — die des Gegners als aggressiv, illegal und brutal. Mediale Kompetenz heisst, diese Rahmungen auf beiden Seiten zu erkennen.')
    ],
    'trump-bodentruppen': [
        ('Was würde ein US-Bodeneinsatz im Iran konkret bedeuten?',
         'Ein Bodeneinsatz gegen den Iran wäre in einer anderen Grössenordnung als Irak oder Afghanistan. Iran hat 88 Millionen Einwohner (3× Irak), ein Territorium von 1,65 Mio. km² und eine kampferfahrene Revolutionsgarde (IRGC) mit über 125.000 Mann. Pentagon-Schätzungen aus 2019 rechneten mit 150.000+ US-Soldaten für eine erfolgreiche Invasion — bei massiven Verlusten. Zudem würde ein Bodeneinsatz die Hormus-Blockade verschärfen, nicht lösen, da Iran guerillaähnliche Asymmetrie nutzen könnte.'),
        ('Was meinte Iran mit "zweites Vietnam"?',
         'Der Vergleich zielt auf drei Parallelen: 1) USA kämpfen in einem fremden Land ohne klare Kriegsziele, 2) Guerilla/Asymmetrie macht militärische Überlegenheit ineffektiv, 3) Innenpolitischer Druck durch Kosten und Opferzahlen erzwingt Rückzug. Beim Vietnamkrieg kämpften die USA 20 Jahre, verloren 58.000 Soldaten und zogen trotzdem zurück. Iran kalkuliert: Selbst wenn sie militärisch unterlegen sind, gewinnen sie den Aushauerungskrieg. Das ist die "Iran-Strategie": Zeit kaufen bis US-innenpolitischer Druck Trump zum Rückzug zwingt.'),
        ('Wie viel kostet der Iran-Krieg die USA täglich?',
         'Pentagon-Ökonomen schätzen die direkten Kriegskosten auf $600 Mio. bis $1 Mrd. täglich — abhängig vom Intensitätsgrad. Das sind: $300–500 Mio. für Munition und Ausrüstung, $150–200 Mio. Personalkosten (inkl. Reservisten), $100–200 Mio. Logistik und Flottenoperationen. Der Irak-Krieg kostete insgesamt $2 Billionen über 20 Jahre. Bei $1 Mrd./Tag wäre der Iran-Krieg nach 5,5 Jahren teurer als der gesamte Irak-Krieg — ohne Nachkriegskosten.')
    ],
    'nato-hormus': [
        ('Warum verweigert die NATO den Hormus-Einsatz?',
         'Die NATO-Verweigerung hat mehrere Gründe: 1) Rechtlich: NATO-Artikel 5 greift nur bei Angriff auf ein Mitgliedsland — Hormus liegt ausserhalb des NATO-Vertragsgebiets. 2) Politisch: Europäische Regierungen (DE, FR, UK) haben den Iran-Krieg als illegal oder unprovoziert bezeichnet — einen Einsatz zu unterstützen wäre innenpolitisch kaum vertretbar. 3) Strategisch: Europa fürchtet, als Kriegspartei zu gelten, was Irans Drohungen gegen europäische Energieanlagen aktivieren würde. 4) Kapazitäten: Die meisten NATO-Mitglieder haben keine Hochseeflotten für Hormus-Operationen.'),
        ('Was bedeutet Trumps Drohung "ich brauche sie ohnehin nicht" für die NATO?',
         'Die Aussage ist die deutlichste Infragestellung der NATO durch einen US-Präsidenten seit Gründung des Bündnisses 1949. Strukturell: Die USA tragen rund 70% der NATO-Verteidigungskosten und haben die meisten Truppen. Wenn die USA die Schutzgarantie einseitig in Frage stellen, verlieren alle NATO-Mitglieder ihre Sicherheitsgarantie. Europäische Verteidigungsminister reagierten mit Beschleunigung eigener Rüstungsprogramme (Deutschland: €108 Mrd.). Langfristig könnte der Iran-Krieg paradoxerweise die europäische Verteidigungsautonomie beschleunigen.'),
        ('Wie reagiert China auf die NATO-Spaltung?',
         'China beobachtet die NATO-Spaltung strategisch: Je tiefer der Riss zwischen USA und Europa, desto schwächer die westliche Koordination in Taiwan-Fragen. Chinesische Staatsmedien berichten ausführlich über Trumps Vorwürfe gegen NATO-Verbündete. Gleichzeitig hat Peking die Verschiebung des Xi-Treffen um "einen Monat" akzeptiert — ein Signal, dass China keine Eskalation sucht, solange die USA im Nahen Osten gebunden sind.')
    ],
    'china-taiwan-pöllath': [
        ('Warum sollte China gerade jetzt NICHT Taiwan angreifen?',
         'Vier Hauptgründe: 1) USA sind militärisch im Nahen Osten gebunden — aber die 7th Fleet im Pazifik ist unangetastet. 2) Ein Taiwan-Angriff würde Japan, Australien und Südkorea sofort aktivieren — ein Multi-Front-Szenario, das China vermeiden will. 3) Chinas Wirtschaft ist nach COVID noch nicht vollständig erholt — Sanktionen wären verheerend. 4) Xi Jinping hat 2025 intern bekräftigt, dass Reunifikation bis 2049 das Ziel ist — ohne feste Deadline. Der Iran-Krieg macht einen Taiwan-Angriff kurzfristig unwahrscheinlicher, langfristig ändert sich nichts.'),
        ('Wie leidet die Ukraine unter dem Iran-Krieg?',
         'Drei direkte Effekte: 1) Aufmerksamkeit: Medien und Politikagenden sind vom Ukraine-Krieg auf den Iran-Krieg verschoben. 2) Ressourcen: US-Munitionsvorräte (insbesondere ATACMS, Patriot-Raketen) werden im Iran-Krieg verbraucht — weniger für Ukraine. 3) Diplomatik: Trilaterale Gespräche USA-Ukraine-Russland wurden auf unbestimmte Zeit verschoben. Russland profitiert davon doppelt: erhöhte Öleinnahmen und reduzierte westliche Aufmerksamkeit.'),
        ('Was ist "Pöllaths" akademischer Hintergrund?',
         'Laut 20min-Artikel ist Pöllath Historiker und Konfliktforscher — ein Fachgebiet, das Geopolitik, Militärgeschichte und internationale Beziehungen verbindet. Der Name "Historiker Pöllath" verweist auf eine akademische Qualifikation, die Interview-Aussagen mehr Gewicht verleiht als Politikerstatements. Für tiefere Analyse empfiehlt sich Prof. John Mearsheimers "The Tragedy of Great Power Politics" oder Graham Allisons "Destined for War" für die China-USA-Dynamik.')
    ],
    'russland-iran-gluecksfall': [
        ('Wie finanziert Russland seinen Ukraine-Krieg durch den Iran-Krieg?',
         'Direkt: Urals-Öl kostet normalerweise $25–35 weniger als Brent (Sanktions-Rabatt). Bei Brent $104 ist Urals nun bei $90 — das ist der höchste Wert seit den Sanktionen von 2022. Bei 5 Millionen Barrel Tagesexport macht das täglich rund $450 Mio. Mehreinnahmen gegenüber dem Vorkriegsniveau. Hochgerechnet: $165 Mrd. zusätzliche Jahreseinnahmen — mehr als Russlands gesamtes Jahresverteidigungsbudget. Diese Mehreinnahmen finanzieren unmittelbar den Ukraine-Krieg.'),
        ('Was ist das $25-Milliarden-AKW-Projekt Russlands im Iran?',
         'Rosatom (russische Staatsatomenergiegesellschaft) baut im Iran mehrere Kernkraftwerke: Bushehr 2 und 3 sind im Bau, weitere Reaktoren geplant — Gesamtvolumen rund $25 Mrd. Seit dem US-Angriff ist unklar, ob Iran-Infrastruktur (inkl. Bushehr) als Ziel gilt. USA und Israel haben bisher Atomkraftwerke nicht angegriffen — aber die Drohung besteht. Für Russland wäre ein Verlust dieser Investition und des strategischen Projekts ein erheblicher wirtschaftlicher und geopolitischer Schaden.'),
        ('Warum leidet Russlands Image in der muslimischen Welt?',
         'Russland versucht sich als Freund des globalen Südens zu positionieren — insbesondere als anti-westliche Alternative. Der Iran-Krieg zwingt Russland in eine unmögliche Position: Es kann den Iran nicht offen verteidigen (würde direkte Konfrontation mit USA bedeuten), aber Schweigen wird als Verrat an muslimischen Ländern wahrgenommen. Pakistan, Indonesien, Malaysia und Türkei beobachten kritisch, ob Russlands anti-westliche Rhetorik Substanz hat — oder nur strategischer Opportunismus ist.')
    ],
    'zoelle-section301': [
        ('Was genau ist "Section 301" und warum ist es so gefürchtet?',
         'Section 301 des US Trade Act von 1974 gibt dem US-Handelsbeauftragten das Recht, einseitig Strafzölle gegen Länder zu verhängen, die als "unreasonable" oder "unfair" im Handel gelten. Anders als WTO-Verfahren braucht es keine multilaterale Genehmigung. Die Trump-Administration hat dieses Instrument in der ersten Amtszeit (2018) gegen China mit Zöllen bis 25% angewendet — und damit den Handelskonflikt ausgelöst. Neu: Nach dem Supreme-Court-Urteil, das einige Zollbefugnisse einschränkte, sucht die Administration mit Section 301 eine neue Rechtsgrundlage.'),
        ('Warum sind die Schweiz und Deutschland explizit betroffen?',
         'Deutschland wird wegen Automobil- und Maschinenbauexporten (Handelsüberschuss mit USA: $75 Mrd./Jahr) und angeblichen Subventionen (EU-Beihilfen) angegriffen. Schweiz wird wegen Pharmaindustrie (Roche, Novartis exportieren massiv in die USA) und "unfairer" Franken-Absicherungspolitik genannt. Beide Länder haben hohe Handelsüberschüsse mit den USA — die Trump-Administration sieht das als Beweis für "unfairen Handel", nicht als Effizienzresultat.'),
        ('Welche Gegenmasssnahmen können die EU und die Schweiz ergreifen?',
         'EU-Massnahmen: Gegenzölle auf US-Produkte (Bourbon, Harley-Davidson, Denim — wie 2018), WTO-Klagen, digitale Dienstleistungsabgaben auf US-Tech-Konzerne. Schweiz: Als Nicht-EU-Mitglied muss die Schweiz bilateral verhandeln — der "Swiss-US Trade Deal" ist damit direkt gefährdet. Schweizer Gegendruckmittel sind begrenzt: Finanzplatzzugang (UBS/CS-Regulierung), Pharmalizenzen, Neutralitätspolitik als Verhandlungsmasse. Die Schweiz ist strukturell in einer schwächeren Verhandlungsposition als die EU.')
    ],
    'iran-4000-schweizer': [
        ('Warum evakuiert die Schweiz ihre Bürger nicht aktiv?',
         'Das EDA erklärt: Die Schweiz führt keine staatlichen Evakuierungen durch — nur Krisenländer (wie Deutschland oder USA) tun das routinemässig mit Militärflugzeugen. Das Schweizer Modell setzt auf Eigenverantwortung: EDA empfiehlt Ausreise, koordiniert mit Swiss Airlines und gibt Reisewarnungen heraus. Kritiker sagen: Das ist zu wenig für einen Kriegsfall. Verteidiger: Staatliche Evakuierungen hätten Schweizer als "Kriegspartei" positioniert — was die Neutralität kompromittiert hätte.'),
        ('Wie viele Schweizer leben dauerhaft im Iran?',
         'Laut EDA-Registrierungen lebten vor Kriegsbeginn rund 800–1.000 Schweizer dauerhaft im Iran (überwiegend Doppelbürger iranischer Herkunft). Die 4.000 "Gestrandeten" betrafen hauptsächlich Touristen, Geschäftsreisende und Familienbesuche — die bei Kriegsbeginn plötzlich kein Flugzeug mehr bekamen. Swiss Airlines und einzelne Charterflüge brachten die meisten zurück, aber es dauerte rund 5–7 Tage, bis alle ausgeflogen waren.'),
        ('Was bedeutet "EDA" und welche Kompetenzen hat es?',
         'EDA steht für "Eidgenössisches Departement für auswärtige Angelegenheiten" — das Schweizer Aussenministerium, geführt von Bundesrat Ignazio Cassis (FDP). Das EDA ist zuständig für Schweizer Aussenvertretungen, Reisewarnungen, konsularischen Schutz und Krisenmanagement im Ausland. In Kriegssituationen koordiniert das EDA mit der Eidgenössischen Finanzverwaltung (Sanktionen), dem SECO (Exportkontrollen) und dem VBS (Sicherheit). Die Kompetenz für Waffenexporte liegt beim SECO, nicht beim EDA.')
    ],
    'senat-war-powers': [
        ('Was ist der War Powers Resolution Act und wie wurde er bisher angewandt?',
         'Der War Powers Resolution Act (1973) wurde nach Vietnam verabschiedet, um Präsidenten-Kriege ohne Kongressgenehmigung zu begrenzen. Er verpflichtet zur 48-Stunden-Meldung und 60-Tage-Begrenzung ohne Kongressgenehmigung. Anwendungsfälle: Reagan (Grenada, 1983 — ignoriert), Clinton (Kosovo, 1999 — Congress-Mehrheit verweigert, aber Clinton machte weiter), Obama (Libyen, 2011 — ignoriert). Kein Präsident hat den Act je vollständig respektiert. Gerichte haben bisher eine Klärung vermieden. Trump 2026 ist damit kein Sonderfall — aber die Eskalation ist historisch.'),
        ('Können die Demokraten Trump wirklich zum Rückzug zwingen?',
         'Rechtlich: Nein — so einfach nicht. Eine War Powers Resolution muss beide Kammern passieren. Die Republikaner haben im Repräsentantenhaus eine Mehrheit und würden eine Resolution blockieren. Selbst wenn sie passiert: Trump könnte ein Veto einlegen, und das Veto zu überstimmen braucht 2/3-Mehrheit in beiden Kammern (unmöglich). Die Demokraten-Strategie ist daher politisch, nicht rechtlich: Sie wollen Midterm-Druck erzeugen und Trump innenpolitisch schwächen — nicht den Krieg legal beenden.'),
        ('Was sind "War Powers Resolutions" konkret?',
         'Eine War Powers Resolution ist ein gemeinsamer Beschluss beider Kongresskammern (Concurrent Resolution), der den Präsidenten auffordert, Truppen zurückzuziehen. Sie braucht keine Präsidenten-Unterschrift — ist aber auch nicht bindend nach aktueller Rechtsprechung. Senator Bookers Strategie: Täglich mehrere solcher Resolutions einreichen, um Abstimmungszeit zu blockieren und republikanische Senatoren zu zwingen, öffentlich für den Krieg zu stimmen — was ihre Wiederwahl bei kriegsmüden Wählern gefährdet.')
    ],
    'bundesrat-krieg': [
        ('Was bedeutet die offizielle "Krieg"-Klassifizierung konkret für die Schweiz?',
         'Nach Schweizer Neutralitätsrecht (Haager Abkommen 1907, Neutralitätserklärung 1920) gilt: Bei einem bewaffneten Konflikt zwischen zwei oder mehr Staaten, den die Schweiz als "Krieg" klassifiziert, darf sie keine Kriegsmaterialien an kriegführende Parteien liefern. Konkret: Waffenexporte an USA müssten gestoppt werden (CHF ~100 Mio. p.a.). Indirekte Auswirkungen: Überflugrechte, Sanktionen (koordiniert mit EU), humanitäre Rolle der Schweiz (IKRK, Guten Dienste). Die Klassifizierung ist damit nicht nur semantisch, sondern hat direkte Rechtsfolgen.'),
        ('Warum sind Parmelin und Cassis uneinig?',
         'Guy Parmelin (VBS, SVP) vertritt die Wirtschafts- und Sicherheitsinteressen: Rüstungsexporte sind Teil der Schweizer Wirtschaft, und Trump-Vergeltungsmassnahmen wären teuer. Er tendiert zu einem pragmatischen, nicht-konfrontativen Kurs. Ignazio Cassis (EDA, FDP) muss die völkerrechtliche Kohärenz vertreten: Als Aussenminister ist er verantwortlich für die Glaubwürdigkeit der Schweizer Neutralität. Er muss international erklärbar bleiben — besonders gegenüber dem Iran, der Schweizer Interessenvertretung nutzt. Der Dissens spiegelt den tieferen Widerspruch zwischen Wirtschaftsinteressen und Neutralitätsdoktrin.'),
        ('Welche anderen Länder exportieren Rüstungsgüter an die USA und haben ähnliche Probleme?',
         'Deutschland: grösster NATO-Verbündeter, exportiert Militärtechnik und -komponenten in die USA — hat aber den Krieg als "nicht legitimiert" bezeichnet, was erhebliche Spannung erzeugt. Kanada: US-Nachbar, stark integriert in US-Rüstungsindustrie — schweigsam, kein offener Widerspruch. Grossbritannien: Einziger wichtiger Verbündeter, der USA aktiv unterstützt (Überflugrechte, nachrichtendienstliche Kooperation). Schweiz ist einzigartig, weil sie formale Neutralität kombiniert mit wirtschaftlicher Verflechtung — anderen Ländern fehlt die völkerrechtliche Neutralitätsverpflichtung.')
    ],
    'ueberfluggesuche': [
        ('Was ist der Unterschied zwischen Aufklärungs- und Transportflügen?',
         'Aufklärungsflüge sammeln militärische Geheimdienstinformationen über feindliches Territorium oder Truppenbewegungen. Wer solche Flüge über sein Territorium erlaubt, wird Teil der nachrichtendienstlichen Operation — ein klarer Neutralitätsverstoss. Transportflüge bringen hingegen Ausrüstung, Vorräte oder Personal in eine Region, ohne direkten Kampfbezug. Die Abgrenzung ist aber fliessend: Auch Transportflüge können Munition transportieren. Der Bundesrat hat die Grenzziehung zwischen den zwei Typen gewählt — was von Rechtsexperten als "pragmatische Grauzone" bezeichnet wird.'),
        ('Was fordert die SVP vs. die SP in der Neutralitätsfrage?',
         'SVP: Strikte Neutralität, keine Waffenexporte an Kriegsparteien, keine US-Überflüge. Aber: Gleichzeitig anti-EU und anti-Sanktionen, was bedeutet, die Schweiz soll auch nicht die EU-Sanktionen gegen Iran übernehmen. Das ist inkonsistent — strikte Neutralität für Rüstung, aber Wirtschaftsnähe zu den USA. SP: Strikte Neutralität aus Friedensgründen, aber pro-EU-Sanktionen und pro-internationale Accountability (ICC). FDP: Pragmatismus — Wirtschaftsinteressen über Neutralitätsdogma. Mitte: Differenziert nach Falltyp. NZZ kritisiert SVP-Neutralitätsbegriff als "Neutralität à la carte".'),
        ('Welche Kosten entstehen Schweizer Haushalten durch den Ölpreisanstieg?',
         'CHF 750 Mehrkosten pro Haushalt und Jahr basieren auf folgender Rechnung: Durchschnittlicher CH-Haushalt verbraucht ~1.800 Liter Benzin/Jahr für Mobilität plus ~800 Liter Heizöläquivalent. Brent-Preisanstieg von ~$75 vor dem Krieg auf $104 jetzt = +39% = ca. 25 Rappen mehr pro Liter. 2.600 Liter × CHF 0.25 = CHF 650–750. Für Haushalte mit längeren Pendlerwegen (Agglomerationen, Bergregionen) können es bis CHF 1.200 sein. Indirekte Kosten durch höhere Lebensmittelpreise (Transport) sind darin nicht enthalten.')
    ],
    'ch-neutralitaet-doppel': [
        ('Wie kann die Schweiz neutral sein und gleichzeitig EU-Sanktionen übernehmen?',
         'Das ist die Kern-Inkonsistenz der Schweizer Neutralitätsdoktrin seit 2022. Die Antwort des Bundesrats: "Sanktionen sind keine Kriegsbeteiligung" — sie sind wirtschaftliche Massnahmen, keine militärischen. Kritiker (besonders aus dem globalen Süden) sehen das anders: Wer einem Kriegsteilnehmer schadet, ist kein Neutraler mehr. Die Schweiz hat diese Interpretation gewählt, weil: 1) EU-Sanktionsübernahme ist nötig, um Sanktionsumgehung über CH zu verhindern, 2) Enge Wirtschaftsverflechtung mit EU, 3) Politischer Druck von EU und USA. Russland und Iran sehen die Schweiz deshalb nicht mehr als neutral.'),
        ('Gibt es Beispiele, wo Schweizer Neutralität wirklich funktioniert hat?',
         'Ja, historische Erfolgsbeispiele: 1) Zweiter Weltkrieg — Schweiz als Fluchtweg für Juden (umstritten) und als Gesprächskanal zwischen Alliierten und Nazis. 2) Kalter Krieg — Schweizer IKRK als Rotkreuz-Zentrum, Genf als Gesprächsort für US-Sowjet-Verhandlungen (SALT, Helsinki). 3) Iran-USA seit 1979 — Schweiz vertritt US-Interessen in Teheran und iranische in Washington ("Schutzmacht"-Rolle). Gerade bei Punkt 3 zeigt sich der Widerspruch: Die Schweiz übernimmt US-Sanktionen gegen Iran — und will gleichzeitig US-Interessen in Teheran vertreten. Das funktioniert nicht mehr.'),
        ('Was sind die $76 Mio. Rüstungsexporte konkret?',
         'Laut SECO-Statistiken exportierte die Schweiz 2024 Rüstungsgüter im Wert von rund CHF 76 Mio. in die USA. Das sind hauptsächlich: Präzisionsmechanische Komponenten für Waffen und Militärausrüstung (Pilatus-Flugzeugbauteile, Präzisionsoptik von Leica Military, Heerbrugg), Munitionskomponenten und Sprengstoffvorprodukte. Die grössten Exporteure sind kleine und mittlere Unternehmen aus der Zentralschweiz. Die USA sind nach Deutschland und Saudi-Arabien der drittgrösste Abnehmer von Schweizer Rüstungsgütern.')
    ],
    'ruestungsbranche-zwickmuehle': [
        ('Welche Schweizer Firmen sind konkret betroffen?',
         'Hauptbetroffene: 1) RUAG MRO Schweiz (Unterhalts- und Rüstungsarbeiten, staatlich) — exportiert Komponenten in US-Armeeprogramme. 2) Pilatus Aircraft — PC-21-Trainer auch für US-Verbündete. 3) Leica Geosystems (Hexagon) — Militärvermessungs- und Zielsysteme. 4) Mowag (General Dynamics) — gepanzerte Fahrzeuge. 5) Nammo Raufoss Swiss AG (Munition). Das Dilemma: Viele dieser Firmen sind mit US-Konzernen (General Dynamics, Raytheon) direkt verflochten oder haben US-Eigentümer — eine Blockade würde US-Muttergesellschaften direkt treffen und Trump-Vergeltung provozieren.'),
        ('Was passiert mit Schweizer Rüstungsexporten, wenn der Bundesrat sie stoppt?',
         'Kurzfristig: Laufende Lieferverträge müssten gekündigt werden — Vertragsstrafen drohen. US-Partner verlieren Zulieferungen für laufende Kriegsoperationen — was Trump als "Sabotage" bezeichnen könnte. Mittelfristig: US-Gegenmassnahmen wären denkbar: Zölle auf Schweizer Pharmexporte (Roche, Novartis: $50 Mrd./Jahr), Druck auf den Finanzplatz (UBS-Regulierung). Das erklärt, warum Parmelin zögert: Der wirtschaftliche Schaden eines Exportstopps übersteigt die CHF 100 Mio. Rüstungsexporte um ein Vielfaches.'),
        ('Hat die Schweiz ein formales Neutralitätsgesetz?',
         'Ja. Das Schweizer Neutralitätsgesetz basiert auf dem Haager Abkommen über die Rechte und Pflichten neutraler Mächte (Haag V, 1907). Es wurde in der Schweizer Verfassung (Art. 173 Abs. 1 lit. a BV) verankert und durch Bundesgesetze konkretisiert. Das Kriegsmaterialgesetz (KMG) regelt Rüstungsexporte: Bei "bewaffnetem Konflikt" (offizielle Bundesrats-Definition) darf kein Kriegsmaterial an Kriegsparteien geliefert werden. Der Spielraum liegt in der Definition: Was ist ein "bewaffneter Konflikt"? Genau diese Grauzone nutzte der Bundesrat jahrzehntelang.')
    ],
    'abstimmung-maerz': [
        ('Was bedeutet "Individualbesteuerung" und warum ist sie ein FDP-Sieg?',
         'Individualbesteuerung bedeutet: Eheleute werden steuerlich getrennt und nicht als Einheit besteuert. Bisher zahlen verheiratete Paare in der Schweiz oft mehr Steuern als unverheiratete Paare mit gleichem Einkommen ("Heiratsstrafe"). Die FDP kämpfte jahrzehntelang für die Änderung: 1) Gleichstellungspolitisch: Erwerbstätigkeit beider Partner wird steuerlich besser gestellt. 2) Wirtschaftsliberal: Weniger Steuerverzerrung. Kritiker (SP): Wohlhabendere Doppelverdiener profitieren überproportional. Die Abstimmung 2026 ist der dritte Anlauf nach zwei gescheiterten Versuchen.'),
        ('Warum scheiterte die SRG-Initiative?',
         'Die SRG-Initiative (von SVP und rechtskonservativen Kreisen) wollte die SRG-Gebühren (Serafe: CHF 335/Jahr) halbieren und die Reichweite von SRG beschränken. Gründe für das Scheitern: 1) Breite Koalition (SP, Grüne, Mitte, FDP-Mehrheit) gegen die Initiative. 2) Viele Stimmbürger sahen SRG als Gegengewicht zu Social Media und Desinformation — in Kriegszeiten besonders wertvoll. 3) Die erste SRG-Initiative 2018 scheiterte ebenfalls. Die Botschaft: Schweizer Stimmvolk will öffentlich-rechtlichen Rundfunk — wenn auch reformiert.'),
        ('Wie läuft eine Schweizer Volksabstimmung technisch ab?',
         'Volksabstimmungen finden viermal jährlich an bundesweiten Abstimmungssonntagen statt. Stimmberechtigt sind alle Schweizer Bürger ab 18 Jahren (ca. 5,5 Mio.). Jeder Kanton sendet Stimmzettel per Post — Briefabstimmung ist Standard (über 80% stimmen brieflich). Für "einfache" Volksbegehren (wie Individualbesteuerung) braucht es eine Mehrheit der Abstimmenden (relatives Mehr). Bei Verfassungsänderungen: Volksmehr UND Ständemehr (Mehrheit der 26 Kantone). Das Unique des Schweizer Systems: Jede beschlossene Massnahme kann vom Volk via Referendum rückgängig gemacht werden.')
    ],
    'srf-arena': [
        ('Warum ist die SRF-Arena das wichtigste politische TV-Format der Schweiz?',
         'Die "Arena" auf SRF 1 ist seit den 1980er Jahren das Leitformat der Schweizer Politdebatte: Live-Duell zwischen Parteispitzen, oft mit Studiopublikum. Sie setzt die Agenda für die politische Woche. Besonders bei Abstimmungen gilt sie als meinungsbildend. International einzigartig: Das Proporzwahlsystem der Schweiz mit 5+ relevanten Parteien macht solche Formate zwingend — kein simples Links-Rechts-Duell. Die Arena hat durch ihre Neutralitätsverpflichtung (SRF als Staatssender) eine andere Qualität als z.B. Fox News Townhalls.'),
        ('Wer sind "Seco" und welche Rolle spielen sie bei Rüstungsexporten?',
         'SECO (Staatssekretariat für Wirtschaft) ist das Hauptinstrument des Bundesrats für Handelspolitik und Exportkontrolle. Es erteilt Exportbewilligungen für Rüstungsgüter nach dem Kriegsmaterialgesetz. Bei Streitfragen entscheidet der Bundesrat in globo — SECO bereitet Entscheidgrundlagen vor. Im Iran-Krieg muss SECO bewerten: Gelten bestehende US-Rüstungsexportverträge als "Lieferung an Kriegspartei"? Die Antwort hat direkte Rechtsfolgen. SECO-Entscheide können beim Bundesverwaltungsgericht angefochten werden.'),
        ('Was wären die Argumente der NZZ zur Rüstungsexport-Frage?',
         'Die NZZ würde wahrscheinlich argumentieren: 1) Wirtschaftspragmatismus: CHF 100 Mio. Rüstungsexporte vs. CHF 50 Mrd. US-Handelsvolumen — falsche Proportionen. 2) Neutralitäts-Neuinterpretation: "Kooperative Neutralität" statt "absoluter Neutralität" sei zeitgemässer. 3) Transatlantische Interessen: Schweizer Sicherheit hängt letztlich vom westlichen Bündnissystem ab. 4) Glaubwürdigkeit durch Kohärenz: Besser USA offen unterstützen als unklares Lavieren, das niemanden überzeugt. Die NZZ hat historisch die Neutralitätsdoktrin immer realpolitisch interpretiert.')
    ],
    'kriegsinflation': [
        ('Was ist die IEA und wie glaubwürdig sind ihre Prognosen?',
         'Die Internationale Energie-Agentur (IEA, Paris) wurde 1974 nach dem ersten Ölschock gegründet — ironischerweise genau als Reaktion auf eine Hormus/Nahost-Krise. Sie koordiniert strategische Ölreserven der 31 Mitgliedsländer (OECD-Staaten). Ihre Prognosen gelten als solide Grundlage, aber mit bekannten Biases: 1) IEA unterschätzt systematisch erneuerbare Energien (mehrfach nachgewiesen), 2) Mitgliedsländer sind Ölimporteure — Interessenlage: Ölpreisberuhigung kommunizieren. "Grösster Schock der Geschichte" ist eine ungewöhnlich dramatische Aussage für die normalerweise nüchterne IEA — signalisiert reale Sorge.'),
        ('Bei welchem Ölpreis wird eine globale Rezession wahrscheinlich?',
         'Faustregel der Ökonomen: Wenn Öl über 12–18 Monate um mehr als 100% teigt (also von $75 auf $150), ist eine Rezession in Europa nahezu sicher. Japanische Banken (Nomura, Mizuho) schätzen: Brent dauerhaft über $120 für 6+ Monate = EU-Rezession. USA sind weniger betroffen (Schieferöl-Produktion). Für Schwellenländer (Indien, Thailand, Türkei) ist die Schwelle tiefer: $110+ für 3 Monate reicht. Stand jetzt (Brent $104): Europa ist im "Warnbereich", aber noch nicht in der Rezessions-Zone — wenn Hormus in 4–6 Wochen geöffnet wird.'),
        ('Wie funktionieren die strategischen IEA-Ölreserven?',
         'Die IEA-Mitglieder sind verpflichtet, strategische Reserven von mindestens 90 Tagen des Vorjahres-Nettoimports zu halten. Die USA haben die grössten Reserven: Strategic Petroleum Reserve (SPR) mit ~370 Mio. Barrel. Bei Freigabe: IEA koordiniert die Freigabe aller Mitgliedsreserven gleichzeitig — zuletzt 2022 (Ukraine). Warum ist das jetzt wenig wirksam? Die US-SPR wurde unter Biden bereits stark abgebaut (von 640 auf 370 Mio. Barrel). Eine Freigabe dämpft kurzfristig die Preise um $5–10 — bei dauerhafter Hormus-Blockade verpufft das innerhalb von Wochen.')
    ],
    'elbit-ruestung': [
        ('Welche anderen Rüstungskonzerne profitieren vom Iran-Krieg?',
         'Hauptgewinner: 1) Elbit Systems (Israel) +30%: Präzisionswaffen, Drohnen, Cybersecurity. 2) Raytheon/RTX (USA) +22%: Tomahawk-Raketen, Patriot-Systeme. 3) Lockheed Martin (USA) +18%: F-35-Nachbestellungen, HIMARS. 4) Leonardo (Italien) +15%: Elektronische Kriegsführung. 5) Rheinmetall (Deutschland) +28%: Munition, gepanzerte Fahrzeuge (Ukraine + Iran-Rüstung Verbündeter). 6) Thales (Frankreich) +12%: Satellitennavigation, Nachrichtensysteme. ETF-Tipp für Kriegsgewinner: MSCI World Defense Index. Ethische Frage bleibt: Ist es moralisch, von militärischen Konflikten finanziell zu profitieren?'),
        ('Warum hat sich der Gaspreis in Europa verdoppelt?',
         'Europa importiert ~40% seines Gases aus der Golfregion (LNG aus Katar, UAE) und aus Russland. Der Iran-Krieg hat zwei Effekte: 1) Katar-LNG: Katar-Tanker müssen durch die Hormus-Strasse — die Blockade unterbricht diese Lieferungen direkt. 2) Russisches Gas: Der Ersatz für ausgefallenes russisches Gas (nach 2022) kam aus dem Golf — dieses fällt jetzt ebenfalls aus. Europa hat keine kurzfristig substituierbaren Alternativen. LNG-Terminals sind bereits ausgelastet, US-LNG braucht 3–4 Wochen Seetransport. Das erklärt die dramatische Preisreaktion.'),
        ('Wie kann man als Privatanleger auf Rüstungsaktien reagieren?',
         'Ethisch: Viele institutionelle Anleger (Pensionskassen, Universitätsstiftungen) schliessen Rüstungsaktien via ESG-Kriterien aus. Das ist eine persönliche Entscheidung. Faktisch: Rüstungsaktien sind in Kriegszeiten systematische Outperformer, aber in Friedenszeiten underperformer. Für Privatanleger: 1) Einzelaktien sind hochvolatil und politisch riskant (Waffenstillstand = Kurseinbruch). 2) Defense-ETFs (iShares MSCI World Defense, MSCI Europe Defense) bieten Diversifikation. 3) Zeitfaktor: Rüstungsaufträge werden jetzt vergeben, Aktien preisen zukünftige Gewinne ein. Höchstes Risiko: abrupter Waffenstillstand.')
    ],
    'iran-oeldrohung': [
        ('Was ist die Ölraffinerie Kharg und warum ist sie so kritisch?',
         'Kharg Island (Insel Kharg) ist Irans wichtigster Ölexport-Terminal — rund 90% aller iranischen Rohölexporte laufen über die Insel. Sie liegt im Persischen Golf, nah der Hormus-Strasse. Israel und die USA haben Kharg bereits mehrfach getroffen. Bei einer vollständigen Zerstörung von Kharg würde Irans Fähigkeit, Öl zu exportieren und Krieg zu finanzieren, drastisch eingeschränkt. Das erklärt Irans Drohung: Weitere Kharg-Angriffe würden eine dramatische Eskalation auslösen.'),
        ('Welche Energieanlagen der USA und ihrer Verbündeten könnten Iran treffen?',
         'Iran hat Drohnen und ballistische Raketen mit Reichweiten von 300–2.000 km. Potenzielle Ziele: 1) Saudi-Aramco-Anlagen (Abqaiq, Khurais) — bereits 2019 getroffen. 2) UAE-Ölinfrastruktur (Abu Dhabi, Ruwais-Raffinerie). 3) Bahrain-Infrastruktur (US 5th Fleet-Stützpunkt, Ölpipelines). 4) Katar-LNG-Terminal (grösster LNG-Exporteur der Welt). 5) US-Militärstützpunkte in Irak, Kuwait, UAE. 2019 hat Iran gezeigt, dass Abqaiq präzise angreifbar ist. Eine koordinierte Drohnen-Salve auf mehrere Ziele gleichzeitig könnte die gesamte Golfregion destabilisieren.'),
        ('Warum griff Iran Bahrain an und nicht ein grösseres Land?',
         'Der Drohnenangriff auf ein Wohnareal in Bahrain ist ein Signal: Iran kann auch Zivilbevölkerung in befreundeten Staaten treffen. Bahrain hat der US 5th Fleet Basen eingeräumt — aus iranischer Sicht ein legitimes Ziel. Gleichzeitig: 32 Verletzte in einem Wohngebiet ist ein bewusst dosierter Angriff — ausreichend für die Botschaft ("wir können euch treffen"), zu klein für einen NATO-Artikel-5-Trigger. Iran kalkuliert Eskalationsstufen sorgfältig: Maximale psychologische Wirkung bei minimalem Risiko einer direkten US-Reaktion gegen iranisches Festland.')
    ],
    'fcc-zensur': [
        ('Was ist die FCC und welche Macht hat sie wirklich über Medien?',
         'Die Federal Communications Commission (FCC) ist die US-Medienbehörde, die Rundfunk- und Kabellizenzen vergibt und reguliert. Sie hat keine direkte Macht über Inhalte — der 1. Zusatzartikel (Pressefreiheit) schützt redaktionelle Entscheidungen. Aber: Die FCC kann Lizenzen verweigern oder entziehen bei technischen Verstössen, falschen Angaben oder if it\'s "not in the public interest". Das ist eine Grauzone: Noch kein Sender hat wegen Inhalt seine Lizenz verloren. Aber die Drohung allein kann zur Selbstzensur führen — was die Verfassungsexperten als "chilling effect" bezeichnen.'),
        ('Hat Trump ähnliche Schritte gegen Medien schon früher unternommen?',
         'Ja, mit Eskalation: 1) 2017–2021 (erste Amtszeit): Verbal ("Enemy of the People", "Fake News"), aber wenig konkrete Aktionen. 2) 2025 (zweite Amtszeit): Klagen gegen CBS News (60 Minutes Interview), Druck auf NBC/ABC. 3) 2026: FCC-Lizenzdrohungen als bisher schärfste Massnahme. Historische Parallelen: Nixon liess 1973 die Washington Post-Lizenz anfechten nach Watergate-Berichterstattung. Reagan schaffte 1987 die "Fairness Doctrine" ab — öffnete Weg für parteiische Medien wie Fox News.'),
        ('Was bedeutet "David Ellison übernimmt CNN"?',
         'David Ellison (Sohn von Oracle-Gründer Larry Ellison) führt Skydance Media und hat Paramount Global übernommen. Gerüchte/Analyse (MSNBC): Es gibt Spekulationen, dass Ellison auch CNN (Warner Bros. Discovery) übernehmen könnte. Der Kontext: Wenn ein Trump-naher Milliardär CNN übernimmt, würde das die editoriale Linie ändern — ähnlich wie Elon Musks Übernahme von Twitter/X. Das ist noch kein bestätigter Fakt, sondern Analyse von Medienbeobachtern. Larry Ellison ist bekannt als Trump-Sympathisant — was die Spekulationen antreibt.')
    ],
    'ukraine-dnipro': [
        ('Was bedeutet der Einmarsch in Dnipropetrowsk strategisch?',
         'Dnipropetrowsk (Oblast) ist eine Kernregion der Ukraine — nicht das von Russland beanspruchte Donbas-Gebiet. Ein Einmarsch dort signalisiert: Russland beansprucht mehr als die "4 Oblaste" (Donezk, Luhansk, Saporischschja, Cherson), die Putin 2022 annektiert hat. Strategisch: Dnipropetrowsk liegt am Dnepr — dem wichtigsten Fluss der Ukraine. Wer den Ostufer kontrolliert, kontrolliert den Wasserweg. Bisher hat Russland keine grossen Geländegewinne in Dnipropetrowsk — zwei Dörfer sind symbolisch, aber der Präzedenzfall ist gefährlich.'),
        ('Warum wurden die trilateralen Gespräche verschoben?',
         'Die Verschiebung der USA-Ukraine-Russland-Gespräche hängt direkt mit dem Iran-Krieg zusammen: 1) US-Kapazitäten: Aussenministerium und NSC sind vollständig mit Iran absorbiert. 2) Russland hat kein Interesse an Gesprächen, solange der Iran-Krieg Russlands Einnahmen steigert und US-Aufmerksamkeit abzieht. 3) Ukraine: Selenskyj lehnt Gespräche ohne Sicherheitsgarantien ab — die USA haben keine Zeit/Kapazität, diese zu verhandeln. Das Fenster für einen Ukraine-Deal, das Trump zu Beginn seiner zweiten Amtszeit propagiert hatte, scheint geschlossen.'),
        ('Was sind "Tiefschläge" und was meint Selenskyj damit?',
         'Selenskyj meinte wahrscheinlich "Tiefschläge" ins russische Territorium — Angriffe auf russische Infrastruktur tief im Hinterland (Kraftwerke, Treibstoffdepots, Logistikzentren), nicht nur auf die Frontlinie. Mit US-ATACMS-Raketen (Reichweite 300 km) ist das möglich. Bisher hat die Ukraine solche Angriffe zurückgehalten, um die USA nicht zu provozieren. Im Iran-Krieg-Kontext: Die USA sind abgelenkt und möglicherweise weniger streng in der Kontrolle, wohin ukrainische Waffen eingesetzt werden. Das öffnet ein taktisches Fenster für Selenskyj.')
    ],
    'cia-warnung': [
        ('Wie funktionieren CIA-Warnungen an den Präsidenten?',
         'Der President\'s Daily Brief (PDB) ist ein tägliches geheimes Dokument, das dem Präsidenten vom Director of National Intelligence (DNI) präsentiert wird. Es enthält Einschätzungen aller 18 US-Nachrichtendienste (CIA, NSA, DIA, etc.). Wenn die CIA vor Hormus-Eskalation gewarnt hat, stand das im PDB. Ob Trump die PDBs regelmässig las, ist historisch belegt: Trump war in der ersten Amtszeit bekannt dafür, PDBs zu vermeiden oder zu verkürzen. Ob er die Iran-Warnung bewusst ignoriert hat oder "nicht gelesen hat", ist eine entscheidende historische Frage.'),
        ('Was genau war das "zweite Vietnam"-Szenario der CIA?',
         'Das "zweite Vietnam"-Szenario umfasst vermutlich: 1) Guerillakrieg: Iran hat 15+ Jahre Erfahrung mit asymmetrischem Krieg durch IRGC-Proxies (Hezbollah, Houthi, Hashd al-Shaabi). 2) Zeitfaktor: USA können Iran kurzfristig besetzen, aber nicht langfristig kontrollieren. 3) Innenpolitik: Vietnam-Parallele bedeutet wachsender Heimatwiderstand und Midterm-Katastrophe. 4) Ressourcen: $1 Mrd./Tag ist langfristig nicht tragbar. Das "Vietnam"-Framing ist für US-Militärstrategen das Horror-Szenario schlechthin.'),
        ('Gibt es Präzedenzfälle für ignorierte Geheimdienstwarnungen?',
         'Mehrere: 1) 9/11 — CIA-PDB vom 6. August 2001: "Bin Laden determined to strike in US" — von Bush ignoriert. 2) Irak 2003 — CIA zweifelte an WMD-Existenz, wurde aber politisch überstimmt. 3) Pearl Harbor 1941 — Warnindikatoren ignoriert. Das Muster ist konsistent: Politische Entscheidungsträger ignorieren Warnungen, wenn sie mit bereits getroffenen Entscheidungen konfligieren. Für den Iran-Krieg gilt: Wenn Trump die Operation bereits beschlossen hatte, wäre eine CIA-Warnung kontraproduktiv für sein Narrativ — und damit wahrscheinlich ignoriert.')
    ],
    'melber-zensur': [
        ('Wer ist Andrew Weissmann und warum ist seine Meinung relevant?',
         'Andrew Weissmann ist ein ehemaliger FBI-Generalanwalt und war leitender Staatsanwalt im Mueller-Sonderermittlungsverfahren gegen Trump (2017–2019). Er kennt Trump-Ermittlungen aus erster Hand und ist einer der profiliertesten Strafverteidiger/Ankläger der USA. Seine Einschätzung "likely illegal" hat deshalb Gewicht: Er beurteilt Trumps Aktionen nicht als Politiker, sondern als Strafrechtsexperte. Weissmann ist jetzt NBC/MSNBC-Analyst — was seine Parteinahme erklärt.'),
        ('Was bedeutet "Ellison übernimmt CNN" für die Medienlandschaft?',
         'Warner Bros. Discovery (CNN-Mutterfirma) kämpft mit Schulden und sinkenden Einnahmen. Eine Übernahme durch einen neuen Eigentümer ist nicht unrealistisch. Wenn dieser dem Trump-Lager nahestünde (wie Elon Musk bei Twitter), würde CNN eine dramatische editoriale Wende durchmachen. Das hätte Folgen für die gesamte US-Medienlandschaft: CNN ist nach Fox News und MSNBC das drittgrösste Nachrichtennetzwerk. Eine "Gleichschaltung" von CNN würde bedeuten, dass 3 der 4 grössten US-TV-Nachrichtennetzwerke Trump-freundlich wären (Fox, CNN neu, One America News). MSNBC bliebe als einzige kritische TV-Stimme übrig.'),
        ('Warum ist "Murdoch unter Druck" eine brisante Behauptung?',
         'Rupert Murdoch ist Gründer von Fox News — dem wichtigsten Trump-Unterstützer-Medium. Wenn Trump nun Fox News unter Druck setzt, wäre das ein Bruch: Trump braucht Fox, Fox braucht Trump. Aber Fox hat in der Vergangenheit leise begonnen, Trump-kritischer zu werden (Lachlan Murdoch, Rupert Murdoch, Tucker Carlson-Entlassung). Trumps Druck auf Fox signalisiert: Er vertraut keinem Medienhaus mehr — selbst seinen bisherigen Verbündeten nicht. Das ist ein Zeichen von zunehmendem Kontrollstreben.')
    ],
    'dax-hormus': [
        ('Warum ist Europa stärker vom Ölpreis betroffen als die USA?',
         'Vier Gründe: 1) Importabhängigkeit: Europa importiert 60–70% seines Öls, USA sind durch Schieferöl-Revolution seit 2015 Netto-Exporteur. 2) Golfregion-Anteil: Europas Ölimporte kommen zu ~30% aus dem Golf (Saudi, UAE, Irak, Katar) — direkt durch Hormus. 3) Energiemix: Europa hat weniger Atomenergie als USA (nach Fukushima-Rückzug DE, AT). 4) Gaspreise: Europa ist nach dem russischen Gas-Wegfall auf teures LNG angewiesen — und Katar-LNG läuft durch Hormus. Das erklärt die asymmetrische Reaktion: US-Inflation moderat, Europa im Stagflations-Risiko.'),
        ('Was ist "Fibonacci 0.382" bei DAX und Nasdaq?',
         'Fibonacci-Retracement-Level sind ein technisches Analyse-Werkzeug aus der Kapitalmarktanalyse. 0.382 (oder 38,2%) ist das häufigste Retracement-Niveau: Wenn ein Markt von einem Hoch fällt, landet er oft bei 38,2% des Vorgängersanstiegs. Für DAX bei 23.769: Techniker sehen hier eine mögliche Unterstützung — "der Markt könnte sich hier stabilisieren". Es ist keine Garantie, sondern eine statistische Tendenz. Wichtig: Fibonacci-Level sind self-fulfilling prophecy in Teilen — viele Trader handeln sie, was sie stabilisierend macht.'),
        ('Wann könnten EZB-Zinserhöhungen kommen?',
         'EZB-Präsidentin Lagarde hat signalisiert: Bei dauerhafter Inflation über 3% könnte die EZB trotz konjunktureller Schwäche (stagflationäres Umfeld) die Zinsen erhöhen müssen. Aktueller EZB-Leitzins: 2,5% (nach mehreren Senkungen 2024/25). Wenn Ölpreise Inflation auf 3,5%+ treiben, ist eine Zinserhöhung auf 3–3,5% denkbar. Das wäre paradox: Hohe Zinsen in einer Rezession — genau das Stagflations-Szenario der 1970er Jahre. EZB-Entscheid: nächste Sitzung März 2026 wird wegweisend sein.')
    ],
    'dws-prognose': [
        ('Warum prognostiziert DWS S&P 7.500 trotz Kriegs?',
         'DWS\'s Logik: 1) KI-Investitionen (Microsoft, Google, Meta, Nvidia) laufen unabhängig vom Iran-Krieg — der Technologie-Sektor macht ~35% des S&P 500 aus. 2) Fed-Zinssenkungen 2026/27 stützen Bewertungen. 3) US-Wirtschaft ist weniger energieexponiert als Europa — Schieferöl dämpft den Ölpreisschock. 4) Historisch: Kriege im Nahen Osten ohne direkte US-Bodeninvasion hatten nach 3–6 Monaten keinen dauerhaften Börsenshock (2003 Irak, 1991 Golfkrieg). Risikoszenario (nicht im Basis-Case): dauerhafter Hormus-Ausfall über 6+ Monate würde Prognose kippen.'),
        ('Was ist der Unterschied zwischen Fed und EZB?',
         'Fed (Federal Reserve): US-Zentralbank mit Doppelmandat — Preisstabilität UND Vollbeschäftigung. Kann politisch relativ unabhängig agieren. Aktuell: Zinssenkungspfad auf 3,25%. EZB (Europäische Zentralbank): Mandat nur Preisstabilität (2% Inflation). 19 Euro-Länder mit unterschiedlichen Wirtschaftslagen. Kompromissgetriebener, langsamer in Entscheidungen. Problem: Ölpreisanstieg erhöht Inflation → EZB müsste erhöhen. Gleichzeitig schwächt Ölpreis Wachstum → EZB müsste senken. Das ist das klassische Stagflations-Dilemma, bei dem kein Zinsinstrument gleichzeitig beide Probleme löst.'),
        ('Wie zuverlässig sind Asset-Manager-Jahresprognosen historisch?',
         'Nicht sehr. Mehrere Studien (CFA Institute, Vanguard) zeigen: Jahresziel-Prognosen von Banken und Asset Managern haben eine Trefferquote von 40–55% — kaum besser als Münzwurf. Spezifisch: 2019 prognostizierten fast alle grossen Häuser einen S&P von 3.100–3.300 — der Index schloss bei 3.230. 2020 (COVID) lagen fast alle dramatisch falsch. 2022 (Zinserhöhungen) ebenfalls. Das bedeutet nicht, dass DWS\'s Analyse wertlos ist — aber das Kursziel "7.500" ist als mittlere Erwartung zu lesen, nicht als Prognose.')
    ],
    'ki-modelle': [
        ('Was genau ist ein "Token-Fenster" und warum ist 1 Mio. Tokens bedeutsam?',
         'Ein "Token-Fenster" (Context Window) ist die Textmenge, die ein KI-Modell gleichzeitig "lesen" und berücksichtigen kann. 1 Token ≈ 0,75 Wörter oder 4 Zeichen. 1,05 Millionen Token = ~787.500 Wörter = ca. 6–7 durchschnittliche Romane gleichzeitig. Praktische Bedeutung: Man kann ein ganzes Buch, einen kompletten Code-Repository oder tausende E-Mails auf einmal analysieren. GPT-4 hatte 128.000 Token. GPT-5.4 mit 1,05 Mio. ist ein Quantensprung: Anwaltskanzleien können ganze Rechtsdatenbanken, Firmen ganze Wissensdatenbanken auf einmal durchsuchen.'),
        ('Wie kann das Alibaba-Modell mit 9 Mrd. Parametern grössere Modelle schlagen?',
         'Das ist eine der spannendsten KI-Entwicklungen 2026: Effizienz statt Grösse. Alibabas Qwen 3.5 Small (9B Parameter) schlägt Modelle mit 70–120 Mrd. Parametern durch drei Innovationen: 1) Mixture of Experts (MoE): Nur spezialisierte Teile des Netzwerks werden pro Aufgabe aktiviert. 2) Besseres Training-Datensatz: Qualität vor Quantität. 3) Quantisierung: Speichereffiziente Darstellung der Gewichte. Praktische Implikation: KI wird zum Massenprodukt. Wenn ein 9B-Modell auf einem Smartphone läuft und GPT-4-Qualität liefert, verändert das die gesamte Industrie.'),
        ('Was bedeutet "Open-Source 4K-Video" von LTX 2.3?',
         'LTX 2.3 von Lightricks ist ein Open-Source-Videomodell, das 4K-Videos (3840×2160 Pixel) aus Text-Prompts generiert. "Open Source" bedeutet: Der Code und die Gewichte sind frei verfügbar — jeder kann es lokal betreiben, modifizieren, kommerzialisieren. Konsequenz: Professionelle Videoproduktion (Werbung, Kurzbeiträge, sogar Nachrichtenbilder) wird deutlich günstiger. Aber auch: Deepfakes werden schwerer erkennbar. Die Verfügbarkeit von 4K-Open-Source-Video ist eine Demokratisierung der Videoproduktion — mit allen Chancen und Risiken.')
    ],
    'gemini-nutzer': [
        ('Was unterscheidet Gemini 3.0 von GPT-5.4 konkret?',
         'Stand März 2026: Gemini 3.0 (Google) vs GPT-5.4 (OpenAI) — die zwei dominanten KI-Assistenten. Hauptunterschiede: 1) Integration: Gemini ist tief in Google-Produkte (Gmail, Drive, Search, YouTube) integriert — GPT-5.4 braucht Drittanbieter-Integration. 2) Multimodalität: Beide können Text, Bild, Audio — Gemini führt bei Video (YouTube-Integration). 3) Nutzerbase: Geminis 750 Mio. kommen vor allem durch erzwungene Google-Integration (nicht freiwillig gewählt). 4) Benchmark: GPT-5.4 führt bei Reasoning-Tests, Gemini bei Suche und Wissensabfrage. Kein klarer Gesamtsieger.'),
        ('Warum verzögert Meta sein Modell "Avocado"?',
         'Meta\'s "Avocado" (Codename für das nächste Llama-basierte Frontier-Modell) wurde auf Mai 2026 verschoben, weil es Gemini 3.0 und GPT-5.4 in Benchmarks nicht erreicht. Meta steht unter doppeltem Druck: 1) Intern: Mark Zuckerberg hat $50 Mrd./Jahr KI-Investitionen versprochen — Ergebnisse werden erwartet. 2) Markt: Meta AI ist bereits in WhatsApp, Instagram, Facebook für 3 Mrd. Nutzer — ein schlechtes Modell würde massiven Reputationsschaden verursachen. Die Verzögerung ist ein seltenes Eingeständnis, dass Meta technisch hinterher ist.'),
        ('Was bedeutet Alphabets Cloud-Wachstum von +48% für den Markt?',
         'Google Cloud (GCP) wuchs Q4 2025 um +48% auf Jahresbasis auf ~$14 Mrd. Quartalseinnahmen. Zum Vergleich: AWS (Amazon) +20%, Azure (Microsoft) +33%. Zum ersten Mal überholt Google Microsoft im Cloud-Wachstumsraten. Warum jetzt? Gemini-Integration in Google Cloud ist ein starker Differentiator für Unternehmenskunden. Implikation: Der KI-Infrastruktur-Markt wird zu einem Drei-Spieler-Markt (AWS, Azure, GCP) mit Google als neuem ernsthaftem Kontrahenten. Für Investoren: Der $185 Mrd. Capex-Plan Alphabets signalisiert Langfristigkeit — auch wenn er kurzfristig die Margen drückt.')
    ],
    'openai-funding': [
        ('Was bedeutet eine $110-Mrd.-Finanzierung für OpenAIs Bewertung?',
         'Bei $110 Mrd. neuem Kapital mit einer Bewertung von etwa $300 Mrd. (letzte bekannte Runde) bedeutet das: OpenAI ist mit über $300 Mrd. bewertet — mehr als Exxon Mobil oder Nike. Zum Vergleich: Meta (Facebook) hat eine Marktkapitalisierung von ~$1,5 Bio. — OpenAI ist also noch deutlich kleiner, wächst aber exponentiell. Das $100 Mrd. AWS-Kooperationsvolumen ist noch bedeutsamer: Es bedeutet, dass OpenAIs Infrastruktur zu grossen Teilen auf Amazon läuft — eine strategische Abhängigkeit.'),
        ('Warum investieren Amazon, Nvidia und SoftBank gleichzeitig?',
         'Strategische Logik jedes Investors: Amazon/AWS: OpenAI-Workloads werden auf AWS laufen — direkter Cloud-Umsatz. Nvidia: OpenAI kauft massiv Nvidia-Chips — Investition sichert Absatz. SoftBank: Vision Fund 2 braucht KI-Unicorn-Exposure nach Fehlschlägen (WeWork). Alle drei profitieren von OpenAI\'s Wachstum, unabhängig davon, ob OpenAI selbst profitabel wird. Das Modell erinnert an die dot.com-Ära: Infrastrukturanbieter (Cisco, Intel) verdienten unabhängig davon, welches Internet-Startup überlebte.'),
        ('Wie verhält sich OpenAI zu Microsoft nach dieser Runde?',
         'Microsoft hat seit 2019 rund $13 Mrd. in OpenAI investiert und Azure als primäre Cloud genutzt. Mit dem neuen $100 Mrd. AWS-Deal verschiebt sich das: OpenAI diversifiziert seine Cloud-Abhängigkeit von Microsoft zu Amazon. Das ist ein strategischer Rückschlag für Microsoft — aber kein Bruch. Microsoft hat weiterhin exklusive Office-365/Copilot-Integrationsrechte. Die neue Kapitalrunde signalisiert aber: OpenAI emanzipiert sich von Microsoft und wird als eigenständiges Unternehmen aufgebaut. IPO-Spekulationen für 2027 nehmen zu.')
    ],
    'secular-talk-verliert': [
        ('Wer ist Prof. Mearsheimer und warum ist er so einflussreich?',
         'John J. Mearsheimer (geb. 1947) ist Professor für Politikwissenschaft an der University of Chicago und einer der prominentesten Vertreter des "Offensiven Realismus" in der Internationalen Beziehungstheorie. Hauptthese: Grossmächte konkurrieren zwingend um Dominanz — Kooperation und Demokratisierung ändern das nicht. Bekanntheit durch: Buch "The Tragedy of Great Power Politics" (2001), sein Ukraine-Krieg-Video (25 Mio. Views auf YouTube, 2015), sein China-Aufstiegs-Video. Kontrovers: Mearsheimer hat Russlands Invasion der Ukraine "vorhergesagt", weil er die NATO-Erweiterung als Provokation betrachtet. Das macht ihn gleichzeitig populär und umstritten.'),
        ('Was genau ist "Hormus-Problem unlösbar"?',
         'Mearsheimers Argument: 1) USA können Hormus militärisch "schützen" — aber das kostet massiven Aufwand (Minenräumung, Patrouille gegen IRGC-Schnellboote, Luftverteidigung gegen Drohnen). 2) Iran muss die Meerenge nicht "gewinnen" — nur unpassierbar teuer machen. Selbst wenn 90% der Tanker durch Hormus kommen, reicht die Unsicherheit aus, Ölpreise hoch zu halten. 3) Keine militärische Lösung: Um Hormus dauerhaft zu öffnen, müsste man Irans gesamte Küste und IRGC-Flotte kontrollieren — das ist eine dauerhafte Besatzungsaufgabe.'),
        ('Stimmen alle Geopolitik-Experten Mearsheimers Einschätzung zu?',
         'Nein, es gibt erheblichen Widerspruch: Pro-Mearsheimer: Ray McGovern (ex-CIA), Andrew Bacevich (Boston University). Contra-Mearsheimer: Max Boot (Washington Post): USA können Iran mit Luftmacht wirtschaftlich ruinieren ohne Bodentruppen. Kori Schake (AEI): Mearsheimers Realismus ignoriert die Kapazität des iranischen Volkes, das Regime zu stürzen. Fred Kaplan (Slate): Mearsheimer überschätzt Irans Resilienz und unterschätzt US-Technologie. Die Wahrheit liegt vermutlich dazwischen: Iran ist militärisch nicht besiegt, aber auch nicht unverwundbar.')
    ],
    'colbert-bomb-fun': [
        ('Hat Trump das wirklich gesagt?',
         'Ja. In einem NBC-Interview vom 12. März 2026 sagte Trump sinngemäss: "We hit Kharg a few more times just because, you know, why not." Das Zitat ist mehrfach dokumentiert und von NBC gesendet worden. Colbert zitiert hier direkte Originalaussagen — keine Satire-Erfindung. Die satirische Rahmung ("just for fun") ist eine redaktionelle Interpretation von Trumps lakonischem Stil. Trumps Aussage ist problematisch, weil sie Kriegshandlungen als Entertainment rahmt — was international Empörung auslöste.'),
        ('Was ist der "Hegseth-Spesenskandal" im Hintergrund?',
         'Pete Hegseth (Verteidigungsminister) soll laut mehreren Medienberichten (Politico, AP) erhebliche Ausgaben auf Regierungskosten verursacht haben. Details: Vorwürfe über Luxusessen ($500+/Person), die auf Pentagon-Konto abgerechnet wurden. Hegseth bestreitet die Vorwürfe. Kontext: Hegseth ist ein Fox-News-Moderator ohne militärische Führungserfahrung — die Berichte passen ins Narrativ von Inkompetenz. Colbert kombiniert diese Vorwürfe mit dem Krieg: Es wirkt wie Satire, ist aber teilweise faktisch belegt.'),
        ('Warum ist Satire über Krieg politisch und ethisch komplex?',
         'Argumente für Satire: 1) Demokratische Funktion: Macht Mächtige lächerlich, verhindert Autoritarismus. 2) Reichweite: Colbert erreicht 4 Mio. Zuschauer täglich — mehr als CNN Prime Time. 3) Emotionale Wirkung: Humor verarbeitet Trauma und Absurdität. Argumente dagegen: 1) Verharmlosung: Krieg mit 1.000+ Toten täglich als Comedy-Stoff zu nutzen, kann Realität verflachen. 2) Selektivität: Late Night macht nur über Trump Witze — was ist mit Biden-Jokes? 3) Chorpredigend: Colberts Publikum ist bereits anti-Trump — er bestärkt Überzeugungen, ändert keine.')
    ],
    'meidas-top-official': [
        ('Was ist MeidasTouch und wer steht dahinter?',
         'MeidasTouch wurde 2020 von den Brüdern Ben Meiselas, Jordan Meiselas und Brett Meiselas gegründet — alle drei sind Anwälte, keine Journalisten. Das Ziel von Anfang an: Anti-Trump-Medienorganisation produzieren, die viral geht. Finanzierung: Über 400.000 zahlende Abonnenten (MeidasTouch+), Werbung, demokratische Spendenaufrufe. MeidasTouch hat keine journalistischen Neutralitätsstandards — es ist ein politisches Medienunternehmen, das für die Demokraten kämpft. Äquivalent auf der rechten Seite: PragerU, The Daily Wire (Ben Shapiro).'),
        ('Wer ist ein "Top-Official" und warum tritt er zurück?',
         'MeidasTouch nennt keinen Namen — was journalistisch problematisch ist. Rücktrittsgerüchte bei Trump-Regierung sind häufig und oft übertrieben. Kontext: In Trump-Regierungen gab es historisch hohe Fluktuation (erste Amtszeit: über 90% Staff-Turnover in 4 Jahren). Ein einzelner Rücktritt wegen Iran-Krieg wäre nachrichtenwürdig — aber MeidasTouch\'s "PANICS"-Framing ist eindeutig übertrieben. Für verlässliche Information über tatsächliche Regierungsrücktritte: Reuters, AP oder Politico als Quellen nutzen.'),
        ('Wie unterscheidet sich Aktivisten-Media von Journalismus?',
         'Journalismus (Idealtypus): Faktentrennung von Meinung, multiple Quellen, Recht auf Erwiderung, redaktionelle Unabhängigkeit, Transparenz über Interessenkonflikte. MeidasTouch: Hat explizites Ziel (Trump schaden), keine Faktentrennung, keine republikanischen Gegenstimmen, kommerzielle und politische Interessenverquickung. Das bedeutet nicht, dass MeidasTouch alles falsch berichtet — aber der Kontext entscheidet, wie man Inhalte einordnet. Analogie: Ein Anwalt sagt auch manchmal die Wahrheit — aber immer aus einer Interessenposition heraus.')
    ],
    'predictive-gametheory': [
        ('Was ist "Spieltheorie" und wie wendet man sie auf Kriege an?',
         'Spieltheorie analysiert strategische Entscheidungen, wenn das Ergebnis von den Handlungen mehrerer Akteure abhängt. Kernkonzepte: Nash-Gleichgewicht (niemand profitiert von einseitiger Abweichung), Gefangenendilemma, Abschreckung. Angewendet auf Iran-Krieg: USA und Iran spielen ein "Chicken Game" — wer weicht zuerst aus? Iran\'s Kalkül: Wenn Iran kapituliert → Regimewechsel oder totale Demütigung. Also lieber Schmerz durch Krieg als sicherer Tod durch Kapitulation. USA\'s Kalkül: Wenn USA eskalieren → Hormus dauerhaft zerstört, Weltwirtschaftskrise. Also begrenzte Eskalation. Das Nash-Gleichgewicht ist ein dauerhafter Schmerz für beide Seiten — kein klarer Sieger, kein klarer Frieden.'),
        ('Wer ist Prof. Jiang Xueqin und welche akademische Position hat er?',
         'Prof. Jiang Xueqin ist ein chinesisch-kanadischer Historiker und Bildungsexperte, der an der Yale University und verschiedenen asiatischen Universitäten gelehrt hat. Er ist bekannt für seine Analysen zur chinesischen Bildungspolitik und zum US-China-Verhältnis. Sein YouTube-Kanal "Predictive History" hat er nach seiner akademischen Karriere gestartet — er kombiniert historische Analyse mit geopolitischen Prognosen. Wichtige Einschränkung: Als chinesisch-kanadischer Forscher bringt er eine nicht-westliche Perspektive, die wertvoll ist — aber seine Chinaanalysen könnten durch seinen Hintergrund geprägt sein.'),
        ('Was bedeutet Irans "Resilienz" konkret — warum kapituliert der Iran nicht?',
         'Mehrere Faktoren: 1) Ideologisch: Das islamische Revolutionsregime hat seit 1979 Martyrium und Widerstand als Kernidentität — Kapitulation würde das System delegitimieren. 2) Historisch: Iran hat eine 2.500-jährige Zivilisationsgeschichte als Grossmacht — "keine Kapitulation vor Fremden" ist ein nationales Narrativ. 3) Ökonomisch: Iran ist trotz Sanktionen wirtschaftlich überlebensfähig (Barter-Handel mit China, Russland, Schwarzmarktöl). 4) Militärisch: IRGC ist nicht besiegt — Raketen, Drohnen, Proxies bleiben operativ. 5) Bevölkerung: Auch regimekritische Iraner lehnen Unterwerfung unter USA ab (Nationalismus überlagert Regimekritik).')
    ],
    'secular-mearsheimer': [
        ('Was genau sind die "strukturellen Gründe" für US-Versagen laut Mearsheimer?',
         'Mearsheimers Kernargument besteht aus vier Strukturfaktoren: 1) Defensive Geographie: Iran hat zerklüftetes Gebirge (Zagros, Elburz) — optimal für Guerillakrieg. 2) Bevölkerungsgrösse: 88 Mio. Einwohner — USA können nicht genug Truppen bereitstellen. 3) Nationalismus: IRGC ist nicht nur Regimearmee — viele normale Iraner kämpfen gegen ausländische Besatzung. 4) Asymmetrie: Iran muss nur überleben — USA müssen "gewinnen". Diese Asymmetrie macht Guerillakrieg langfristig überlegen. Historische Belege: Vietnam, Afghanistan (Sowjet + USA), Irak.'),
        ('Warum hat Kulinski Mearsheimer eingeladen statt eines anderen Experten?',
         'Kulinski (Secular Talk) hat eine klare Buchung-Logik: Er sucht akademisch renommierte Experten, deren Argumente seine anti-interventionistische Haltung unterstützen. Mearsheimer ist der ideale Gast: Universität Chicago (Glaubwürdigkeit), Realist (anti-Interventionismus), bekanntes Gesicht. Alternative Experten, die Kulinski nicht einlädt: Max Boot (für Krieg), Kori Schake (skeptisch gegenüber Mearsheimer), Michael O\'Hanlon (nuancierter). Das ist Confirmation Bias in der Gastauswahl — legitim für einen Meinungskanal, problematisch wenn man es als Journalismus behandelt.'),
        ('Gibt es historische Beispiele für "Asymmetrie-Kriege", die Grossmächte verloren?',
         'Ja, mehrere: 1) Vietnam: USA 1965–1975 — militärisch überlegen, aber innenpolitisch gebrochen. 2) Afghanistan: Sowjets 1979–1989, USA 2001–2021 — beide kapitulierten gegenüber Taliban. 3) Algerien: Frankreich 1954–1962 — trotz totaler Kontrolle Kapitulation durch innenpolitischen Druck. 4) Tschetschenien: Russland 1994–1996 — erste Phase verloren, zweite Phase gewonnen durch totale Brutalität. Das Muster: Konventionelle Grossmacht verliert, wenn sie a) keine klaren Kriegsziele hat, b) die Kosten höher werden als der politische Wille trägt, c) Guerilla Zeit kaufen kann. Alle drei Faktoren sind beim Iran-Krieg erfüllt.')
    ],
    'tyt-maga': [
        ('Warum wendet sich Joe Rogan gegen den Iran-Krieg?',
         'Joe Rogan ist interessant, weil er 2024 explizit Trump unterstützt hat — seine Kritik am Iran-Krieg zeigt, dass selbst prominente Trump-Unterstützer Grenzen haben. Rogans Argumente (aus mehreren Podcast-Episoden): 1) "Wir wurden belogen über Kriegsgründe" — ähnlich wie Irak 2003. 2) "Libertarian"-Kern: Rogan ist libertär geprägt, also grundsätzlich anti-Interventionismus. 3) "No more forever wars" war Trumps Versprechen. Rogans Kritik ist politisch bedeutsam: Seine 15 Mio. Hörer sind überwiegend junge männliche Trump-Wähler — wenn diese sich abwenden, wird Midterms schwieriger.'),
        ('Was sind Midterm-Wahlen und warum sind sie für Trump relevant?',
         'Midterm-Wahlen finden in den USA in der Mitte der 4-jährigen Präsidialperiode statt — also November 2026 (18 Monate nach Trumps Amtsantritt Januar 2025). Gewählt werden: alle 435 Repräsentantenhaus-Sitze und 33 von 100 Senatssitzen. Historische Regel: Der Präsident verliert fast immer Sitze bei Midterms. Mit Iran-Krieg (unpopulär), hohen Ölpreisen und MAGA-Spaltung ist das Risiko für Republikaner besonders hoch. Wenn Demokraten das Repräsentantenhaus zurückgewinnen: Impeachment-Verfahren, War-Powers-Resolutionen, Untersuchungsausschüsse werden möglich.'),
        ('Wie reagiert Megyn Kelly auf den Iran-Krieg?',
         'Megyn Kelly (Ex-Fox-News-Moderatorin, jetzt eigener Podcast) hat sich in mehreren Episoden kritisch zum Iran-Krieg geäussert: "We didn\'t know what the exit strategy was." und "Trump promised no more wars." Kelly ist interessant, weil sie 2024 Trump unterstützt hat, aber jetzt kritisiert. Das signalisiert: Der Krieg spaltet Medien-Konservative nicht nur in der Basis, sondern auch in der Medienelite. Wenn Fox-nahe Stimmen (Kelly, Tucker Carlson) dagegen sind, verliert Trump seinen Medien-Schutzwall.')
    ],
    'btc-midterms': [
        ('Was sind Wettmärkte und wie zuverlässig sind sie als politischer Indikator?',
         'Politische Wettmärkte (Polymarket, PredictIt, Kalshi) erlauben es, auf politische Ergebnisse zu wetten — der Marktpreis spiegelt die kollektive Einschätzung der Teilnehmer. Historisch: Wettmärkte lagen bei US-Wahlen oft genauer als Umfragen (2024 Präsidentenwahl: Polymarket prognostizierte Trump-Sieg mit 65%, Umfragen zeigten 50/50). Limitierungen: Manipulierbar durch grosse Wetten, USA-zentriert (Wettende sind überwiegend US-/Westeuropäer). Für Midterms 2026: 50/50 ist ein Signal, dass der Markt keine klare Sicht hat — nicht, dass es wirklich 50/50 ist.'),
        ('Warum treffen Ölpreise MAGA-Wähler besonders hart?',
         'Geografische und demographische Logik: MAGA-Wählerbase konzentriert sich in ländlichen Gebieten, Suburbs und Kleinstädten — weite Pendlerdistanzen, kein öffentlicher Nahverkehr, hoher Benzinverbrauch. Vergleich: Manhattan-Bewohner (demokratisch) fährt kaum Auto — Ölpreis irrelevant. Wyoming-Rancher (republikanisch) fährt 50 km zur Arbeit und heizt mit Heizöl. Zusätzlich: MAGA-Basis hat durchschnittlich niedrigeres Einkommen — der relative Anteil von Energie an den Haushaltsausgaben ist höher. Politische Ironie: Trumps Krieg trifft primär Trump-Wähler.'),
        ('Welche Demokraten könnten von einer Midterm-Welle profitieren?',
         'Demografisch: Battleground-States (Arizona, Nevada, Wisconsin, Michigan, Pennsylvania) haben viele Wechselwähler. Wenn Ölpreise hoch bleiben und Kriegsmüdigkeit wächst, könnten Demokraten in diesen Staaten punkten. Kandidaten-Logik: Demokraten, die Krieg und Wirtschaft kombinieren ("Trump hat euch belogen — keine foreign wars, aber jetzt $5 Benzin"). Risiko: Demokraten brauchen eine positive Agenda, nicht nur Anti-Trump. Biden-Dämpfer: 2022 gewannen Demokraten trotz schwacher Biden-Zahlen wegen Dobbs/Abtreibung. 2026 brauchen sie ein ähnliches Mobilisierungsthema.')
    ],
    'pakman-danger': [
        ('Was genau meint Pakman mit "Verfassungsunterwanderung"?',
         'Pakman listet mehrere Muster: 1) Exekutivmacht ausweiten: Trump führt Krieg ohne Kongressgenehmigung (War Powers), verhängt Zölle ohne Kongressgenehmigung (Executive Orders). 2) Gerichtsbarkeit angreifen: DOJ-Umstrukturierung, Druck auf Richter, die Trump-kritische Urteile fällen. 3) Medienfreiheit einschränken: FCC-Drohungen, Druck auf Murdoch, Druck auf Ellison/CNN. 4) Zivilgesellschaft schwächen: DEI-Verbote, NGO-Funding-Entzug. Das Muster erinnert an Ungarn (Viktor Orbán): Keine offene Diktatur, aber schrittweise Erosion demokratischer Checks and Balances.'),
        ('Welche historischen Parallelen zieht Pakman?',
         'Pakman bezieht sich hauptsächlich auf: 1) Viktor Orbán/Ungarn: Demokratisch gewählt, dann schrittweise Verfassung geändert, Medien gleichgeschaltet, Justiz kontrolliert. 2) Recep Erdoğan/Türkei: Ähnliches Muster 2013–2017. 3) Venezuela Chávez: Wirtschaftspopulismus + Medienfeindlichkeit. Warum USA anders sein könnte: Stärkere Institutionen (Supreme Court, unabhängige Bundesstaaten, freie Presse), tiefere Demokratietradition. Pakman: "Das macht es schwieriger — nicht unmöglich." Kritik an Pakman: Er überschätzt möglicherweise die Gefährdung; alle diese Demokratieabbauprozesse brauchen mehrere Wahlperioden.'),
        ('Was wäre der Unterschied zwischen Trumps zweiter Amtszeit und einer Diktatur?',
         'Strukturell: Eine Diktatur hat keine freien Wahlen, keine unabhängige Justiz, keine freie Presse, keine Opposition. USA 2026: Midterms finden statt, Supreme Court urteilt gegen Trump (gelegentlich), CNN und MSNBC berichten kritisch, Demokratische Partei ist aktiv. Trump kann Dinge tun, die vorherige Präsidenten nicht taten — aber er ist noch durch Institutionen begrenzt. Die relevante Frage ist nicht "Ist das schon eine Diktatur?", sondern "In welche Richtung geht die Entwicklung?" Pakman argumentiert: Die Richtung ist demokratiegefährdend — auch wenn der Endpunkt noch nicht erreicht ist.')
    ],
    'meidas-live': [
        ('Warum hat dieser Livestream 232.000 Views?',
         'MeidasTouch hat eine grosse, loyale Basis von Anti-Trump-Aktivisten: ~400.000 zahlende Abonnenten, mehrere Millionen YouTube-Abonnenten. Für ihre Zielgruppe ist ein Livestream am Tag eines grossen politischen Ereignisses (16. März = Larijani-Tötung, Booker-Statement) ein Pflichtprogramm. 232.000 Views zeigt: Das ist ein echter, engagierter Audience-Kanal — nicht grosses Mainstream-TV, aber bedeutend für die progressive Online-Community.'),
        ('Was ist "Meidas-Film" und was deckt er auf?',
         'MeidasTouch produziert auch Dokumentarfilme und längere Video-Analysen — "Meidas-Film" ist vermutlich ein Kurzfilm über spezifische Iran-Kriegsfehler. Konkrete Details sind im Livestream-Titel nicht enthalten. MeidasTouch-Produktionen sind bekannt für: Stark gerahmte Anti-Trump-Narrative, selektive Faktenauswahl, emotionale Mobilisierung. Ihre Wirkung: Als politische Mobilisierung effektiv, als Journalismus problematisch.'),
        ('Ist es legitim, Aktivisten-Media in einem Nachrichtenfeed zu haben?',
         'Ja — mit expliziter Einordnung. Der Wert von MeidasTouch, TYT und Brian Tyler Cohen liegt nicht in neutraler Information, sondern in: 1) Spiegel des progressiven Diskurses: Was bewegt linke US-Aktivisten? 2) Signalwirkung: Themen, die dort viral gehen, werden oft später von Mainstream-Medien aufgegriffen. 3) Reichweite: MeidasTouch erreicht Wähler, die CNN nicht schauen. 4) Mobilisierungseffekte: Zeigt politische Energie, die Wahlen beeinflussen kann. Wichtig: Nie als Primärquelle für Fakten nutzen — immer mit Reuters, AP oder CNN gegenprüfen.')
    ],
    'msnbc-booker-yt': [
        ('Wer ist Senator Cory Booker und warum ist er wichtig in dieser Debatte?',
         'Cory Booker (D-NJ) ist seit 2013 US-Senator für New Jersey. Er ist bekannt für sehr lange Senat-Reden (bis zu 25 Stunden), ausgeprägten Aktivismus und starke Medienpräsenz. Booker ist einer der wenigen Senatoren, der War Powers Resolutions konsequent einreicht. Sein politischer Hintergrund: Bürgermeister Newark, 2020 Präsidentschaftskandidat (ausgestiegen). Warum jetzt? Booker sieht den Iran-Krieg als historische Chance, Trumps Verfassungsverstösse zu dokumentieren — für die Geschichte, nicht nur für den aktuellen Kampf.'),
        ('Was passiert, wenn der Kongress eine War Powers Resolution verabschiedet?',
         'Rechtlich: Concurrent Resolution (gemeinsamer Beschluss) geht zum Präsidenten — dieser kann sie ignorieren (keine Gesetz-Wirkung) oder theoretisch vetoen. ABER: Nach War Powers Act §5(c) ist sie bindend, wenn sie vom Plenum beider Kammern verabschiedet wird — ohne Möglichkeit des Präsidenten-Vetos. Diese Interpretation ist rechtlich umstritten und nie vor Gericht endgültig geklärt. Realistisches Szenario: Selbst wenn die Resolution verabschiedet wird, würde Trump sie ignorieren — was eine Verfassungskrise auslösen würde.'),
        ('Wie reagiert die republikanische Partei auf die War-Powers-Debatte?',
         'Gespalten: 1) Hawks (Neokonservative, Militärverbündete): Unterstützen den Krieg, sehen War Powers als verfassungswidrige Beschränkung des Commander-in-Chief. 2) Libertarians/MAGA-Isolationisten (Rand Paul, Thomas Massie): Sind gegen den Krieg, unterstützen War Powers Resolutions — ungewöhnliche Allianz mit Demokraten. 3) Mehrheit GOP: Schweigt — zu riskant, sich gegen Trump zu stellen, aber auch gegen einen unpopulären Krieg gestimmt zu werden. Das ist Trumps Schwäche: Er hat keine homogene Partei hinter sich.')
    ],
    'colbert-nato-hormus': [
        ('Was zeigen die MarineTraffic-Daten über Hormus?',
         'MarineTraffic.com ist eine öffentliche Schiffspositionsdatenbank, die AIS-Signale aller Handelschiffe aggregiert. In der Hormus-Strasse zeigt MarineTraffic derzeit: ~40–60% weniger Tankerverkehr als vor dem Krieg (normale Rate: 20–21 Mio. Barrel/Tag). Die verbliebenen Tanker fahren mit Kriegsversicherung (Lloyd\'s of London) — Versicherungsprämien sind um 800–1.200% gestiegen. Interessant: Chinesische Tanker (ohne westliche Versicherung) fahren weiterhin durch Hormus — Iran greift sie nicht an, um China nicht zu verärgern.'),
        ('Was bedeutet "Everybody passed" bei NATO-Hormus?',
         'Beim NATO-Sondergipfel zu Hormus stimmten alle europäischen Mitglieder gegen einen Militäreinsatz: Deutschland (Scholz: "Kein Krieg ohne UN-Mandat"), Frankreich (Macron: "Priorität: diplomatische Lösung"), UK (Starmer: "Bereit für Nachrichtendienst-Kooperation, aber kein Kampfeinsatz"), Italien, Spanien, Polen. Nur Australien (kein NATO-Mitglied) signalisierte Bereitschaft zur Marinepräsenz. Das "Everybody passed" ist für Trump politisch demütigend — er hatte auf Bündnis-Solidarität gesetzt, die er jahrelang untergraben hat.'),
        ('Hat Satire jemals politische Entscheidungen beeinflusst?',
         'Historisch: Ja, in mehreren Fällen. 1) Jon Stewart (Daily Show) und Walter Reed-Skandal 2007: Stewarts Berichterstattung über schlechte Veteranenbehandlung erzwang Kongress-Anhörungen und Reformen. 2) John Oliver (Last Week Tonight) über Privatgefängnisse: Beeinflusste öffentliche Meinung, politische Partei-Positionen änderten sich. 3) Stephen Colbert bei White House Correspondents\' Dinner 2006: Direkte Konfrontation mit Bush, massiver medialer Nachhall. Aber: Satire ändert keine Köpfe — sie bestärkt bestehende Überzeugungen. Politische Wirkung entsteht durch Mobilisierung, nicht Überzeugung.')
    ],
    'kimmel-epstein': [
        ('Was ist der Epstein-Zusammenhang, den Kimmel anspricht?',
         'Jeffrey Epstein-Akten: Im Januar 2025 wurden Teile der versiegelten Gerichtsakten zum Epstein-Netzwerk veröffentlicht. Sie enthielten Namen von Prominenten, die Epsteins Kindesmissbrauchsnetzwerk möglicherweise nutzen. Trump wurde mehrfach in Epstein-Kontexten genannt (private Flüge, Clubs). Die "Ablenkungsthese": Wenn Trump wusste, dass die Epstein-Akten politisch schädlich werden, hätte ein Krieg das Thema verdrängt. Diese These ist: Politisch verbreitet im linken Diskurs, aber faktisch unbewiesen. Kimmels Satire macht daraus einen Witz — nicht eine belegte Behauptung.'),
        ('Hatte Trump wirklich den Krieg nach einer Stunde für gewonnen erklärt?',
         'Kimmels Aussage bezieht sich auf einen Tweet und ein NBC-Interview vom 28. Februar 2026 (Tag 1), in dem Trump schrieb: "IRAN IS ALREADY CAPITULATING. THIS WAR IS EFFECTIVELY OVER." Das war nach den ersten Angriffswellen — bevor Iran massiv zurückschlug und Hormus blockierte. Das Zitat ist faktisch korrekt und mehrfach dokumentiert. Trumps Vorhersage war offensichtlich falsch — was Kimmel zum Comedy-Stoff macht. Das ist eines der wenigen Beispiele, wo Satire direkten Faktenbezug hat.'),
        ('Wie reagiert Kimmels Publikum auf politische Satire im Vergleich zu früher?',
         'Late Night hat sich seit 2016 dramatisch politisiert. Vor Trump (2015): Carson, Leno, Letterman machten über beide Parteien gleichmässig Witze. Seit Trump: Colbert, Kimmel, Fallon, Meyers fokussieren stark auf Anti-Trump-Satire. Konsequenz: Late Night verlor konservative Zuschauer (Ratings sanken 2017–2020), gewann aber jüngere progressive Zuschauer. Kimmels Ratings sind heute ~50% niedriger als 2014 — aber sein YouTube-Kanal kompensiert das. Das Geschäftsmodell hat sich geändert: Viral-Clips auf YouTube wichtiger als lineare TV-Einschaltquoten.')
    ],
    'kimmel-desaster': [
        ('Was waren die Oscars 2026 und gab es politische Momente?',
         'Die Oscars 2026 fanden am 9. März 2026 statt — 9 Tage nach Kriegsbeginn. Mehrere Oscar-Gewinner nutzten ihre Reden politisch: Dokumentarfilm-Gewinner ("War\'s Children", über Jemens Kinder) widmeten den Preis den Opfern in Bandar Abbas. Schauspielerin aus dem Iran mit US-Arbeitserlaubnis dankte der iranischen Bevölkerung. Regisseur eines Geopolitik-Dramas: "This award goes to everyone who still believes in diplomacy." Kimmel als Gastgeber moderierte die politischen Momente mit typischer Ironie — versuchte die Balance zu halten.'),
        ('Was genau ist die "Iran-Drohung gegen Kalifornien"?',
         'IRGC-Sprecher drohte am 12. März vage, die USA "auf ihrem eigenen Boden" zu treffen. Spätere staatliche iranische Medien präzisierten: Iran könnte Kyberoperationen gegen US-Infrastruktur durchführen. "Angriff auf Kalifornien" ist eine dramatische Vereinfachung durch Kimmel — die Drohung bezog sich auf Cyber-/Drohnenkapazitäten gegen US-Militäreinrichtungen, nicht auf eine physische Invasion. Trotzdem: Irans Drohnenkapazitäten (Shahed-Reihe) wurden 2022–2024 in der Ukraine getestet. Direktangriff auf US-Boden ist militärisch sehr unwahrscheinlich — Cyber-Angriffe sind real.'),
        ('Warum sagt Trump "Everything is a great success" trotz offensichtlicher Probleme?',
         'Das ist ein gut dokumentiertes Trump-Kommunikationsmuster: Immer positive Framing, unabhängig von der Realität. Psychologische Analyse: Trump versteht Kommunikation als Performance, nicht als Informationsvermittlung. "Winning" und "Success" sind Markenbegriffe, keine faktischen Aussagen. Politische Logik: Basis-Wähler wollen Siege hören — Eingeständnisse schwächen das Narrativ. Historisch: Trump hat auch COVID-Tode als "weniger als erwartet" geframt, Wahlverlust 2020 als "gestohlen". Im Iran-Krieg-Kontext: Die Diskrepanz zwischen Trumps Rhetorik und Realität (Hormus blockiert, 6 US-Tote) ist grösser als je zuvor.')
    ],
    'colbert-iran-fist': [
        ('Wer ist Mojtaba Khamenei und was bedeutet "Iron Fist"?',
         'Mojtaba Khamenei (geb. 1969) ist Sohn des getöteten Obersten Führers Ali Khamenei. Er gilt als ultrakonservativer Hardliner, der für brutale Niederschlagung der Proteste 2019 ("Blutiger November": ~1.500 Tote) verantwortlich gemacht wird. Westliche Medien nannten ihn "Iron Fist of Iran" wegen seiner Rolle beim Sicherheitsapparat. Religiöse Legitimität: Mojtaba ist kein Grossayatollah — im schiitischen System fehlt ihm die geistliche Qualifikation. Er wurde über den Expertenrat (Assembly of Experts) zur Notlösung eingesetzt. Langfristig: Seine Legitimität im religiösen Establishment ist fraglich.'),
        ('Welche anderen Late-Night-Moderatoren werden von Trump angegriffen?',
         'Trump hat in der zweiten Amtszeit mehrere Late-Night-Hosts via Truth Social und X angegriffen: Stephen Colbert ("unfair coverage, should be fired"), Jimmy Kimmel ("a disgrace to television"), Seth Meyers ("worst ratings in history"), John Oliver ("not even a US citizen, why is he commenting?"). Hintergrund: FCC-Vorsitzender Carr hat signalisiert, dass Late-Night-Sender Lizenzprobleme riskieren wenn sie "biased" sind. Das ist eine direkte Drohung gegen die Pressefreiheit — was die betroffenen Moderatoren in eine seltsame Doppelrolle versetzt: Sie sind gleichzeitig Satiriker und Betroffene.'),
        ('Warum ist Colberts Satire über FCC-Drohungen besonders?',
         'Colbert macht Witze über Drohungen gegen sich selbst — das ist meta-satirisch: Er benutzt das Medium (Late Night TV), das bedroht wird, um die Drohung zu demaskieren. Das ist demokratisch funktional: Wenn die Satire unterdrückt würde, wäre sie verschwunden. Solange Colbert sendet, zeigt das, dass die FCC-Drohung bisher wirkungslos ist. Gleichzeitig: Die Selbstzensur-Wirkung ("chilling effect") ist nicht messbar im Programm — vielleicht gibt es Witze, die Produzenten nicht mehr machen lassen.')
    ],
    'colbert-shellfish': [
        ('Was genau ist der "Hegseth-Spesenskandal"?',
         'Pete Hegseth (Verteidigungsminister) wurde von Politico, AP und The Atlantic beschuldigt, Regierungsausgaben missbräuchlich zu nutzen. Konkrete Vorwürfe: Mehrere Luxusdinners ($400–600 pro Person) in Washington DC auf Pentagon-Konto, Nutzung eines Pentagon-Fahrzeugpools für private Termine. Hegseth bestreitet alle Vorwürfe. Kontext: Hegseth ist ein Fox News-Moderator ohne Regierungserfahrung, der wegen seiner Trump-Loyalität zum Defense Secretary ernannt wurde. Die Spesenskandal-Berichte passen in ein Narrativ von Inkompetenz und Arroganz — aber die Beweise sind bisher nur von anonymen Quellen.'),
        ('Wann erklärte Trump den Krieg für "beendet"?',
         'Trump erklärte an mindestens drei Gelegenheiten den Iran-Krieg für "beendet" oder "fast vorbei": 1) Tag 1 (28. Feb): "Iran is already capitulating." 2) Tag 5 (4. März): "We\'ve achieved all our objectives." 3) Tag 12 (11. März): "Iran wants to make a deal, the war is basically over." Alle drei Aussagen waren faktisch falsch — Iran kämpfte weiter, Hormus blieb blockiert. Colbert sammelt diese Zitate für seinen Wochenz-Überblick. Das Format "Trump sagte X, Realität ist Y" ist Colberts effektivstes Satiremuster.'),
        ('Warum machen Waffenstillstandsgespräche bisher keinen Fortschritt?',
         'Drei strukturelle Hindernisse: 1) Maximalpositionen: USA fordern vollständige iranische Kapitulation (nukleares Programm, IRGC-Auflösung, Führungswechsel). Iran will Kriegsende ohne Regimewechsel-Garantie — unmöglich mit US-Maximalforderungen. 2) Vermittler fehlen: Qatar und Oman (historische Iran-Vermittler) sind durch Hormus-Blockade selbst betroffen. Schweiz könnte vermitteln — aber US-Überflugdebatte hat ihre Neutralität belastet. 3) Trump-innenpolitik: Waffenstillstand ohne "Sieg" würde Trump innenpolitisch schwächen — er braucht entweder Eskalation oder einen klaren Sieg, nicht Kompromiss.')
    ],
    'kimmel-award': [
        ('Was ist der "imaginäre Preis" für Trump in Kimmels Segment?',
         'Kimmel vergibt regelmässig satirische "Worst Week" oder "Award of Contradiction" Preise — oft als Urkunde oder Trophäe gestaltet, die im Studio gezeigt wird. Im Kontext des Waffenstillstand-Dementis: Kimmel gibt Trump einen "Award for Most Optimistic Interpretation of Military Failure" oder ähnlich. Das Segment kombiniert Kimmels typischen Stil: echte Trumps-Zitate nebeneinanderstellen, die sich widersprechen, dann mit feierlicher Ironie kommentieren.'),
        ('Wie oft sagt Trump öffentlich Dinge, die Iran widerspricht?',
         'Der 18. März war das mindestens dritte Mal: 1) Tag 5: "Iran wants peace" — Iran: "Wir kämpfen bis zum Sieg." 2) Tag 10: "Waffenstillstandsgespräche laufen" — Iran: "Es gibt keine Gespräche." 3) Tag 18: "Iran kommt auf uns zu" — Iran: "Wir lehnen jede Kommunikation ab." Das Muster ist diplomatisch katastrophal: Wenn USA und Iran sich nicht einmal einig sind, ob Gespräche stattfinden, sind Verhandlungen unmöglich. Kimmel macht daraus Comedy — aber das zugrundeliegende Kommunikationsproblem ist ein reales diplomatisches Desaster.'),
        ('Ist Kimmels Satirik politisch wirksam oder ist es eine Echo-Chamber?',
         'Echo-Chamber-Argument: Kimmels Publikum ist 80%+ demokratisch/liberal. Die Satire bestärkt bereits vorhandene Überzeugungen. Keine republikanischen Wähler werden durch Kimmel überzeugt. Gegenargument: Mobilisierung ist wichtiger als Überzeugung. Kimmels Clips werden auf TikTok und Instagram geteilt — erreichen junge Menschen, die kein lineares TV schauen. 2022-Midterms: Überraschend gutes Abschneiden der Demokraten wurde teilweise auf Social-Media-Mobilisierung zurückgeführt. Politikwissenschaftliche Forschung: Satire erhöht politisches Bewusstsein und Wahlbeteiligung bei jungen Wählern — auch wenn sie keine Meinungen ändert.')
    ]
}

# Build replacement string for each article
for article_id, questions in questions_map.items():
    q_array = ',\n    '.join([
        f'{{\n      q: "{q[0]}",\n      a: "{q[1]}"\n    }}' 
        for q in questions
    ])
    questions_field = f'\n  questions: [\n    {q_array}\n  ],\n  links:'
    
    # Find "article_id": { ... links: and insert questions before links
    old_links = f'\"{article_id}\": {{'
    
    # Find the links: line for this article and add questions before it
    # We need to find the pattern within this article's block
    # Strategy: find the article block and add questions field before links:
    
    # Simple approach: find '  links: [' after the article ID and before the next article
    # We'll use a marker approach
    # Find exact position: "  links: [" within the article block
    
    # Get article block boundaries
    start_marker = f'"{article_id}": {{'
    start_pos = content.find(start_marker)
    if start_pos == -1:
        print(f"WARN: article {article_id} not found")
        continue
    
    # Find next article start or end of ARTICLES
    # Look for next '"word-word": {' pattern after this article
    next_article_pos = len(content)
    import re
    for m in re.finditer(r'\n\"[\w-]+\": \{', content[start_pos+10:]):
        next_article_pos = start_pos + 10 + m.start()
        break
    
    article_block = content[start_pos:next_article_pos]
    
    # Find 'links: [' in the article block and add questions before it
    links_pos = article_block.find('\n  links: [')
    if links_pos == -1:
        print(f"WARN: no links in {article_id}")
        continue
    
    q_js = ',\n    '.join([
        '{{\n      q: "{}",\n      a: "{}"\n    }}'.format(
            q[0].replace('"', '\\"').replace('\n', ' '),
            q[1].replace('"', '\\"').replace('\n', ' ')
        )
        for q in questions
    ])
    insert_text = f'\n  questions: [\n    {q_js}\n  ],'
    
    new_article_block = article_block[:links_pos] + insert_text + article_block[links_pos:]
    content = content[:start_pos] + new_article_block + content[next_article_pos:]
    print(f"Added questions to: {article_id}")

with open('/home/user/workspace/newsfeed/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\nDone. Total chars: {len(content)}")
