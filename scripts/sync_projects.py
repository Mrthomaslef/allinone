#!/usr/bin/env python3
"""
Synchronise automatiquement tous les dépôts en production de @Mrthomaslef
et génère `projects.json` avec leurs titres, descriptions, catégories, vrais logos officiels et URLs live.
"""
from __future__ import annotations
import json
import os
import re
import urllib.parse
import urllib.request

GITHUB_USERNAME = "Mrthomaslef"

KNOWN_METADATA = {
    "idees-design": {
        "title": "Idées Design — Carnet d'idées",
        "subtitle": "Mes idées de design à partager : objets imprimés en 3D, déco, typographie · vue 3D interactive, rendus, fiche d'impression & STL à télécharger · 3 idées : lettres murales RADIO B à rayures, cadre à perles et plaque aux deux fémurs (scanner) des chefs de clinique",
        "category": "daily-tools",
        "emoji": "💡",
        "prodUrl": "https://mrthomaslef.github.io/idees-design/",
        "logoUrl": "assets/idees-design-icon.svg?v=1",
    },
    "cockpit-cochin": {
        "title": "Cockpit Cochin — Bureau Radio B",
        "subtitle": "Tableau de bord du bureau : mes vacations matin/après-midi, garde (senior + interne), staffs / cours / Cas du mardi / réunions, planning des internes de la semaine et accès direct aux outils · flux pour le compagnon ESP32 · aucune donnée patient",
        "category": "medical-imaging",
        "emoji": "🎛️",
        "prodUrl": "https://mrthomaslef.github.io/cockpit-cochin/",
        "logoUrl": "assets/cockpit-cochin-icon.svg?v=1",
    },
    "materiel-bloc": {
        "title": "Matériel Bloc RI — Abaques Cryo · RF · ECT",
        "subtitle": "Abaques de tous les constructeurs (Boston Scientific, Siemens, IceCure, Medtronic Cool-tip & OsteoCool, LeVeen, RITA, Celon, STAR…) à l'échelle avec sources · planificateur sonde/marge · ECT : minuteur bléomycine 8–40 min, dose, tension VGD · matériel de la semaine suivante (Agenda RI anonymisé, stock & commande)",
        "category": "medical-imaging",
        "emoji": "🧊",
        "prodUrl": "https://mrthomaslef.github.io/materiel-bloc/",
        "logoUrl": "assets/materiel-bloc-icon.svg?v=1",
    },
    "tradingvue": {
        "title": "TradingVue — Mes favoris & graphiques bourse",
        "subtitle": "Mes 12 listes TradingView (246 symboles : Bourse euro/us, chine, Crypto eur/mkt/usd, Vs btc/eth/bnb…) · interface verticale façon app TradingView (onglets, logos, prix live toutes les 10 s) · graphiques plein écran avec EMA 9/21, croisements ▲▼ & Hull Suite 55 · ratios & formules calculés · Explorer hausses/baisses",
        "category": "daily-tools",
        "emoji": "📈",
        "prodUrl": "https://mrthomaslef.github.io/tradingvue/",
        "logoUrl": "assets/tradingvue-icon.svg?v=1",
    },
    "marches-predictifs": {
        "title": "Marchés Prédictifs",
        "subtitle": "Probabilités des grands événements (géopolitique, élections, France, Fed, IA…) agrégées depuis Polymarket, Kalshi & Manifold + prix du Bitcoin estimé mois par mois · màj horaire",
        "category": "daily-tools",
        "emoji": "🔮",
        "prodUrl": "https://mrthomaslef.github.io/marches-predictifs/",
        "logoUrl": "assets/marches-predictifs-icon.svg?v=3",
    },
    "bestrepo": {
        "title": "BestRepo — Meilleurs dépôts GitHub",
        "subtitle": "122 dépôts GitHub les plus étoilés classés en 12 centres d'intérêt (IA locale, DICOM, Second Brain, PWA, auto-hébergement, jeux…) · À quoi ça sert, comment t'en servir & commande à copier",
        "category": "daily-tools",
        "emoji": "⭐",
        "prodUrl": "https://mrthomaslef.github.io/bestrepo/",
        "logoUrl": "assets/bestrepo-icon.svg?v=1",
    },
    "microbio": {
        "title": "Microbio — Pancarte microbiologique",
        "subtitle": "Coller le bilan Orbis → pancarte claire jour par jour (biologie, hémocultures, ECBU, dépistages) · portage BMR/BHRe, comparateur d'antibiogrammes, charges virales & synthèse CRH · 100 % local",
        "category": "clinical-calc",
        "emoji": "🧫",
        "prodUrl": "https://mrthomaslef.github.io/microbio/",
        "logoUrl": "assets/microbio-icon.svg?v=1",
    },
    "lecteur-bd": {
        "title": "Lecteur BD — Mes BD du Drive sur iPhone",
        "subtitle": "Liseuse de BD branchée sur Mon Drive · lecture case par case (détection auto des cases, zoom guidé) · 183 albums par séries avec vraies couvertures · reprise de lecture & albums hors-ligne",
        "category": "daily-tools",
        "emoji": "📚",
        "prodUrl": "https://mrthomaslef.github.io/lecteur-bd/",
        "logoUrl": "assets/lecteur-bd-icon.svg?v=1",
    },
    "scan-doc": {
        "title": "ScanDoc AI — Scanner iPhone vers Mon Drive",
        "subtitle": "Scanner de documents papier iPhone sans filigrane · Filtre Couleur Magique, OCR Apple Vision, renommage IA en 3 formats & rangement automatique dans Mon Drive",
        "category": "daily-tools",
        "emoji": "📸",
        "prodUrl": "https://mrthomaslef.github.io/scan-doc/",
        "logoUrl": "assets/scan-doc.svg?v=1",
    },
    "pokemon-play-it": {
        "title": "Pokémon : À toi de jouer ! (Play It! 1999)",
        "subtitle": "JCC Pokémon 1999 sur mobile · 228 cartes FR, Boosters, Création de Deck (mode auto 30/60 cartes, Énergies illimitées), Duel IA, Multijoueur & Tutoriel Juliette",
        "category": "games-family",
        "emoji": "🃏",
        "prodUrl": "https://mrthomaslef.github.io/allinone/pokemon-play-it/",
        "logoUrl": "pokemon-play-it/assets/icon.svg?v=10",
    },
    "uncensored": {
        "title": "UNCENSORED·OS — DeepSeek V4.1 & Abliterated AI",
        "subtitle": "Client API Venice AI & OpenRouter pour grands modèles Abliterated 306B+ (DeepSeek V4.1 Flash 1017, Qwen 3.8, GLM 5.3, Dolphin) · Studio Red-Team & Comparateur",
        "category": "daily-tools",
        "emoji": "🔓",
        "prodUrl": "https://mrthomaslef.github.io/allinone/uncensored/",
        "logoUrl": "uncensored/assets/icon.svg?v=1",
    },
    "recherche-d-appartement": {
        "title": "Appart côté Bois — Recherche de location",
        "subtitle": "Annonces SeLoger/Logic-Immo, Bien'ici & PAP collectées 2×/jour · Paris 12e côté bois, Saint-Mandé, Vincennes côté château, Charenton · Carte datée, galerie de toutes les photos & candidature médecin en 1 bouton",
        "category": "daily-tools",
        "emoji": "🏡",
        "prodUrl": "https://mrthomaslef.github.io/recherche-d-appartement/?v=4",
        "logoUrl": "assets/recherche-d-appartement-icon.svg?v=1",
    },
    "carte-et-abonnement": {
        "title": "Pass Zoo de Vincennes & MNHN — Billets & Abonnements",
        "subtitle": "Portefeuille mobile hors-ligne des 2 Pass Annuels SOLO (Parc Zoologique de Paris, Jardin des Plantes, Grande Galerie, Musée de l'Homme) · QR Codes & PDF",
        "category": "daily-tools",
        "emoji": "🦒",
        "prodUrl": "https://mrthomaslef.github.io/carte-et-abonnement/",
        "logoUrl": "assets/carte-et-abonnement-icon.svg?v=1",
    },
    "pdf-master": {
        "title": "PDF Master — Lecteur & Éditeur Ultra-Fluide",
        "subtitle": "Lecteur & éditeur PDF sans fioritures (Texte, Signature, Surligneur, Tampons, Rotation, Fusion) · 100% local Mobile & Ordi",
        "category": "daily-tools",
        "emoji": "📄",
        "prodUrl": "https://mrthomaslef.github.io/pdf-master/",
        "logoUrl": "assets/pdf-master-icon.svg?v=1",
    },
    "anatomie-quiz": {
        "title": "IMAIOS Anatomy Quiz — Membre Supérieur",
        "subtitle": "Quiz interactif sur les 92 planches IMAIOS e-Anatomy (Coupes axiales, Nerfs, Artères, Veines, Muscles, Os) · 4 modes de révision",
        "category": "medical-imaging",
        "emoji": "🦾",
        "prodUrl": "https://mrthomaslef.github.io/allinone/anatomie-quiz/",
        "logoUrl": "anatomie-quiz/assets/icon.svg",
    },
    "archive-sims": {
        "title": "Archive SIMS — Congrès 2017-2024",
        "subtitle": "157 fiches illustrées (419 images clés) des congrès SIMS 2017 Genou, 2019 Hanche, 2022 Main & poignet, 2024 Pied & cheville · orateurs, L'essentiel + À retenir, recherche, favoris",
        "category": "medical-imaging",
        "emoji": "🦴",
        "prodUrl": "https://mrthomaslef.github.io/archive-sims/",
        "logoUrl": "assets/archive-sims-icon.svg?v=2",
    },
    "resume-sims-interventionnel-2025": {
        "title": "SIMS Interventionnel 2025 — Fiches résumés",
        "subtitle": "39 fiches illustrées (153 diapos) de la journée SIMS du 13/12/2025 : écho re-live, battles géniculés, Lisfranc, rachis, bassin, embolisations",
        "category": "medical-imaging",
        "emoji": "🩻",
        "prodUrl": "https://mrthomaslef.github.io/resume-sims-interventionnel-2025/",
        "logoUrl": "assets/resume-sims-interventionnel-2025-icon.svg?v=2",
    },
    "schemas-ri": {
        "title": "Schémas de RI — Atelier interactif",
        "subtitle": "9 schémas isométriques animés : scopie, biopsie, cimentoplastie, RF, cryoablation, infiltration écho, vissage, sclérothérapie KOA, électrochimiothérapie",
        "category": "medical-imaging",
        "emoji": "🩻",
        "prodUrl": "https://mrthomaslef.github.io/schemas-ri/",
        "logoUrl": "assets/schemas-ri-icon.svg?v=1",
    },
    "infiltration-sous-echo": {
        "title": "Infiltrations sous Échographie — Guide SIMS",
        "subtitle": "37 gestes écho-guidés · 295 Planches · Intégrale des 33 Gel Contact & Vidéos SIMS",
        "category": "medical-imaging",
        "emoji": "💉",
        "prodUrl": "https://mrthomaslef.github.io/infiltration-sous-echo/?v=8",
        "logoUrl": "assets/infiltration-sous-echo-icon.svg?v=1",
    },
    "assurance": {
        "title": "AssurImpôts & Contrats",
        "subtitle": "Coffre chiffré : assurances, impôts & contrats — accès par phrase de passe",
        "category": "daily-tools",
        "emoji": "🛡️",
        "prodUrl": "https://mrthomaslef.github.io/assurance/",
        "logoUrl": "assets/assurance-icon.svg?v=2",
    },
    "gammes-et-arpeges": {
        "title": "Gammes & Arpèges — Imagerie MSK",
        "subtitle": "Gammes diagnostiques ostéo-articulaires pour les internes : accueil décisionnel (os / parties molles → critères successifs), 68 gammes par signe (logique Laredo) dont tendons & enthèses, 81 diagnostics résumés d'après le Cotten, favoris",
        "category": "medical-imaging",
        "emoji": "🎼",
        "prodUrl": "https://mrthomaslef.github.io/gammes-et-arpeges/",
        "logoUrl": "assets/gammes-et-arpeges-icon.svg?v=1",
    },
    "la-boite-a-outils": {
        "title": "La Boîte à Outils MSK — Mesures ostéo-articulaires",
        "subtitle": "402 mesures illustrées par les vraies figures annotées du Cotten (radio/TDM/IRM/écho), rangées par articulation · fiches courtes Tracé / Normal / Pathologique · prothèses & EOS",
        "category": "medical-imaging",
        "emoji": "📐",
        "prodUrl": "https://mrthomaslef.github.io/la-boite-a-outils/",
        "logoUrl": "assets/la-boite-a-outils-icon.svg?v=1",
    },
    "gestion-anticoagulant": {
        "title": "Anticoagulants & AAP — Protocole Cochin RI",
        "subtitle": "Gestion des anticoagulants et antiplaquettaires (22 gestes RI, règles d'arrêt/adaptation/reprise RFE GIHP/SFAR/FRI/SFR 2026)",
        "category": "medical-imaging",
        "emoji": "🩸",
        "prodUrl": "https://mrthomaslef.github.io/guide-interne-cochin-os/anticoagulants/",
        "logoUrl": "gestion-anticoagulant/assets/icon.svg",
    },
    "recomp-check": {
        "title": "Recomp Check — AYN Thor & Mac mini M4",
        "subtitle": "Quels Recomp / portages natifs tournent sur ton AYN Thor et ton Mac mini M4 : 132 jeux (Switch nxnative/nx2android, Zelda, Mario 64, BotW, Skate 3…) · filtres Les deux / AYN / Mac · page Mises à jour de tes émulateurs & recomps (notes officielles) · actualisé automatiquement tous les 3 jours (date affichée)",
        "category": "games-family",
        "emoji": "⚡",
        "prodUrl": "https://mrthomaslef.github.io/ayn-thor/recomp/",
        "logoUrl": "assets/recomp-check-icon.svg?v=1",
    },
    "ayn-thor": {
        "title": "Rom et Émulation — Switch & 20 Consoles",
        "subtitle": "55 791 ROMs (Switch + 20 Consoles : 3DS, NDS, GC, Wii, Wii U, PS2, PS1, PSP, GBA, N64, SNES, Xbox 360…) · Auto-Install Mac M4 & AYN Thor",
        "category": "games-family",
        "emoji": "🎮",
        "prodUrl": "https://mrthomaslef.github.io/ayn-thor/?v=13",
        "logoUrl": "assets/ayn-thor-icon.svg?v=3",
    },
    "torrent": {
        "title": "1337·Mac — Station Torrent & TorBox (Mac mini)",
        "subtitle": "Recherche unifiée 1337x, The Pirate Bay, RARBG, OxTorrent (VF), Nyaa & YTS · Vérification Cache Instantané TorBox & téléchargement direct sur le Mac Mini (SSD / Movies / P2P)",
        "category": "daily-tools",
        "emoji": "🧲",
        "prodUrl": "https://mrthomaslef.github.io/allinone/torrent/",
        "logoUrl": "torrent/assets/icon.svg?v=1",
    },
    "film-et-serie": {
        "title": "CinePreload — Stremio + TorBox (Mac mini)",
        "subtitle": "Préchargement local 4K/VF depuis ta bibliothèque Stremio via TorBox CDN (StreamFusion & Lumio)",
        "category": "daily-tools",
        "emoji": "🎬",
        "prodUrl": "https://mrthomaslef.github.io/allinone/film-et-serie/",
        "logoUrl": "film-et-serie/assets/icon.svg?v=2",
    },
    "teletravail": {
        "title": "Télétravail AP-HP — Orbis & PACS Central",
        "subtitle": "Accès distant Citrix Workspace, portail mes-applications.aphp.fr & annuaire des 31 Site ID VuePACS",
        "category": "medical-imaging",
        "emoji": "🏥",
        "prodUrl": "https://mrthomaslef.github.io/allinone/teletravail/",
        "logoUrl": "teletravail/assets/icon.svg",
    },
    "patrimoine-os": {
        "title": "PatrimoineOS — Banque, Crypto & Pokémon",
        "subtitle": "Suivi Capital Net EUR : Crédit Mutuel, Ledger BTC, MetaMask Aave V3 & Collectr (accès sécurisé)",
        "category": "daily-tools",
        "emoji": "💎",
        "prodUrl": "https://mrthomaslef.github.io/allinone/patrimoine-os/",
        "logoUrl": "patrimoine-os/icon.svg",
    },
    "stats-youtube": {
        "title": "YouTube Time-Machine (2011–2026)",
        "subtitle": "Historique global (145 740 vidéos/recherches/likes) & 12 centres d’intérêt en ordre chronologique",
        "category": "daily-tools",
        "emoji": "📺",
        "prodUrl": "https://mrthomaslef.github.io/allinone/stats-youtube/",
        "logoUrl": "stats-youtube/icon.svg",
    },
    "fractures-ia": {
        "title": "Fractures IA — Neon · Opus · Gleamer",
        "subtitle": "Benchmark détection de fractures aux urgences de Cochin : radios annotées, CR IA, statistiques, manuscrit & relecture en aveugle",
        "category": "medical-imaging",
        "emoji": "🦴",
        "logoUrl": "https://mrthomaslef.github.io/fractures-ia/icon.svg",
    },
    "biblioosteo": {
        "title": "BiblioOstéo Cochin",
        "subtitle": "Portail bibliographique, résumés cliniques & sélection 🎓 Internes (RI & Ostéo)",
        "category": "medical-imaging",
        "emoji": "🦴",
        "logoUrl": "https://mrthomaslef.github.io/biblioosteo/assets/icon.svg",
    },
    "agenda-cochin": {
        "title": "Cochin RI — Agenda",
        "subtitle": "Planning de Radiologie Interventionnelle (Cochin Radio B) + check-list matériel de bloc par patient",
        "category": "medical-imaging",
        "emoji": "📅",
        "logoUrl": "https://mrthomaslef.github.io/agenda-cochin/icon.svg?v=3",
    },
    "agenda-internes": {
        "title": "Espace Internes — Radio B",
        "subtitle": "Planning, Vacances, Cas du Mardi, Biblio du Vendredi, Annuaire & progression du semestre",
        "category": "medical-imaging",
        "emoji": "🩺",
        "logoUrl": "https://mrthomaslef.github.io/agenda-internes/icon.svg?v=8",
    },
    "guide-externe": {
        "title": "Externes Radio B — Cochin",
        "subtitle": "Vacations du matin (Interne & Senior) · Cours externes · Cours & Présentation du mardi",
        "category": "medical-imaging",
        "emoji": "🌅",
        "prodUrl": "https://mrthomaslef.github.io/guide-externe/",
        "logoUrl": "assets/guide-externe-icon.svg?v=2",
    },
    "guide-interne-cochin-os": {
        "title": "COCHIN·OS — Guide Internes",
        "subtitle": "Portail des Internes Radio B : Planning, Annuaire, Biblio du vendredi (sélection Pr Feydy), BiblioOstéo, Quiz Cours & Anatomie, Infiltrations, Anticoagulants, Archives, Cas pédagogiques",
        "category": "medical-imaging",
        "emoji": "🦴",
        "logoUrl": "https://mrthomaslef.github.io/guide-interne-cochin-os/assets/icon.svg?v=5",
    },
    "quiz-imagerie": {
        "title": "QUIZ Imagerie — 1 Image 1 Diag",
        "subtitle": "Défi diagnostique rapide en imagerie ostéo-articulaire (Cochin)",
        "category": "medical-imaging",
        "emoji": "🩻",
        "logoUrl": "https://mrthomaslef.github.io/quiz-imagerie/apple-touch-icon.png",
    },
    "peintretcg": {
        "title": "Peintre TCG — Histoire de l’art",
        "subtitle": "Boosters de 112 chefs-d’œuvre : devinez le tableau, révélez peintre et anecdote",
        "category": "games-family",
        "emoji": "🎨",
        "logoUrl": "https://mrthomaslef.github.io/peintretcg/assets/icon.svg",
        "prodUrl": "https://mrthomaslef.github.io/peintretcg/",
    },
    "msk-tcg": {
        "title": "MSK TCG — Cochin",
        "subtitle": "Un booster = un livre (Cotten, Nicolas Sans, Blum, Drapé-Guérini, Traumato) : 675 cartes, éditeur intégré",
        "category": "medical-imaging",
        "emoji": "🃏",
        "logoUrl": "https://mrthomaslef.github.io/msk-tcg/assets/icon.svg",
        "prodUrl": "https://mrthomaslef.github.io/msk-tcg/",
    },
    "radio-thomas": {
        "title": "QUIZ Cochin MSK",
        "subtitle": "Quiz MSK · accueil parcours semestre Cochin–HEGP",
        "category": "medical-imaging",
        "emoji": "🧠",
        "prodUrl": "https://quizcotten.fr",
        "logoUrl": "https://radio-thomas-ten.vercel.app/apple-touch-icon.png",
    },
    "dicomviewer": {
        "title": "TPack PACS",
        "subtitle": "Visionneuse DICOM & console d’imagerie médicale pédagogique",
        "category": "medical-imaging",
        "emoji": "🖥️",
        "logoUrl": "https://mrthomaslef.github.io/dicomviewer/favicon.svg",
    },
    "tpack-cases": {
        "title": "TPack Cases",
        "subtitle": "Banque de dossiers et cas cliniques d’imagerie (.tpack)",
        "category": "medical-imaging",
        "emoji": "🗂️",
        "logoUrl": "https://mrthomaslef.github.io/tpack-cases/favicon.svg",
    },
    "tomatocalc": {
        "title": "TomatoCalc.",
        "subtitle": "Calculateurs médicaux, scores cliniques & classifications",
        "category": "clinical-calc",
        "emoji": "🍅",
        "logoUrl": "https://mrthomaslef.github.io/Tomatocalc/image/logo2.png",
    },
    "medicalc": {
        "title": "MediCalc",
        "subtitle": "Calculateurs médicaux rapides & aide clinique au quotidien",
        "category": "clinical-calc",
        "emoji": "⚕️",
        "logoUrl": "https://mrthomaslef.github.io/Medicalc/image/logo2.png",
    },
    "annuaire-prive": {
        "title": "Annuaire Privé — Pro & Perso",
        "subtitle": "276 contacts (AP-HP Cochin, Pitié, Famille), Postes DECT & 774 docs (accès sécurisé)",
        "category": "daily-tools",
        "emoji": "📇",
        "logoUrl": "assets/annuaire-prive-icon.svg",
    },
    "colistrack": {
        "title": "ColisTrack",
        "subtitle": "Suivi de livraisons & colis en temps réel (PWA privée)",
        "category": "daily-tools",
        "emoji": "📦",
        "logoUrl": "https://mrthomaslef.github.io/colistrack/icon.svg",
    },
    "assistante-maternelle": {
        "title": "AssMat — Paie & Pajemploi",
        "subtitle": "Calculateur de salaire, présence, congés & fiche de paie",
        "category": "daily-tools",
        "emoji": "👶",
        "logoUrl": "https://mrthomaslef.github.io/assistante-maternelle/apple-touch-icon.png",
    },
    "agenda-famille": {
        "title": "Agenda Famille — Marie & Thomas",
        "subtitle": "Planning partagé, gardes & indisponibilités à la maison",
        "category": "daily-tools",
        "emoji": "🏡",
        "logoUrl": "https://mrthomaslef.github.io/agenda-famille/icon.svg",
    },
    "achats-recurrents": {
        "title": "Achats récurrents Amazon",
        "subtitle": "Couches, lait, Kérastase… commandés automatiquement (compte Marie) — décocher pour annuler",
        "category": "daily-tools",
        "emoji": "🛒",
        "logoUrl": "https://mrthomaslef.github.io/achats-recurrents/assets/icon.svg",
    },
    "restaurant": {
        "title": "Resto en Amoureux — Marie & Thomas",
        "subtitle": "Créneaux libres M&T + Émile chez les grands-parents & Réservation auto",
        "category": "daily-tools",
        "emoji": "🍷",
        "logoUrl": "https://mrthomaslef.github.io/restaurant/assets/icon.svg",
    },
    "voyages-voyages": {
        "title": "Voyages • Voyages — Hub & Cartes",
        "subtitle": "Cartes Avantage SNCF & Air France Week-End+, Vacances (Valloire, Corse) & Guichet Express",
        "category": "daily-tools",
        "emoji": "✈️",
        "logoUrl": "https://mrthomaslef.github.io/voyages-voyages/assets/icon.svg",
    },
    "photo-famille": {
        "title": "Album Famille Fontenay — WhatsApp",
        "subtitle": "1 432 photos de famille classées par thème (Émile, Étretat/Yport/Corse, Ski, Fêtes & Messages)",
        "category": "daily-tools",
        "emoji": "📸",
        "logoUrl": "https://mrthomaslef.github.io/photo-famille/apple-touch-icon.png",
    },
    "quiz-trentenaires": {
        "title": "QUIZ du 7TER",
        "subtitle": "Grand Quiz Show multijoueur (2 couples / 4 joueurs)",
        "category": "games-family",
        "emoji": "🎉",
        "logoUrl": "https://mrthomaslef.github.io/quiz-trentenaires/apple-touch-icon.png",
    },
    "pocket-tcg-family": {
        "title": "milTCG — Pocket Family",
        "subtitle": "Ouverture de boosters & collection de cartes en famille",
        "category": "games-family",
        "emoji": "🃏",
        "logoUrl": "https://mrthomaslef.github.io/pocket-tcg-family/apple-touch-icon.png",
    },
    "holidamn": {
        "title": "Holidamn",
        "subtitle": "Portail vidéo & souvenirs de vacances au soleil",
        "category": "games-family",
        "emoji": "🌴",
        "logoUrl": "https://mrthomaslef.github.io/Holidamn/image/logo7.png",
    },
    "forestia-mobile": {
        "title": "Forestia (1998) — Moteur ScummVM Director (Mac)",
        "subtitle": "CD-ROM français original Daddy Oak / LaserMedia exécuté par le vrai moteur ScummVM Director 6.0 WebAssembly hébergé sur le Mac (Wi-Fi 8791 + Tunnel HTTPS, sauvegardes synchronisées)",
        "category": "games-family",
        "emoji": "🌲",
        "prodUrl": "https://mrthomaslef.github.io/forestia-mobile/",
        "logoUrl": "assets/forestia-icon.svg",
    },
    "m4-gaming": {
        "title": "M4 Gaming",
        "subtitle": "82 Jeux avec Icônes • Allume la Télé & Lance sur Mac mini M4",
        "category": "games-family",
        "emoji": "🎮",
        "prodUrl": "https://mrthomaslef.github.io/m4-gaming/",
        "logoUrl": "assets/m4-gaming-icon.png",
    },
    "duel-musical": {
        "title": "Duel Musical — Soirée Tubes",
        "subtitle": "Tournoi de tubes pour les soirées : joueurs qui votent, 302 clips (90-2000, 80, 2010, Rap FR, génériques, disco), castable iPhone → TV",
        "category": "games-family",
        "emoji": "🎤",
        "logoUrl": "assets/duel-musical-icon.png",
    },
    "monopoly": {
        "title": "Jolly Roger's — Monopoly 3D",
        "subtitle": "Jeu de plateau Monopoly 3D des Caraïbes (Batailles navales, Îles & Trésors)",
        "category": "games-family",
        "emoji": "🏴‍☠️",
        "logoUrl": "https://mrthomaslef.github.io/monopoly/assets/pirate_logo.png",
    },
    "dinociel-app-educative": {
        "title": "DinoCiel — Petit Dino",
        "subtitle": "App éducative interactive pour enfants de 3 ans avec Petit Dino animé",
        "category": "games-family",
        "emoji": "🦕",
        "logoUrl": "https://mrthomaslef.github.io/dinociel-app-educative/assets/dino-emotion-happy.jpg",
    },
    "quiz-pokemon": {
        "title": "PokéQuiz — Attrape-les tous !",
        "subtitle": "Quiz interactif pour apprendre les noms des Pokémon (Générations 1 à 3)",
        "category": "games-family",
        "emoji": "⚡",
        "logoUrl": "https://mrthomaslef.github.io/quiz-pokemon/apple-touch-icon.png",
    },
}


