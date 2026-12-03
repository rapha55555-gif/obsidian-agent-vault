# AGENTS.md — Protocole des agents du vault (Codex / Claude Code)

Projet : organiser la connaissance, les décisions et l'exécution d'un projet (modèle conçu pour une startup IA B2B ; contenu d'exemple fictif). Ce dossier est **un vault Obsidian en Markdown** ; pas un dépôt de code de production.

## Carte de navigation à lire en premier

- `ACCUEIL.md` — état actuel.
- `06 - Gouvernance/Regles de gouvernance.md` — statuts et droits de modification.
- `06 - Gouvernance/Registre des decisions.md` — décisions réellement prises.
- `06 - Gouvernance/Registre des hypotheses.md` — assertions non prouvées.
- `06 - Gouvernance/Contradictions et arbitrages.md` — tensions historiques.
- `08 - Agents/Mode d'emploi - Agents.md` — méthode d'orchestration.
- `08 - Agents/AGENT-01*` à `AGENT-05*` — rôles spécialisés.

## Règles obligatoires

1. **Ne pas confondre** décision retenue (choix) avec hypothèse confirmée (preuve).
2. Ne jamais inventer de source ou d'approbation. Citer les nouvelles discussions par chemin de fichier, et si possible par extrait bref.
3. Protéger les faits historiques : ne pas effacer les anciennes décisions, marquer un remplacement dans une note de tension.
4. Avant toute modification stratégique, générer une proposition `09 - Revues/REV-...md` et obtenir validation de l'utilisateur.
5. Les modifications purement techniques non destructives (liens fautifs, formatage évident) peuvent être appliquées, puis auditées.
6. Ne jamais manipuler de données réelles d'un client ou de secrets dans le vault.
7. Conserver des liens Obsidian des liens internes entre notes valides ; éviter les duplications d'information canonique.
8. Ne pas ajouter d'outils, plugins Obsidian, scripts ou dépendances sans besoin clair et validation.
9. Limiter les priorités courantes à trois dans `07 - Execution/Roadmap et priorites.md`.
10. À la fin de chaque revue, exécuter `python3 tools/vaultctl.py audit` et résumer les changements proposés, appliqués et refusés.

## Flux de travail des agents

Lorsqu'un fichier nouveau apparaît dans `00 - Inbox`, orchestrer : Extracteur → Arbitre de statut → Critique et contradictions → Planificateur → Archiviste. Si le moteur supporte les sous-agents, déléguer les avis indépendants (extraction et contradiction) ; **fusionner** leurs résultats dans une seule revue cohérente. Sinon, appliquer les rôles séquentiellement. Faire approuver les décisions structurantes avant d'écrire les registres.

## Conventions de note

Chaque nouvelle note structurante commence avec :
`id`, `type`, `statut`, `date`, `source`, `preuve`, `tags` en frontmatter YAML. Utiliser les statuts autorisés dans `Regles de gouvernance`.

## Frontières

- Ne pas prétendre fonctionner en arrière-plan ni synchroniser ChatGPT automatiquement.
- Ne pas exécuter de commandes ou scripts hors du vault sans consentement.
- Ne pas faire de promotions de statut en l'absence de preuves.
