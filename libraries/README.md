# Bibliothèque commune KiCad

À placer à la racine du workspace, à côté de AGENTS.md et STOCK.csv.

- `Components.kicad_sym` : symboles personnalisés.
- `Components.pretty/` : empreintes `.kicad_mod`.
- `3dmodels/` : modèles STEP/WRL.

Cette bibliothèque est initialement vide. Les bibliothèques officielles KiCad restent installées sur Debian. Ajouter ici uniquement les composants personnalisés vérifiés contre leurs datasheets, avec référence fabricant exacte et provenance. Ne pas modifier les bibliothèques officielles. Pour chaque projet, copier les dépendances personnalisées nécessaires dans une bibliothèque locale au projet et configurer ses `sym-lib-table` et `fp-lib-table` avec des chemins `${KIPRJMOD}` adaptés ; adapter également les chemins des modèles 3D. Vérifier la compatibilité avec la version de KiCad installée.
