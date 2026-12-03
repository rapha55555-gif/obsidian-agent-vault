# Règles de gouvernance du vault

## Sources de vérité (priorité)
1. Déclarations explicites et récentes du fondateur, avec provenance.
2. Données observées et tests reproductibles, datés.
3. Hypothèses, idées et suggestions d'assistant, **jamais** équivalentes à une décision.
4. Anciennes synthèses uniquement pour l'historique, pas pour contredire un changement clair.

## Statuts et sens

| Type | Statuts possibles | Signification |
|---|---|---|
| decision | `retenue`, `a_confirmer`, `remplacee`, `abandonnee` | Choix de travail, **pas preuve de succès** |
| hypothese | `a_tester`, `en_test`, `confirmee`, `refutee`, `suspendue` | `confirmee` nécessite preuves documentées |
| idee | `discutee`, `a_explorer`, `abandonnee`, `integree` | Ne doit pas entrer dans la roadmap sans arbitrage |
| action | `a_faire`, `en_cours`, `bloquee`, `faite`, `annulee` | `faite` nécessite résultat ou preuve |
| autres | `actif`, `propose`, `a_verifier`, `a_explorer`, `archive` | Notes informatives / non décisionnelles |

## Règles non négociables pour les agents

1. Ne jamais inventer une citation, une date d'engagement, un pilote, une preuve ou un accord client.
2. Ne jamais présenter une hypothèse comme confirmée sans rapport daté, métrique et méthode de test.
3. L'explicite prime : « je pense » n'est pas la même chose que « je décide » ; si ambigu, proposer `a_confirmer`.
4. Ne jamais supprimer ni écraser une décision précédente ; marquer `remplacee`, créer l'évolution et expliquer pourquoi.
5. Les désaccords peuvent être de simples changements de périmètre ; indiquer les deux interprétations avant de conclure à une contradiction.
6. Changement stratégique substantiel : d'abord proposition dans `09 - Revues`, validation par le fondateur ensuite.
7. Archivage réversible : déplacer dans `99 - Archives` avec renvoi ; ne pas effacer les sources.
8. Ne pas exporter des données confidentielles à un modèle ou système externe sans autorisation.
9. Garder la note de pilotage courte. Pas plus de 3 priorités actives par semaine.
10. Une même information doit être définie dans une note canonique et liée depuis les autres.

## Métadonnées minimales

Frontmatter YAML : `id`, `type`, `statut`, `date`, `source`, `preuve`, `tags`. Les liens des liens entre notes du corps donnent la navigation Graph View. Les notes décisions contiennent en plus date, options, motifs, limites et condition de réexamen.

## Revue humaine

Les agents peuvent faire des propositions, organiser des notes non critiques et diagnostiquer des liens. Ils ne peuvent **pas** inventer une confirmation. Le dossier `09 - Revues` est un sas pour arbitrages, contradictions et promotions de statut.

[[Registre des decisions]] · [[Registre des hypotheses]] · [[Contradictions et arbitrages]]