def classify_repo(name: str, description: str, topics: list[str]) -> tuple[str, str]:
    t_list = [t.lower() for t in (topics or [])]
    text = f"{name} {description or ''} {' '.join(t_list)}".lower()
    if "imagerie" in t_list or "radiologie" in t_list or re.search(
        r"(cochin|osteo|dicom|pacs|radio|tpack|imagerie|irm|scanner|rx|echographie|anatomie|interne)", text
    ):
        return "medical-imaging", "🩺"
    if "calculateur" in t_list or "medical" in t_list or re.search(
        r"(calc|score|medi|clinique|dose|formule|clairance)", text
    ):
        return "clinical-calc", "🧮"
    if "jeu" in t_list or "famille" in t_list or "game" in t_list or re.search(
        r"(quiz|tcg|game|jeu|holidamn|vacances|carte|soiree|soirée|blindtest|monopoly|pirate|plunder|pokemon|poké|dino|enfant|plateau|board|arcade|dice|puzzle|play|joueur|multijoueur|aventure|casino|poker|ludo)",
        text,
    ):
        return "games-family", "🎮"
    return "daily-tools", "🚀"


def _is_placeholder_svg(icon_url: str) -> bool:
    if not icon_url.lower().split("?")[0].endswith(".svg"):
        return False
    try:
        req = urllib.request.Request(icon_url, headers={"User-Agent": "tappstore-sync/1.0"})
        with urllib.request.urlopen(req, timeout=3) as r:
            body = r.read().decode("utf-8", errors="ignore")
            return len(body) < 450 and "<text" in body
    except Exception:
        return True


