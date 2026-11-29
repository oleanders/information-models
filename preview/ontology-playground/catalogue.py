"""Build display models for Microsoft Playground from the published OWL graphs."""
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS, SKOS, XSD

META = Namespace("https://microsoft.github.io/Ontology-Playground/ns/metadata#")


def display_model(source, title):
    view = Graph()
    ontology = URIRef("urn:samt-bu:playground:model")
    view.add((ontology, RDF.type, OWL.Ontology))
    view.add((ontology, RDFS.label, Literal(title)))
    classes = {c for c in source.subjects(RDF.type, OWL.Class) if isinstance(c, URIRef)}
    for cls in classes:
        view.add((cls, RDF.type, OWL.Class))
        for predicate, target in [(RDFS.label, RDFS.label), (SKOS.definition, RDFS.comment)]:
            for value in source.objects(cls, predicate):
                view.add((cls, target, value))
        restrictions = {}
        for parent in source.objects(cls, RDFS.subClassOf):
            if parent in classes:
                view.add((cls, RDFS.subClassOf, parent))
            prop = source.value(parent, OWL.onProperty)
            if isinstance(prop, URIRef) and (parent, RDF.type, OWL.Restriction) in source:
                restrictions.setdefault(prop, []).append(parent)

        for prop, rules in restrictions.items():
            targets = {t for rule in rules for t in source.objects(rule, OWL.allValuesFrom)}
            single = any(
                int(limit) <= 1
                for rule in rules
                for bound in (OWL.cardinality, OWL.maxCardinality)
                for limit in source.objects(rule, bound)
            )
            for target in targets:
                if target not in classes and not str(target).startswith(str(XSD)):
                    continue
                # A slot can have a different range on each class (e.g. gjelder).
                key = '\n'.join(map(str, (cls, prop, target))).encode()
                edge = URIRef("urn:samt-bu:playground#" + hashlib.sha256(key).hexdigest())
                view.add((edge, RDF.type, OWL.ObjectProperty if target in classes else OWL.DatatypeProperty))
                view.add((edge, RDFS.domain, cls))
                view.add((edge, RDFS.range, target))
                view.add((edge, RDFS.seeAlso, prop))
                label = source.value(prop, DCTERMS.title) or source.value(prop, RDFS.label)
                view.add((edge, RDFS.label, label or Literal(re.split(r'[/#]', str(prop))[-1])))
                for definition in source.objects(prop, SKOS.definition):
                    view.add((edge, RDFS.comment, definition))
                if target in classes:
                    view.add((edge, META.cardinality, Literal("many-to-one" if single else "many-to-many")))
    return view


def build(site, catalogue, site_url):
    entries = {}

    def add(key, source_file, slug, title):
        source = Graph().parse(site / source_file, format="xml")
        dest = catalogue / "external" / "samt-bu" / slug
        dest.mkdir(parents=True, exist_ok=True)
        display_model(source, title).serialize(dest / "visning.rdf", format="xml")
        metadata = {
            "name": title,
            "description": "Visningsmodell generert fra SAMT-BUs OWL-eksport.",
            "category": "general",
            "author": "SAMT-BU",
            "license": ", ".join(sorted({str(v) for v in source.objects(None, DCTERMS.license)})) or "NOASSERTION",
            "sourceUrl": site_url.rstrip('/') + '/' + quote(source_file),
        }
        (dest / "metadata.json").write_text(json.dumps(metadata, ensure_ascii=False))
        entries[key] = f"external/samt-bu/{slug}"

    for ttl in (site / "linkml/models.txt").read_text().splitlines():
        name = ttl.removesuffix(".ttl")
        slug = name if re.fullmatch(r"[a-z0-9]+(?:[-_][a-z0-9]+)*", name) else "x--" + name.encode().hex()
        add(ttl, f"linkml/{name}.rdf", "model-" + slug, name)
    add("", "ontology-playground/all.rdf", "all", "Alle modeller")
    (site / "ontology-playground/models.json").write_text(json.dumps(entries))


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3])
