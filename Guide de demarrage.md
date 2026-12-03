# Bienvenue dans le vault — mode d'emploi

> [!important] Deux choses différentes
> Une **décision retenue** signifie que le fondateur l'a choisie ; cela ne prouve **pas** son efficacité commerciale ou technique. Une **hypothèse validée** exige des résultats vérifiables.

## Pour commencer (5 minutes)

1. Cloner le dépôt, puis dans Obsidian choisir **Ouvrir un dossier comme coffre / Open folder as vault** et sélectionner `obsidian-agent-vault`.
2. Ouvrir [[ACCUEIL]] puis le fichier [[Carte stratégique|Carte stratégique]] (dans `01 - Cartes/`).
3. Lire [[Mode d'emploi - Agents]] et [[Regles de gouvernance]].
4. Après une nouvelle discussion, déposer sa transcription ou un résumé dans `00 - Inbox`, puis lancer la revue (Codex ou Claude Code) avec [[PROMPT - Traiter une discussion]].
5. Vérifier les propositions dans `09 - Revues` avant de modifier les décisions structurantes.

## À quoi servent les vues ?

- **Canvas** : carte stratégique volontaire, lisible, construite à la main.
- **Graph View** : graphe automatique généré par les liens des liens entre notes ; utile pour explorer, pas pour arbitrer une stratégie.
- **ACCUEIL** : état actuel du projet et accès rapides.
- **AGENTS.md** : règles que l'agent lit lorsqu'il travaille dans ce dossier (Claude Code les charge via `CLAUDE.md`).

## Ce qui fonctionne immédiatement

- Notes d'**exemple fictives** (une décision, une hypothèse, une action, une contradiction) et un Canvas, à remplacer par les vôtres.
- Rôles de cinq agents et instructions d'orchestration pour Codex ou Claude Code.
- Audit local sans dépendance externe : `python3 tools/vaultctl.py audit`.

## Ce qui n'est PAS automatique par magie

Obsidian n'exécute pas des agents IA en continu. Les agents décrits ici constituent **un protocole prêt à utiliser avec un agent de code (Codex, Claude Code)**, pas un service de surveillance déjà déployé. La détection sémantique des contradictions nécessite une session d'agent avec accès à ce dossier ; elle n'est pas garantie par l'audit Python. Aucune conversation ChatGPT ne se synchronise d'elle-même avec le vault.

## Données et sécurité

Ne colle pas dans le vault des informations client confidentielles, des mots de passe, des données personnelles réelles ou des transcriptions non autorisées. Avant d'accorder à un agent l'accès à ce dossier, vérifier ses paramètres de traitement et les règles des données concernées. Obsidian ne chiffre pas le dossier local par défaut : utiliser FileVault et des sauvegardes adaptées.

[[ACCUEIL]] · [[Regles de gouvernance]] · [[Mode d'emploi - Agents]]