def fetch_live_page_meta(url: str) -> tuple[str | None, str | None]:
    title = None
    logo_url = None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "tappstore-sync/1.0"})
        with urllib.request.urlopen(req, timeout=5) as r:
            html = r.read().decode("utf-8", errors="ignore")
            m = re.search(r"<title>(.*?)</title>", html, re.I | re.S)
            if m and m.group(1).strip():
                title = re.sub(r"\s+", " ", m.group(1).strip())

            apple_icons: list[str] = []
            other_icons: list[str] = []
            manifest_url: str | None = None

            for link in re.findall(r"<link[^>]+>", html, re.I):
                href_m = re.search(r'href=["\']([^"\'>]+)["\']', link, re.I)
                if not href_m:
                    continue
                resolved = urllib.parse.urljoin(url, href_m.group(1))
                if re.search(r'rel=["\']?apple-touch-icon', link, re.I):
                    apple_icons.append(resolved)
                elif re.search(r'rel=["\']?(?:shortcut\s+)?icon', link, re.I):
                    other_icons.append(resolved)
                elif re.search(r'rel=["\']?manifest', link, re.I):
                    manifest_url = resolved

            if apple_icons:
                logo_url = apple_icons[0]
            else:
                if manifest_url:
                    try:
                        mreq = urllib.request.Request(manifest_url, headers={"User-Agent": "tappstore-sync/1.0"})
                        with urllib.request.urlopen(mreq, timeout=3) as mr:
                            mdata = json.loads(mr.read().decode("utf-8", errors="ignore"))
                            for ic in mdata.get("icons") or []:
                                src = ic.get("src")
                                if src:
                                    cand = urllib.parse.urljoin(manifest_url, src)
                                    if not _is_placeholder_svg(cand):
                                        logo_url = cand
                                        break
                    except Exception:
                        pass
                if not logo_url:
                    for cand in other_icons:
                        if not _is_placeholder_svg(cand):
                            logo_url = cand
                            break
                    if not logo_url and other_icons:
                        logo_url = other_icons[0]
    except Exception:
        pass
    return title, logo_url


