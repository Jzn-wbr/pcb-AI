# Bibliothèque commune KiCad

À placer à la racine du workspace, à côté de AGENTS.md et STOCK.csv.

- `Components.kicad_sym` : symboles personnalisés.
- `Components.pretty/` : empreintes `.kicad_mod`.
- `3dmodels/` : modèles STEP/WRL.

Les bibliothèques officielles KiCad restent installées sur Debian. Ajouter ici uniquement les composants personnalisés vérifiés contre leurs datasheets, avec référence fabricant exacte et provenance. Ne pas modifier les bibliothèques officielles. Pour chaque projet, copier les dépendances personnalisées nécessaires dans `kicad/libs/` du projet (`symbols/`, `footprints/`, `3d/`) et configurer ses `sym-lib-table` et `fp-lib-table` avec des chemins `${KIPRJMOD}` adaptés ; adapter également les chemins des modèles 3D. Vérifier la compatibilité avec la version de KiCad installée.

## Li-CHARGER 1S · 19 décembre 2026

Les 23 symboles et 20 empreintes proviennent des [bibliothèques locales de B8](../projets/li-charger-1S/kicad/libs/) validées sur `68f2c05`. Copie à l’identique sous KiCad 9.0.2. Les symboles génériques et les empreintes standard accompagnent les composants spécifiques. Les empreintes sont affectées dans le schéma et les champs de symboles restent libres. Le symbole CH32V203C8T6 représente les fonctions utilisées par ce projet. Revoir les fonctions et types électriques lors de sa réutilisation.

Consulter la [BOM pour les références fabricant](../projets/li-charger-1S/BOM.csv) et le [rapport B pour les sources, adaptations et contrôles](../projets/li-charger-1S/reports/B.md). Les éléments issus des bibliothèques KiCad relèvent de la [licence CC BY-SA 4.0 avec exception KiCad](https://www.kicad.org/libraries/license/). Les empreintes spécifiques concernent le connecteur HRO TYPE-C-31-M-12, le commutateur MSS22D18 et le pilote IS31FL3236A-QFLS2-TR. Les modèles 3D et la géométrie des électrodes tactiles restent à traiter au placement.
