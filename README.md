# Germany FIR · London Control · développement AIRAC 2613

Simulation uniquement. Jeu de données en cours de validation, à tester sur une copie de London Control. Le dossier racine réunit les quatre centres. ACC/ contient leurs extraits de sectors.ini et XFL.ini, avec les transferts classés par centre donneur. Les cartes et la navigation restent communes. Les extraits ne sont pas des installations autonomes.

## Sources et limites

- X-Plane 12, cycle 2613 révision 1 du 24 décembre 2026. Fixes.ini conserve les anciens identifiants sans correspondance pour les cartes et le trafic existants. 3 916 entrées traitées et 1 096 ajoutées. Routes.ini contient 422 chaînes AWY touchant ED. Les trois voies discontinues sont consignées dans audit/airways.txt avec leurs tronçons. DOWN pour les chaînes uniformément orientées. Sens mixtes et restrictions verticales non reproduits. SID, STAR et approches non converties.
- [iATFM-data](https://github.com/Athos4/iATFM-data/tree/main/data/eurocontrol-iatfm/families), export du 1 octobre 2026. Les listes *_es.json sélectionnent les blocs des unités UACEDUU, ACCEDWW, ACCSEDGG et ACCEDMM. 99 positions et 546 blocs. Couches EDUU réunies par secteur, plafond limité au FL660. Variantes EDUUALPWX, EDUUFFM37, EDUUOHAP38, EDUUOHAP39 et zone EDUUAOIFMP hors configuration. Les anciennes cartes sans entrée dans sectors.ini ne font pas partie de cette sélection.
- [DFS AIP IFR ENR 2.1](https://aip.dfs.de/BasicIFR/2026DEC24/chapter/85124d5bc9ff55ca51c92bdaed342cfc.html), édition effective le 24 décembre. Seul le sommaire et la référence de page ont été accessibles, sans contrôle indépendant des contours.
- [VATGER](https://knowledgebase.vatsim-germany.org/shelves/centersektoren). Voir audit/sectors.csv pour chaque fréquence. 30 reprises de VATGER, 40 héritées et 29 fréquences de remplacement. Les voisinages sont estimés par deux sommets communs et intersection des plages de niveaux. Les rayons d'appel sont indicatifs. Les secteurs bas utilisent le profil ACC générique.
- XFL.ini contient 36 règles de niveau, sélection partielle des LoA [EDWW–EDGG](https://atciss.vatsim-germany.org/static/loa/LoA_EDWW-EDGG.pdf), [EDMM–EDGG](https://atciss.vatsim-germany.org/static/loa/LoA_EDMM-EDGG.pdf) et [EDGG–EDUU](https://atciss.vatsim-germany.org/static/loa/LoA_EDGG-EDUU.pdf). Les contraintes de vitesse, libérations et accords verbaux restent à appliquer séparément. ODSIK absent de la navigation. Les autres interfaces restent à compléter.
- FPL.ini et RPL.ini inchangés. Remplacer le trafic historique par les plans fournis par le créateur du scénario.

## Contrôles

Depuis la racine, python tools/check.py vérifie les références et les polygones. python tools/radar.py régénère Radars.ini (graine 2613). Les 36 sites fictifs utilisent le format historique à quatre champs, portée 185 NM. Aucun champ PSR distinct dans ce modèle. Mode SSR seul à confirmer dans le simulateur.

Sur le rectangle 45,3–55,3 N et 4,3–17,2 E, la borne du troisième radar vaut 147,09 NM sur grille de 0,1 degré, majorée de 6,01 NM entre les nœuds. Ce contrôle géométrique ne modélise ni altitude, ni relief, ni limites du moteur. Le chargement dans London Control reste à tester.
