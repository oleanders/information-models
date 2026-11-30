# Information Models

[![Publisering på main](https://github.com/samt-x/information-models/actions/workflows/ontology-preview.yml/badge.svg?branch=main&event=push)](https://github.com/samt-x/information-models/actions/workflows/ontology-preview.yml?query=branch%3Amain+event%3Apush)
[![LinkML-validering på main](https://github.com/samt-x/information-models/actions/workflows/validate-linkml.yml/badge.svg?branch=main&event=push)](https://github.com/samt-x/information-models/actions/workflows/validate-linkml.yml?query=branch%3Amain+event%3Apush)

## Modeller

Modellene er skrevet i LinkML-format. OWL-modeller og dokumentasjon blir generert med GitHub Actions automatisk ved endringer. Nå finnes følgende modeller:

- [Kjerne](linkml/kjerne.yaml)
- [Opplæring](linkml/opplaring.yaml)

### Ontologier

Hver LinkML-modell eksporteres som en OWL-ontologi i to formater.

| Modell | Turtle | RDF/XML |
| --- | --- | --- |
| Kjerne | [kjerne.ttl](https://samt-x.github.io/information-models/linkml/kjerne.ttl) | [kjerne.rdf](https://samt-x.github.io/information-models/linkml/kjerne.rdf) |
| Opplæring | [opplaring.ttl](https://samt-x.github.io/information-models/linkml/opplaring.ttl) | [opplaring.rdf](https://samt-x.github.io/information-models/linkml/opplaring.rdf) |

## Verktøy

Åpne `linkml/` med **Open Local Folder** i [LinkML Modeler](https://samt-x.github.io/information-models/linkml-modeler/). Gi nettleseren skrivetilgang for å lagre endringer i de lokale YAML-filene med **Save**.

[LinkML-dokumentasjon](https://samt-x.github.io/information-models/) genereres direkte fra LinkML-modellene. 

De eksporterte OWL-modellene blir også publisert til følgende verktøy:

- [Ontology Explorer](https://samt-x.github.io/information-models/ontology-explorer/) – _Slå opp en klasse og les om egenskapene dens._
- [Reactodia](https://samt-x.github.io/information-models/reactodia/) – _Utforsk modellen som et diagram og følg relasjonene fra klasse til klasse._
- [Microsoft Ontology Playground](https://samt-x.github.io/information-models/ontology-playground/) – _Undersøk feltene i en klasse, eller bruk stifinneren til å se hvordan klasser henger sammen._
