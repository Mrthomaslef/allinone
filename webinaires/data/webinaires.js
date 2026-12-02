// Données des webinaires (embarquées pour fonctionner hors-ligne et en file://).
// Les temps "t" sont au format "mm:ss" ou "h:mm:ss" et pointent dans la vidéo YouTube.
window.WEBINAIRES_DATA = [
  {
    id: "stacoffe",
    kind: "video",
    title: "Douleurs lombaires — focus SpineJack",
    subtitle: "Fractures vertébrales, équilibre sagittal, SpineJack, cimentoplastie, BVNA, RF facettaire",
    date: "2026-12-02",
    speakers: "Dr Nicolas Stacoffe (radiologie interventionnelle, HCL Lyon Sud)",
    organizer: "Stryker",
    youtubeId: "-texqrVMpaI",
    duration: "1 h 10",
    theme: "Rachis",
    color: "#1d4ed8",
    note: "Le titre annonçait BVNA, RF, BTA et cryothérapie : l'exposé a porté à 90 % sur le SpineJack et la cimentoplastie. La cryothérapie n'a pas été abordée. Les valeurs ⚠︎ étaient peu audibles.",
    points: [
      { t: "0:00", title: "Le corset seul est « archaïque »", text: "Il ne restaure ni la hauteur ni la cyphose. Avec un Kümmell (fente liquidienne), il ne consolidera jamais." },
      { t: "5:10", title: "L'équilibre sagittal guide tout", text: "Risque de fracture adjacente si <b>SVA &gt; 6 cm</b> ou cyphose locale &gt; 11°." },
      { t: "10:02", title: "Le ciment ne fait pas casser au-dessus", text: "C'est la maladie ostéoporotique. Pas de cimentation prophylactique des vertèbres adjacentes." },
      { t: "14:07", title: "Indications : AO A1, A2, A3 (A3.1)", text: "Fractures thoraco-lombaires en compression. A4 = contre-indication. B, C ou déficit neurologique = chirurgie." },
      { t: "15:04", title: "Aller vite", text: "Sujet jeune traumatique : dans la semaine (adolescent : impératif). Patients de 40 à 60 ans : jusqu'à environ 10 jours." },
      { t: "19:00", title: "2 implants, voie bipédiculaire", text: "Le plus gros qui passe (vert &gt; bleu &gt; jaune). Poignée vers la tête ou les pieds." },
      { t: "24:40", title: "Sentir l'implant", text: "Dur puis « ça lâche » : le cal cède, la hauteur revient. Trop facile : Kümmell, ou implant hors de la vertèbre (psoas)." },
      { t: "26:42", title: "Ciment bipédiculaire, haute viscosité", text: "Le deuxième trocart fait baisser la pression intravertébrale, donc moins de fuite. Toujours tasser à la fin." },
      { t: "28:54", title: "Corset retiré et mise en charge à J0", text: "Ambulatoire possible, kinésithérapie à 3 semaines, imagerie et consultation à 1 mois." },
      { t: "36:40", title: "Toujours adresser au rhumatologue", text: "Traitement de fond de l'ostéoporose (bisphosphonates, dénosumab)." }
    ],
    sections: [
      { t: "1:03", title: "📐 Équilibre sagittal : pourquoi restaurer la hauteur", html: `
        <ul>
          <li><b>EOS</b> debout, taille 1/1 : paramètres pelviens, spinaux, SVA.</li>
          <li><b>Incidence pelvienne = pente sacrée + version pelvienne</b> (l'incidence est constante). Lordose lombaire théorique ≈ IP/2 + 27 ; cyphose thoracique théorique ≈ 0,75 × LL.</li>
          <li>Les fractures font ↑ la cyphose et ↓ la lordose. Le patient compense par une rétroversion du bassin, une extension des hanches puis une flexion des genoux, jusqu'à la décompensation.</li>
          <li>Correction de la cyphose : <b>kyphoplastie 4 à 8°</b>, <b>vertébroplastie 0,5 à 3°</b> (Jennings, <i>Radiology</i> 2020).</li>
          <li>Restaurer la hauteur normalise la pression intradiscale. Fracture sternale « en Z » chez les grands cyphotiques.</li>
        </ul>
        <div class="box tip"><b>Astuce</b> — Le scanner est fait couché, donc il sous-estime le tassement debout. En aigu, la perte de hauteur et l'angle sont sous-estimés.</div>` },
      { t: "11:42", title: "🩻 Clinique, classifications, bilan", html: `
        <ul>
          <li>Fractures ostéoporotiques 83 %, traumatiques 14 %, puis oncologiques. Surtout la <b>charnière thoraco-lombaire</b>.</li>
          <li>Douleur mécanique positionnelle, perte d'autonomie, gêne respiratoire, parfois <b>douleur abdominale</b>.</li>
          <li>Surmortalité d'environ 30 % à 10–15 ans ; hospitalisation dans 10 à 20 % des cas.</li>
          <li>Classifications : <b>Genant</b>, <b>AO Spine</b>, <b>DGOU OF1 à OF5</b> <button class="ts" data-t="12:33">12:33</button></li>
          <li><b>IRM préopératoire</b> : classer la fracture, éliminer une lésion ligamentaire, chercher les autres fractures récentes (biais de l'essai du <i>NEJM</i> 2009) <button class="ts" data-t="37:09">37:09</button></li>
        </ul>
        <div class="box red"><b>Drapeaux rouges</b> — Traumatisme minime, fracture haute située, antécédent néoplasique : électrophorèse des protéines et IRM.</div>` },
      { t: "14:07", title: "🔧 SpineJack : technique pas à pas", html: `
        <p><b>Preuves :</b> essai <b>SPICO</b> (sujets jeunes traumatiques, 95 patients) et essai <b>SAKOS</b> (ostéoporose, 152 patients : SpineJack contre kyphoplastie, moins de fractures adjacentes à 12 mois). Remboursé depuis 2020.</p>
        <div class="sizes"><div class="sz" style="background:#ca8a04">Ø 4,2<small>jaune</small></div><div class="sz" style="background:#2563eb">Ø 5,0<small>bleu</small></div><div class="sz" style="background:#16a34a">Ø 5,8<small>vert</small></div></div>
        <p class="mut">Diamètre du pédicule recommandé ≥ implant + 0,8 mm <button class="ts" data-t="18:35">18:35</button></p>
        <dl class="kv">
          <div><dt>Bilan <button class="ts" data-t="20:40">20:40</button></dt><dd>IRM, consultations d'anesthésie et de RI, NFS-plaquettes et CRP. Bilan de coagulation seulement en cas d'anomalie clinique <span class="unc">⚠︎</span></dd></div>
          <div><dt>Anesthésie <button class="ts" data-t="22:03">22:03</button></dt><dd>AG de préférence (anesthésie locale avec prémédication possible chez le sujet âgé). Décubitus ventral, &lt; 1 h.</dd></div>
          <div><dt>Antibioprophylaxie</dt><dd>Céfazoline 2 g (clindamycine 900 mg si allergie), SFAR/SPILF 2023.</dd></div>
          <div><dt>Guidage</dt><dd>TDM-scopie, scopie seule ou <b>CBCT</b> (le plus confortable).</dd></div>
        </dl>
        <ol class="steps">
          <li><b>Abord bipédiculaire</b> : trocarts 11 G biseautés (± aiguille Chiba 19 G) <button class="ts" data-t="22:50">22:50</button></li>
          <li><b>Échange sur broche</b> : ne jamais dépasser le mur antérieur.</li>
          <li><b>Forage, tassement trabéculaire, fantôme</b> <button class="ts" data-t="23:30">23:30</button></li>
          <li><b>Implants</b> enfoncés jusqu'à la butée, axe de la poignée sur le pli interfessier, <b>déploiement progressif en alternant droite et gauche</b>. L'implant ne se referme pas <button class="ts" data-t="24:00">24:00</button></li>
          <li><b>Retrait du porte-implant</b> : la canule de travail reste en place.</li>
          <li><b>Ciment VertaPlex HV</b> : bone fillers de 0,9 cc (jaune) et 1,8 cc (bleu et vert), pont de ciment droite-gauche. Environ 2 à 3 fillers en thoracique et 3 à 4 en lombaire <button class="ts" data-t="26:42">26:42</button></li>
          <li><b>Retrait</b> : demi-tour antihoraire, <b>tasser le ciment</b>, un point de suture <button class="ts" data-t="28:30">28:30</button></li>
        </ol>` },
      { t: "29:43", title: "💡 Trucs et astuces de l'orateur", html: `
        <ul>
          <li>Faire une <b>vraie incision d'environ 1 cm</b> en ouvrant le fascia, sinon risque d'hématome <button class="ts" data-t="16:20">16:20</button></li>
          <li><b>Fracture A2 (split)</b> : implant vert long qui ponte le fragment d'avant en arrière <button class="ts" data-t="38:20">38:20</button></li>
          <li><b>Fracture A3.1</b> : la ligamentotaxis réduit le fragment postérieur, à condition d'opérer tôt.</li>
          <li><b>Les implants ne doivent pas se toucher en avant.</b> En thoracique, corps vertébral <b>triangulaire</b> : ne pas être trop latéral.</li>
          <li>Préférer la <b>voie transpédiculaire</b> : en parapédiculaire, la canule peut perdre le trajet.</li>
          <li>Viser l'<b>anatomie</b> et ne pas surcorriger. Si le plateau est très fracturé, ne pas trop ouvrir.</li>
          <li>Pédicules &lt; 5 mm : faisable sous TDM ou CBCT (série HCL de 151 SpineJack, dont 51 sur pédicules fins) <button class="ts" data-t="39:40">39:40</button></li>
          <li>Mieux vaut <b>une petite fuite que pas assez de ciment</b>.</li>
        </ul>
        <div class="box tip"><b>Résultats HCL</b> — Série CBCT de 118 procédures : 100 % des implants bien placés, aucune complication majeure, environ 80 % de la hauteur perdue récupérée, 76 % en ambulatoire <button class="ts" data-t="34:44">34:44</button></div>
        <ul>
          <li>SpineJack et vissage du bassin dans le même temps sous AG <button class="ts" data-t="42:35">42:35</button></li>
          <li>Pédiatrie : dès 11 ans (surtout entre 14 et 15 ans) <button class="ts" data-t="43:04">43:04</button></li>
          <li>Oncologie : seulement 3 études rétrospectives ; l'équipe préfère la cimentoplastie ou le ballonnet <button class="ts" data-t="29:31">29:31</button></li>
        </ul>` },
      { t: "32:11", title: "📣 Fake news de la cimentoplastie", html: `
        <div class="myth"><i>« Ça fait casser au-dessus »</i><br>Non : c'est la maladie ostéoporotique et le déséquilibre sagittal.</div>
        <div class="myth"><i>« Un caillou dans la chaussure »</i><br>Le PMMA est biocompatible, avec un module de Young proche de celui de l'os, et agit comme une colle (aspect « en flocons »).</div>
        <div class="myth"><i>« Le patient sera raide »</i><br>Le segment mobile, ce sont les disques et les articulaires postérieures, pas l'os.</div>
        <div class="myth"><i>« C'est un geste de chirurgien »</i><br>Aucune laminectomie dans l'expérience de l'équipe. Les radiologues interventionnels font ce geste depuis 1984.</div>` },
      { t: "44:59", title: "🩺 Consultation à 1 mois : la douleur résiduelle", html: `
        <dl class="kv">
          <div><dt>Douleur précoce (dans les 24 h)</dt><dd>Complication : fracture d'une transverse, d'une côte ou d'un pédicule, infection, <b>erreur d'étage</b>. Imagerie rapide.</dd></div>
          <div><dt>Douleur similaire qui réapparaît</dt><dd>Traitement insuffisant ou nouvelle fracture : <b>IRM à 1 mois</b>, nouvelle vertébroplastie.</dd></div>
          <div><dt>Douleur différente, non fracturaire</dt><dd>Discopathie Modic 1, arthropathie articulaire postérieure, déséquilibre global ou syndrome postural de fatigue.</dd></div>
        </dl>` },
      { t: "46:49", title: "⚡ Modic 1, BVNA et RF des facettes", html: `
        <p><b>Infiltration intradiscale</b> : nette amélioration à 1 mois, pas de différence à 1 an (essai PREDISC <span class="unc">⚠︎</span>).</p>
        <div class="box red"><b>Risque de spondylodiscite</b> — Une complication infectieuse a été rapportée après une infiltration intradiscale.</div>
        <p><b>BVNA (Intracept)</b> <button class="ts" data-t="48:02">48:02</button> : RF bipolaire du nerf basivertébral, au <b>tiers postérieur et à mi-hauteur</b> du corps vertébral. Lombalgie de plus de 6 mois avec Modic 1 (ou 2) de L3 à S1.</p>
        <p><b>RF des branches médiales</b> <button class="ts" data-t="50:10">50:10</button> :</p>
        <ol class="steps">
          <li>Bloc test (lidocaïne ou ropivacaïne) : <b>baisse de l'EVA ≥ 50 % = bloc positif</b>.</li>
          <li>Stimulation sensitive puis motrice : paravertébraux <b>sans mouvement des membres inférieurs</b>.</li>
          <li>Lésion à <b>70–80 °C</b> (&gt; 60 °C dans tous les cas), 1 à 2 cycles, avec corticoïdes contre la névrite thermique.</li>
        </ol>
        <p><b>Syndrome postural de fatigue</b> <button class="ts" data-t="51:50">51:50</button> : déséquilibre sagittal, douleur thoracique avec EVA de 3 à 5, femmes surtout, aggravé par la station debout ou assise prolongée. Dure 6 à 10 mois.</p>` },
      { t: "52:24", title: "💬 Questions-réponses", html: `
        <ul>
          <li><b>Infections après SpineJack ?</b> Aucune dans leur série (ni sur environ 1 200 vis percutanées).</li>
          <li><b>SpineJack ou cimentoplastie simple ?</b> <button class="ts" data-t="54:39">54:39</button> Au cas par cas : 9° chez une personne de 60 ans en charnière → SpineJack ; 92 ans, 20° et multiples fractures → cimentoplastie simple sous sédation.</li>
          <li><b>Quel seuil d'angle de cyphose ?</b> <button class="ts" data-t="56:42">56:42</button> Pas de seuil universel (10–15° souvent cité) ; 15° en T12 pèse plus que 15° en L4. Pas de données de haut niveau de preuve.</li>
          <li><b>Cimenter les vertèbres adjacentes ?</b> <button class="ts" data-t="1:01:49">1:01:49</button> Non.</li>
        </ul>` }
    ],
    chapters: [
      ["0:00","Corset et stratégie thérapeutique"],["1:03","Équilibre sagittal : EOS, incidence pelvienne, SVA"],["6:39","Classification AO Spine et choix du traitement"],
      ["8:01","Vertébroplastie, kyphoplastie : historique"],["9:03","Pourquoi traiter : mortalité et morbidité"],["10:02","Le ciment ne fait pas casser les adjacentes"],
      ["11:42","Clinique et drapeaux rouges"],["12:33","Genant et DGOU (OF1–OF5)"],["14:07","SpineJack : SPICO, SAKOS, indications"],
      ["15:04","Délai : traiter dans la semaine"],["16:20","Principe du SpineJack et incision"],["18:35","Kit et implants (4,2 / 5,0 / 5,8 mm)"],
      ["20:40","Bilan préopératoire (IRM)"],["21:41","Coagulation et taille des pédicules"],["22:03","Intervention : anesthésie, abord bipédiculaire"],
      ["24:00","Déploiement des implants"],["26:42","Cimentation"],["28:54","Suites postopératoires"],["29:31","Oncologie"],["29:43","Trucs et astuces"],
      ["32:11","Fake news de la cimentoplastie"],["34:44","Série HCL : 118 SpineJack sous CBCT"],["36:00","Pour ou contre"],["37:09","Kümmell et sélection (NEJM 2009)"],
      ["38:20","Cas : fractures A2 et A3"],["39:40","Petits pédicules"],["42:35","Sujet jeune : SpineJack + vissage du bassin"],["43:04","Pédiatrie"],
      ["44:59","Consultation à 1 mois"],["46:49","Modic 1 : infiltration intradiscale"],["48:02","BVNA"],["49:15","Arthropathie articulaire postérieure"],
      ["50:10","Bloc test et RF des branches médiales"],["51:50","Syndrome postural de fatigue"],["52:24","Questions : infections"],
      ["54:39","SpineJack ou cimentoplastie chez le sujet âgé ?"],["56:42","Angle de cyphose locale : quel seuil ?"],["1:00:59","Compagnonnage Stryker"],["1:01:49","Cimenter les adjacentes ?"]
    ]
  },
  {
    id: "morton",
    kind: "video",
    title: "Cryoablation du syndrome de Morton",
    subtitle: "Physiopathologie, échecs de la neurectomie, neurolyse, échographie, technique de cryoneurolyse sous scanner, résultats et cas",
    date: "2026-09-24",
    speakers: "Dr Barbara Piclet (chirurgie du pied, Centre du Pied Marseille, past-présidente AFCP) · Pr Thomas Le Corroller (radiologie, AP-HM)",
    organizer: "Boston Scientific",
    youtubeId: "2Mv7zfekKj8",
    duration: "1 h 22",
    theme: "Pied",
    color: "#7c3aed",
    note: "Partie chirurgicale (Dr Piclet) de 3:00 à 26:00, partie radiologie interventionnelle (Pr Le Corroller) de 26:00 à 53:00, puis questions-réponses. Transcription automatique : quelques noms propres sont approximatifs.",
    points: [
      { t: "28:00", title: "La névralgie de Morton est un symptôme", text: "Celui d'un trouble statique de l'avant-pied : orthèses plantaires et étirements de la chaîne postérieure <b>avant</b> tout geste, et à garder ensuite quel que soit le résultat." },
      { t: "5:00", title: "Ce n'est pas un névrome", text: "Fibrose périneurale (qui fait mal) et démyélinisation (qui fait taire le nerf), sans prolifération tumorale : on parle de <b>pseudonévrome</b>." },
      { t: "30:05", title: "Échographie indispensable, seuil ≥ 5 mm", text: "En dessous, épaississement : pas de cryo. Chercher une bursite, vérifier les plaques plantaires et les signes d'hyperappui. Toujours corréler à la clinique." },
      { t: "65:05", title: "Ne traiter que les patients vraiment gênés", text: "EVA &gt; 5, idéalement ≥ 7, après au moins 12 mois de traitement conservateur. Annoncer <b>75 à 80 % d'efficacité</b>, pas 100 %." },
      { t: "54:35", title: "Contre-indications", text: "Formelle : <b>algodystrophie / SDRC</b> (scintigraphie au moindre doute). Relative : Raynaud, microangiopathie (troubles trophiques des orteils décrits)." },
      { t: "43:05", title: "Anesthésie locale suffisante", text: "5 ml de lidocaïne en sous-cutané, puis <b>bloc intermétatarsien</b> : 5 ml de ropivacaïne dans la bourse (reflux à la déconnexion). Ambulatoire, sans sédation." },
      { t: "45:00", title: "Un seul cycle court", text: "Plus petite cryosonde, congélation de 3 min 30 à 4 min, <b>sans dépasser 30 %</b>. Glaçon d'environ 10–12 mm qui couvre le canal métatarsien sans menacer peau, coussinet ni plaque plantaire." },
      { t: "48:34", title: "Profondeur minimale 35 mm", text: "Mesurée de la peau à l'extrémité de la sonde, pour ne pas geler la peau interdigitale. Gant d'eau chaude sur la peau." },
      { t: "47:09", title: "6 semaines sans impact", text: "Appui immédiat, pas de chaussure de décharge, mais ni sport, ni randonnée, ni talons : risque de <b>fracture de tête métatarsienne</b> (l'os gelé ne se répare pas avant 6 semaines)." },
      { t: "71:02", title: "Deux espaces : jamais en même temps", text: "Deux glaçons risquent un infarctus de la tête de M3. Traiter un espace, attendre 3 à 6 mois. Le 2ᵉ espace peut devenir douloureux une fois le 3ᵉ soulagé." }
    ],
    sections: [
      { t: "5:00", title: "🧠 Physiopathologie : ce n'est pas un névrome", html: `
        <ul>
          <li>Histologie : inflammation périneurale, <b>fibrose</b>, prolifération vasculaire, aucune prolifération tumorale. « La fibrose comprime et fait mal, la démyélinisation fait taire le nerf. »</li>
          <li>EMG : ralentissement focal de la conduction dans un seul espace, très spécifique ; utile en cas de névralgie <b>sans</b> image échographique.</li>
          <li>Nerf digital plantaire commun le plus touché : <b>3ᵉ espace (66 %)</b>, 2ᵉ espace (32 %) <button class="ts" data-t="17:48">17:48</button></li>
          <li><b>Anastomose de Hovelacque</b> (branche du nerf plantaire latéral vers le 3ᵉ nerf) dans 70 % des pieds : explique des échecs de neurectomie, invisible en imagerie <button class="ts" data-t="18:10">18:10</button></li>
          <li>Canal métatarsien inextensible (Morvan) : ligament intermétatarsien transverse profond au plafond, superficiel au plancher. Le nerf s'angule à 45°, jusqu'à 90° en talons <button class="ts" data-t="14:30">14:30</button></li>
          <li><b>Bourse intermétatarsienne</b> (constante aux 2ᵉ et 3ᵉ espaces, 2–3 cm) : compresseur supplémentaire <button class="ts" data-t="16:40">16:40</button></li>
          <li>Rigidité du fascia périneural (C. Stecco, Padoue) : piste de recherche <button class="ts" data-t="15:20">15:20</button></li>
        </ul>` },
      { t: "7:18", title: "🔍 Pourquoi la neurectomie échoue (1 fois sur 4)", html: `
        <ul>
          <li>Neurectomie : encore la technique de référence en 2012 ; 40 à 70 % de troubles sensitifs digitaux persistants, 6 à 14 % de névromes d'amputation <button class="ts" data-t="6:34">6:34</button></li>
          <li>Astuce : simuler l'engourdissement par une infiltration anesthésique avant de décider.</li>
          <li>Quatre pistes d'échec : <b>mauvais diagnostic</b>, conflit mécanique persistant (bursite), échec technique (variations anatomiques), douleur chronique / sensibilisation centrale.</li>
          <li>Facteurs favorisants : IMC élevé, pronation de l'avant-pied, hypermobilité cubo-M4, rétraction du système suro-achilléo-plantaire (toxine botulinique comme test), <b>FHL</b> (hallux limitus fonctionnel) <button class="ts" data-t="10:58">10:58</button></li>
          <li>Cas : femme de 48 ans, instabilité métatarso-cunéenne méconnue, deux ans perdus.</li>
        </ul>
        <div class="box red"><b>« Morton jamais seul »</b> — Examiner la marche, le premier rayon, le Lisfranc, le Chopart, la cheville, le genou et le bassin.</div>` },
      { t: "19:21", title: "🔪 Les options chirurgicales", html: `
        <ul>
          <li>1979, G. Gauthier : section isolée du ligament intermétatarsien, 83 % d'amélioration.</li>
          <li>1989, P. Diebold : <b>neurolyse vraie</b> (dissection épineurale et traitement de la cause) <button class="ts" data-t="19:45">19:45</button></li>
          <li>Neurolyse 94 % de bons résultats contre 88 % pour la neurectomie ; reprises 2 % contre 5 %. Plus on attend, moins le nerf récupère <button class="ts" data-t="20:23">20:23</button></li>
          <li>Ère percutanée (2002, Espagne) : neurolyse + ostéotomies métatarsiennes percutanées <button class="ts" data-t="21:09">21:09</button> ; section échoguidée du ligament complète dans seulement 87,5 % (étude cadavérique 2022) <button class="ts" data-t="22:05">22:05</button></li>
          <li>Morton du 3ᵉ espace = le « meilleur Morton » ; prudence sur le 2ᵉ espace <button class="ts" data-t="23:32">23:32</button></li>
        </ul>` },
      { t: "24:16", title: "🦶 Traitement conservateur et infiltration", html: `
        <ul>
          <li>Perdre du poids, étirements (planche inversée), semelles même à la maison, chaussettes à orteils, <b>renforcement musculaire</b> de toute la chaîne.</li>
          <li>Infiltration échoguidée : efficace dans 70 à 80 % des cas, épuisement au-delà de 1 an, 33 % de chirurgie secondaire. Plus efficace si précoce et lésion &lt; 5 mm <button class="ts" data-t="25:00">25:00</button></li>
          <li>Ne pas répéter une infiltration inefficace : atrophie graisseuse et des interosseux après 3–4 injections <button class="ts" data-t="32:00">32:00</button></li>
        </ul>
        <div class="box tip"><b>Conclusion du Dr Piclet</b> — Opérer le moins possible. Morton mécanique : chirurgie mécanique ± section du ligament. <b>Morton d'allure neurologique : meilleure indication de la cryoablation.</b> Neurectomie en dernière intention <button class="ts" data-t="25:49">25:49</button></div>` },
      { t: "28:25", title: "🩻 Diagnostic et échographie", html: `
        <ul>
          <li>Diagnostic clinique : pression bidigitale de l'espace et <b>signe de Mulder</b>.</li>
          <li>Pseudonévrome en amont du ligament métatarsien transverse profond, à la bifurcation des nerfs digitaux propres ; coupes <b>sagittales</b> <button class="ts" data-t="29:02">29:02</button></li>
          <li>Diamètre <b>≥ 5 mm</b> = pseudonévrome. La compression chasse le liquide de la bourse et dégage le nerf <button class="ts" data-t="30:05">30:05</button></li>
          <li>IRM : un diamètre &gt; 5 mm existe aussi chez des asymptomatiques ; 28 % de Morton sur deux espaces voisins.</li>
          <li>Si l'échographie n'est pas faite par un échographiste de confiance : la refaire soi-même.</li>
        </ul>` },
      { t: "33:55", title: "❄️ Cryoneurolyse : principe et littérature", html: `
        <ul>
          <li>Lésion nerveuse de bas grade (Sunderland II–III), dégénérescence wallérienne. Contrairement à la RF, le tissu de soutien reste intact : <b>pas de névrome post-ablation</b> <button class="ts" data-t="34:00">34:00</button></li>
          <li>Séries : Cazzato (Strasbourg, IRM, 20 patients, JVIR 2016), Lam (Liverpool, écho, 20 patients, 2023), Moulin (Hôpital américain, écho, 54 patients, CVIR 2024, 88 % de succès) <button class="ts" data-t="35:32">35:32</button></li>
          <li>Série AP-HM sous scanner : 20 patients (thèse du Dr A. Berrahal), 75 % de satisfaction, résultats maintenus à 3–4 ans, une fracture de tête métatarsienne. <b>Pas de corticoïdes pendant le geste</b> (facteur confondant) <button class="ts" data-t="39:09">39:09</button></li>
          <li>Amélioration parfois retardée : meilleur à 8 mois qu'à 6 semaines (EVA et score EFAS) <button class="ts" data-t="41:42">41:42</button></li>
        </ul>` },
      { t: "42:50", title: "🔧 Technique pas à pas (sous scanner)", html: `
        <ol class="steps">
          <li><b>Bilan</b> : avis d'un chirurgien de l'avant-pied, échographie et IRM préopératoires <button class="ts" data-t="37:15">37:15</button></li>
          <li><b>Anesthésie</b> : aiguille 25 G, 5 ml de lidocaïne par voie commissurale, puis spinale 22 G en tandem jusqu'au col métatarsien et <b>5 ml de ropivacaïne</b> dans la bourse <button class="ts" data-t="43:05">43:05</button></li>
          <li><b>Test de la cryosonde</b> (obligatoire, médico-légal) : immersion complète, glaçon d'environ 20 mm <button class="ts" data-t="43:49">43:49</button></li>
          <li><b>Cryosonde 17 G</b> par une moucheture de 2–3 mm, parallèle à la spinale, enfoncée d'au moins 35 mm.</li>
          <li><b>Congélation</b> : paliers de 5, 10, 20 puis 30 %, sans dépasser 30 %, pendant 3 min 30 à 4 min, un seul cycle. 2–3 contrôles scanner pendant la formation du glaçon <button class="ts" data-t="45:00">45:00</button></li>
          <li><b>Réchauffement actif court</b> (10–15 s), juste pour retirer la sonde <button class="ts" data-t="55:30">55:30</button></li>
          <li><b>Fermeture</b> par 4–5 stéristrips, pansement au sec 72 h <button class="ts" data-t="46:05">46:05</button></li>
        </ol>
        <dl class="kv">
          <div><dt>Suites</dt><dd>Appui immédiat, paracétamol + AINS. Orthèses à reprendre à 6 semaines. Arrêt de travail adapté au métier (jusqu'à 6 semaines si métier physique) <button class="ts" data-t="78:02">78:02</button></dd></div>
          <div><dt>Contrôle à 6 semaines</dt><dd>IRM injectée : pseudonévrome souvent plus gros mais <b>non rehaussé</b>, rehaussement de la bourse adjacente attendu, petit œdème des têtes métatarsiennes normal <button class="ts" data-t="37:53">37:53</button></dd></div>
        </dl>` },
      { t: "47:49", title: "🧩 Cas cliniques", html: `
        <ul>
          <li><b>Femme de 35 ans</b>, 3ᵉ espace, pseudonévrome de 9 mm, échec d'infiltration : positionnement idéal, contrôle excellent <button class="ts" data-t="47:49">47:49</button></li>
          <li><b>Femme de 40 ans</b>, pseudonévrome de 3 cm : traiter le <b>nerf porteur en amont</b> avec un glaçon de 10–12 mm, inutile de geler tout le névrome <button class="ts" data-t="48:59">48:59</button></li>
          <li><b>Sportive de 55 ans</b>, 2ᵉ espace : Morton guéri mais <b>fracture trabéculaire plantaire de la tête de M2</b> à 6 semaines → chaussure de décharge 4 semaines, bonne évolution <button class="ts" data-t="50:05">50:05</button></li>
          <li><b>Femme de 65 ans</b>, 1ᵉʳ espace avec hallux rigidus : faisable, en évitant les sésamoïdes <button class="ts" data-t="51:30">51:30</button></li>
        </ul>
        <div class="box red"><b>À reconnaître</b> — Un œdème médial ou latéral de la tête métatarsienne est normal ; une anomalie du versant <b>plantaire</b> est une fracture.</div>` },
      { t: "53:35", title: "💬 Questions-réponses", html: `
        <ul>
          <li><b>Contre-indications ?</b> SDRC (formelle), Raynaud et microangiopathie (relatives) <button class="ts" data-t="54:35">54:35</button></li>
          <li><b>Cryo après échec chirurgical ?</b> Possible après neurolyse ; résultats médiocres après neurectomie (anastomose laissée : plutôt reprise chirurgicale) <button class="ts" data-t="56:19">56:19</button></li>
          <li><b>Chirurgie après cryo ?</b> Oui, mais seulement une neurectomie (plus de neurolyse possible) <button class="ts" data-t="59:50">59:50</button></li>
          <li><b>Ressaut sans douleur neuropathique ?</b> Plutôt section du ligament, avec traitement de la cause mécanique <button class="ts" data-t="61:28">61:28</button></li>
          <li><b>Deux espaces douloureux</b> (environ 20 %) : chirurgie (neurolyse des deux) ou cryo en deux temps espacés de 3–6 mois <button class="ts" data-t="71:02">71:02</button></li>
          <li><b>Toujours mal après cryo, voire pire ?</b> Nerf incomplètement traité : reprendre rapidement avec un glaçon un peu plus gros <button class="ts" data-t="74:50">74:50</button></li>
          <li><b>Morton neurologique ou mécanique ?</b> Surtout la clinique ; un nerf douloureux non augmenté de volume fait chercher un facteur mécanique <button class="ts" data-t="75:36">75:36</button></li>
          <li><b>IRM injectée ?</b> Inutile au diagnostic ; intéressante après la cryo <button class="ts" data-t="79:27">79:27</button></li>
          <li><b>Cotation ?</b> Aucune pour l'instant <button class="ts" data-t="80:12">80:12</button> · Workshop Boston Scientific à l'hôpital Sainte-Marguerite le 19 janvier <button class="ts" data-t="81:13">81:13</button></li>
        </ul>` }
    ],
    chapters: [
      ["0:00","Introduction (Boston Scientific)"],["3:00","Dr Piclet : 200 ans d'histoire du Morton"],["5:00","Ce n'est pas un névrome"],["6:34","Risques de la neurectomie"],
      ["7:18","Pourquoi la neurectomie échoue"],["8:31","Réinterroger, réexaminer"],["9:00","Imagerie spécialisée"],["10:58","Facteurs favorisants"],["12:31","FHL et Morton"],
      ["14:30","Canal métatarsien inextensible"],["15:20","Fascias (C. Stecco)"],["16:40","Bourse intermétatarsienne"],["17:48","Anatomie et anastomose de Hovelacque"],
      ["19:21","Section du ligament, neurolyse"],["21:09","Ère percutanée"],["23:32","Opérer ou ne pas opérer ?"],["24:16","Traitement conservateur"],["25:00","Infiltrations"],
      ["25:49","Conclusion du Dr Piclet"],["26:30","Pr Le Corroller : la névralgie est un symptôme"],["28:25","Clinique et signe de Mulder"],["29:02","Échographie du canal métatarsien"],
      ["31:05","Stratégie thérapeutique"],["32:55","Principe de la cryoablation"],["34:00","Cryoneurolyse"],["35:32","Littérature"],["37:15","Série AP-HM sous scanner"],
      ["39:09","Résultats"],["42:50","Vidéo : anesthésie et bloc"],["43:49","Test de la cryosonde"],["45:00","Congélation et contrôles scanner"],["46:05","Pansement et suites"],
      ["47:49","Cas 1 : 35 ans, 3ᵉ espace"],["48:59","Cas 2 : pseudonévrome de 3 cm"],["50:05","Cas 3 : fracture de tête de M2"],["51:30","Cas 4 : 1ᵉʳ espace"],
      ["52:34","Messages clés"],["53:35","Questions : contre-indications"],["55:11","Protection cutanée et paramètres"],["56:19","Cryo après chirurgie"],
      ["58:40","Technique du bloc intermétatarsien"],["59:50","Chirurgie après cryo"],["61:28","Ressaut sans douleur"],["65:05","Sélection des patients (EVA)"],
      ["71:02","Deux espaces symptomatiques"],["73:48","Neurone convergent"],["75:36","Neurologique ou mécanique ?"],["77:32","Suites : appui, arrêt de travail"],
      ["79:27","IRM injectée"],["80:12","Cotation"],["81:13","Workshop Sainte-Marguerite"]
    ]
  },
  {
    id: "osteocool",
    kind: "link",
    title: "Masterclass OsteoCool — RF vertébrale",
    subtitle: "RF bipolaire refroidie, stratégie RCP des métastases rachidiennes, thermocouples, cas entre centres",
    date: "2026-11-26",
    speakers: "Formation Medtronic (4 cours)",
    organizer: "Medtronic",
    theme: "Rachis · Oncologie",
    color: "#c2410c",
    url: "../masterclass-osteocool/"
  },
  {
    id: "sims-ri-2025",
    kind: "link",
    title: "Journée SIMS RI 2025",
    subtitle: "39 interventions « Pourquoi je fais… » : infiltrations, RF des géniculés, embolisations, kystes, doigts à ressaut…",
    date: "2025-12-13",
    speakers: "Journée SIMS « Actualités en imagerie interventionnelle », Paris",
    organizer: "SIMS",
    theme: "Toutes articulations",
    color: "#0f766e",
    url: "https://mrthomaslef.github.io/resume-sims-interventionnel-2025/"
  }
];
