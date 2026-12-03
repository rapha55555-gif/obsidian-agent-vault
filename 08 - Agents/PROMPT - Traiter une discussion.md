# PROMPT — Traiter une discussion dans Codex

Copier-colle le bloc ci-dessous dans Codex, après avoir ouvert le dossier **racine** du vault comme projet de travail. Déposer avant cela le nouvel échange dans `00 - Inbox`.

---

Lis `AGENTS.md`, `06 - Gouvernance/Regles de gouvernance.md` et les cinq fiches AGENT-01 à AGENT-05.

Mission : analyser tous les fichiers nouveaux de `00 - Inbox`, comparer leur contenu aux notes canoniques et préparer **une revue cohérente du projet**. Si tu peux déléguer, demande à cinq sous-agents spécialisés de produire des avis indépendants ; sinon exécute les cinq rôles séquentiellement. Délimite les sources consultées.

Livrable obligatoire : crée dans `09 - Revues` un fichier daté `REV-AAAA-MM-JJ - Propositions.md` avec :
1. nouvelles idées discutées,
2. décisions explicitement prises avec extrait bref et source,
3. hypothèses non vérifiées,
4. changements et contradictions avec état antérieur et proposé,
5. actions concrètes (responsable, critère de terminé, priorité),
6. changements de notes proposés sous forme de liste de fichiers,
7. questions qui exigent l'arbitrage du fondateur,
8. score de confiance et limites de la revue.

Tu peux corriger de manière non destructive les liens manifestement cassés et les fautes simples. Tu ne peux PAS promouvoir une hypothèse à `confirmee`, modifier les décisions structurantes, archiver une note encore référencée ou affirmer un pilote sans validation humaine. Ne supprime aucune source. Ne transfère pas de données confidentielles hors du périmètre autorisé.

Termine par un rapport concis et exécute `python3 tools/vaultctl.py audit`. N'applique les changements structurants **qu'après** instruction explicite de ma part.

---

[[Mode d'emploi - Agents]] · [[Regles de gouvernance]]
