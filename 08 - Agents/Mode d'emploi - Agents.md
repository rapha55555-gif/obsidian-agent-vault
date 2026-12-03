# Mode d'emploi — Système d'agents de maintenance du vault

## Ce qui est prêt
Un `AGENTS.md` à la racine (instructions lues par Codex), **cinq rôles spécialisés** documentés dans ce dossier, un prompt d'orchestration et un audit Python sans dépendance.

**Réalité d'exécution :** les cinq agents sont des rôles de travail pour Codex. Codex peut les répartir en sous-agents lorsqu'il dispose de cette capacité ; sinon, il les exécute séquentiellement en suivant leurs fiches. Aucun service d'IA n'est actuellement programmé pour tourner sans intervention.

## Les cinq rôles

1. [[AGENT-01 - Extracteur]] — nouvelles idées, affirmations, demandes, décisions explicites.
2. [[AGENT-02 - Arbitre de statut]] — classer décision, hypothèse, proposition et preuve.
3. [[AGENT-03 - Critique et contradictions]] — conflits, changements, omissions et risques.
4. [[AGENT-04 - Planificateur]] — actions, dépendances, priorité et définition de terminé.
5. [[AGENT-05 - Archiviste]] — noms, liens, doublons, synthèses et état de l'inbox.

## Workflow de nouvelle discussion

1. Copier le résumé ou une transcription autorisée dans `00 - Inbox` ; la source doit être datée.
2. Ouvrir le dossier du vault dans l'application Codex sur macOS.
3. Coller le texte de [[PROMPT - Traiter une discussion]].
4. Lire le rapport de proposition créé dans `09 - Revues`.
5. Autoriser explicitement les changements structurants (statuts, décisions, archives), puis demander à Codex de les appliquer.
6. Exécuter `python3 tools/vaultctl.py audit` pour vérifier les liens, métadonnées et Canvas.

## Quand l'utiliser ?
Après une discussion importante ou une fois par semaine. Trop de maintenance peut devenir une distraction ; limiter la revue à l'essentiel.

## Non-autonomie
Sans exécution de Codex sur le dossier, les fiches d'agents ne font rien. L'audit Python détecte des problèmes structuraux, **pas des contradictions sémantiques**. Pour la sécurité, pas de collecte silencieuse des conversations ou fichiers extérieurs au vault.

[[Regles de gouvernance]] · [[PROMPT - Traiter une discussion]] · [[ACCUEIL]]