def main():
    headers = {
        "User-Agent": "tappstore-sync/1.0",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(
        f"https://api.github.com/users/{GITHUB_USERNAME}/repos?per_page=100&sort=pushed",
        headers=headers,
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        repos = json.loads(r.read().decode("utf-8"))

    output = []
    for repo in repos:
        name = repo.get("name")
        if not name or name.lower() == "allinone":
            continue

        key = name.lower()
        known = KNOWN_METADATA.get(key)
        homepage = (repo.get("homepage") or "").strip()
        has_pages = bool(repo.get("has_pages"))

        if not (has_pages or homepage.startswith("http") or known):
            continue

        prod_url = (
            known.get("prodUrl")
            if (known and known.get("prodUrl"))
            else (homepage if homepage.startswith("http") else f"https://{GITHUB_USERNAME.lower()}.github.io/{name}/")
        )

        auto_cat, auto_emoji = classify_repo(name, repo.get("description") or "", repo.get("topics") or [])

        live_title, live_logo = (None, None)
        if not known or not known.get("logoUrl"):
            live_title, live_logo = fetch_live_page_meta(prod_url)

        title = known["title"] if known and known.get("title") else (live_title or name.replace("-", " ").title())
        logo_url = (
            known["logoUrl"]
            if known and known.get("logoUrl")
            else (live_logo or f"{prod_url.rstrip('/')}/apple-touch-icon.png")
        )
        subtitle = (
            known["subtitle"]
            if known
            else (repo.get("description") or "Application en production sur GitHub")
        )

        output.append(
            {
                "id": name,
                "title": title,
                "subtitle": subtitle,
                "category": known["category"] if known else auto_cat,
                "emoji": known["emoji"] if known else auto_emoji,
                "logoUrl": logo_url,
                "prodUrl": prod_url,
                "githubUrl": repo.get("html_url") or f"https://github.com/{GITHUB_USERNAME}/{name}",
                "pushedAt": repo.get("pushed_at") or repo.get("updated_at"),
            }
        )

    if not any(item["id"].lower() == "mon-drive-tunnel" for item in output):
        output.insert(
            0,
            {
                "id": "mon-drive-tunnel",
                "title": "Mon Drive Privé — 774 Documents (Tunnel)",
                "subtitle": "Barre de recherche instantanée, aperçu PDF/Photo intégré & téléchargement via Tunnel Mac sécurisé (phrase de passe)",
                "category": "daily-tools",
                "emoji": "🗂️",
                "logoUrl": "assets/drive-icon.svg",
                "prodUrl": "https://mrthomaslef.github.io/assurance/drive.html",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/annuaire-prive",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "stats-youtube" for item in output):
        output.insert(
            0,
            {
                "id": "stats-youtube",
                "title": "YouTube Time-Machine (2011–2026)",
                "subtitle": "Historique global (145 740 vidéos/recherches/likes) & 12 centres d’intérêt en ordre chronologique",
                "category": "daily-tools",
                "emoji": "📺",
                "logoUrl": "stats-youtube/icon.svg",
                "prodUrl": "https://mrthomaslef.github.io/allinone/stats-youtube/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/stats-youtube",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "second-brain-voice" for item in output):
        output.insert(
            0,
            {
                "id": "second-brain-voice",
                "title": "Second Brain · Voice",
                "subtitle": "Interface vocale mains-libres Cochin Radio B (Dictée médicale, RAG Obsidian & Synthèse vocale)",
                "category": "medical-imaging",
                "emoji": "🎙️",
                "logoUrl": "second-brain-voice/icon.svg",
                "prodUrl": "https://mrthomaslef.github.io/allinone/second-brain-voice/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/second-brain-voice",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "gemini-ultra" for item in output):
        output.insert(
            0,
            {
                "id": "gemini-ultra",
                "title": "Agent Tracking",
                "subtitle": "Consommation Gemini & Claude (Tokens, Prix API & Quotas)",
                "category": "daily-tools",
                "emoji": "🤖",
                "logoUrl": "gemini-ultra/assets/icon.svg",
                "prodUrl": "https://mrthomaslef.github.io/allinone/gemini-ultra/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/gemini-ultra",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "patrimoine-os" for item in output):
        output.insert(
            0,
            {
                "id": "patrimoine-os",
                "title": "PatrimoineOS — Banque, Crypto & Pokémon",
                "subtitle": "Suivi Capital Net EUR : Crédit Mutuel, Ledger BTC, MetaMask Aave V3 & Collectr (accès sécurisé)",
                "category": "daily-tools",
                "emoji": "💎",
                "logoUrl": "patrimoine-os/icon.svg",
                "prodUrl": "https://mrthomaslef.github.io/allinone/patrimoine-os/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/patrimoine-os",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "miniprive" for item in output):
        output.insert(
            0,
            {
                "id": "miniprive",
                "title": "MiniPrivé — Navigateur Isolé VPN (Mac mini)",
                "subtitle": "Navigateur privé isolé sur Mac mini · VPN multi-pays (Belgique par défaut), AdBlock, son temps réel & plein écran sur iPhone (PIN : 2580)",
                "category": "daily-tools",
                "emoji": "🛡️",
                "logoUrl": "miniprive/assets/icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/allinone/miniprive/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/miniprive",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "torrent" for item in output):
        output.insert(
            0,
            {
                "id": "torrent",
                "title": "1337·Mac — Station Torrent & TorBox (Mac mini)",
                "subtitle": "Recherche unifiée 1337x, The Pirate Bay, RARBG, OxTorrent (VF), Nyaa & YTS · Vérification Cache Instantané TorBox & téléchargement direct sur le Mac Mini (SSD / Movies / P2P)",
                "category": "daily-tools",
                "emoji": "🧲",
                "logoUrl": "torrent/assets/icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/allinone/torrent/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/torrent",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "babyphone" for item in output):
        output.insert(
            0,
            {
                "id": "babyphone",
                "title": "BabyPhone — AYN Thor ↔ iPhone",
                "subtitle": "Babyphone pour Émile : l'AYN Thor écoute la chambre, l'iPhone (Thomas & Marie) entend en direct · alerte pleurs, parler à bébé, veilleuse, mode nuit écran noir · Wi-Fi ou 4G",
                "category": "games-family",
                "emoji": "👶",
                "logoUrl": "assets/babyphone-icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/ayn-thor/babyphone/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/ayn-thor/tree/main/babyphone",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "film-et-serie" for item in output):
        output.insert(
            0,
            {
                "id": "film-et-serie",
                "title": "CinePreload — Stremio + TorBox (Mac mini)",
                "subtitle": "Préchargement local 4K/VF depuis ta bibliothèque Stremio via TorBox CDN (StreamFusion & Lumio)",
                "category": "daily-tools",
                "emoji": "🎬",
                "logoUrl": "film-et-serie/assets/icon.svg?v=2",
                "prodUrl": "https://mrthomaslef.github.io/allinone/film-et-serie/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/film-et-serie",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "recomp-check" for item in output):
        output.insert(
            0,
            {
                "id": "recomp-check",
                "title": "Recomp Check — AYN Thor & Mac mini M4",
                "subtitle": "Quels Recomp / portages natifs tournent sur ton AYN Thor et ton Mac mini M4 : 132 jeux (Switch nxnative/nx2android, Zelda, Mario 64, BotW, Skate 3…) · filtres Les deux / AYN / Mac · page Mises à jour de tes émulateurs & recomps (notes officielles) · actualisé automatiquement tous les 3 jours (date affichée)",
                "category": "games-family",
                "emoji": "⚡",
                "logoUrl": "assets/recomp-check-icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/ayn-thor/recomp/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/ayn-thor/tree/main/recomp",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "gammes-et-arpeges" for item in output):
        output.insert(
            0,
            {
                "id": "gammes-et-arpeges",
                "title": "Gammes & Arpèges — Imagerie MSK",
                "subtitle": "Gammes diagnostiques ostéo-articulaires pour les internes : accueil décisionnel (os / parties molles → critères successifs), 68 gammes par signe (logique Laredo) dont tendons & enthèses, 81 diagnostics résumés d'après le Cotten, favoris",
                "category": "medical-imaging",
                "emoji": "🎼",
                "logoUrl": "assets/gammes-et-arpeges-icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/gammes-et-arpeges/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/gammes-et-arpeges",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "la-boite-a-outils" for item in output):
        output.insert(
            0,
            {
                "id": "la-boite-a-outils",
                "title": "La Boîte à Outils MSK — Mesures ostéo-articulaires",
                "subtitle": "402 mesures illustrées par les vraies figures annotées du Cotten (radio/TDM/IRM/écho), rangées par articulation · fiches courtes Tracé / Normal / Pathologique · prothèses & EOS",
                "category": "medical-imaging",
                "emoji": "📐",
                "logoUrl": "assets/la-boite-a-outils-icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/la-boite-a-outils/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/la-boite-a-outils",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "gestion-anticoagulant" for item in output):
        output.insert(
            0,
            {
                "id": "gestion-anticoagulant",
                "title": "Anticoagulants & AAP — Protocole Cochin RI",
                "subtitle": "Gestion des anticoagulants et antiplaquettaires (22 gestes RI, règles d'arrêt/adaptation/reprise RFE GIHP/SFAR/FRI/SFR 2026)",
                "category": "medical-imaging",
                "emoji": "🩸",
                "logoUrl": "gestion-anticoagulant/assets/icon.svg",
                "prodUrl": "https://mrthomaslef.github.io/guide-interne-cochin-os/anticoagulants/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/guide-interne-cochin-os/tree/main/anticoagulants",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "anatomie-quiz" for item in output):
        output.insert(
            0,
            {
                "id": "anatomie-quiz",
                "title": "IMAIOS Anatomy Quiz — Membre Supérieur",
                "subtitle": "Quiz interactif sur les 92 planches IMAIOS e-Anatomy (Coupes axiales, Nerfs, Artères, Veines, Muscles, Os) · 4 modes de révision",
                "category": "medical-imaging",
                "emoji": "🦾",
                "logoUrl": "anatomie-quiz/assets/icon.svg",
                "prodUrl": "https://mrthomaslef.github.io/allinone/anatomie-quiz/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/anatomie-quiz",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "webinaires" for item in output):
        output.insert(
            0,
            {
                "id": "webinaires",
                "title": "Webinaires & Formations RI",
                "subtitle": "Tous les webinaires dans une seule app : vidéo YouTube, points forts et résumés reliés au bon moment de la vidéo · SpineJack (Stacoffe, Stryker 02/12/2026) · Cryoablation du Morton (Boston Scientific 24/09/2026) · Masterclass OsteoCool · Journée SIMS RI 2025",
                "category": "medical-imaging",
                "emoji": "🎙️",
                "logoUrl": "webinaires/assets/icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/allinone/webinaires/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/webinaires",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "masterclass-osteocool" for item in output):
        output.insert(
            0,
            {
                "id": "masterclass-osteocool",
                "title": "Masterclass OsteoCool — Fiche résumé",
                "subtitle": "Cours 1 : RF bipolaire refroidie OsteoCool (marges, courbes, réglages, ciment, PMSI) · Cours 2 : stratégie RCP des métastases rachidiennes · Cours 3 : drill kiss en scopie seule, pose des thermocouples (transforaminal, transpédiculaire), autres systèmes · Cours 4 : cas entre centres · 26 questions de quiz",
                "category": "medical-imaging",
                "emoji": "🔥",
                "logoUrl": "masterclass-osteocool/assets/icon.svg?v=2",
                "prodUrl": "https://mrthomaslef.github.io/allinone/masterclass-osteocool/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/masterclass-osteocool",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "doi-hub" for item in output):
        output.insert(
            0,
            {
                "id": "doi-hub",
                "title": "DOI Hub — Trouver le PDF d'un article",
                "subtitle": "Colle un DOI, PMID ou arXiv → PDF légal en 1 clic : Unpaywall, OpenAlex, Europe PMC/PMC, Semantic Scholar, HAL, arXiv · proxy bibliothèque, Scholar, mail à l'auteur",
                "category": "medical-imaging",
                "emoji": "📄",
                "logoUrl": "doi-hub/assets/icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/allinone/doi-hub/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/doi-hub",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "uncensored" for item in output):
        output.insert(
            0,
            {
                "id": "uncensored",
                "title": "UNCENSORED·OS — DeepSeek V4.1 & Abliterated AI",
                "subtitle": "Client API Venice AI & OpenRouter pour grands modèles Abliterated 306B+ (DeepSeek V4.1 Flash 1017, Qwen 3.8, GLM 5.3, Dolphin) · Studio Red-Team & Comparateur",
                "category": "daily-tools",
                "emoji": "🔓",
                "logoUrl": "uncensored/assets/icon.svg?v=1",
                "prodUrl": "https://mrthomaslef.github.io/allinone/uncensored/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/uncensored",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    if not any(item["id"].lower() == "pokemon-play-it" for item in output):
        output.insert(
            0,
            {
                "id": "pokemon-play-it",
                "title": "Pokémon : À toi de jouer ! (Play It! 1999)",
                "subtitle": "JCC Pokémon 1999 sur mobile · 228 cartes FR, Boosters, Création de Deck (mode auto 30/60 cartes, Énergies illimitées), Duel IA, Multijoueur & Tutoriel Juliette",
                "category": "games-family",
                "emoji": "🃏",
                "logoUrl": "pokemon-play-it/assets/icon.svg?v=10",
                "prodUrl": "https://mrthomaslef.github.io/allinone/pokemon-play-it/",
                "githubUrl": f"https://github.com/{GITHUB_USERNAME}/allinone/tree/main/pokemon-play-it",
                "pushedAt": output[0]["pushedAt"] if output else None,
            },
        )

    out_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "projects.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Synced {len(output)} production projects into projects.json")


if __name__ == "__main__":
    main()
