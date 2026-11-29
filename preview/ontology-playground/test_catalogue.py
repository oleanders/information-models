import unittest

from rdflib import Graph, Literal, Namespace
from rdflib.namespace import OWL, RDF, RDFS, XSD

from catalogue import META, display_model


class PlaygroundProjectionTest(unittest.TestCase):
    def test_shared_slot_keeps_each_class_range_and_bound(self):
        ns = Namespace("https://modell.samt-bu.no/test/")
        rdf = Graph().parse(format="turtle", data=f"""
            @prefix : <{ns}> .
            @prefix owl: <{OWL}> .
            @prefix rdfs: <{RDFS}> .
            @prefix xsd: <{XSD}> .
            :Rolle a owl:Class .
            :Deltaker a owl:Class ; rdfs:subClassOf :Rolle .
            :Tilbud a owl:Class .
            :Resultat a owl:Class ; rdfs:subClassOf
                [ a owl:Restriction ; owl:onProperty :gjelder ; owl:allValuesFrom :Tilbud ],
                [ a owl:Restriction ; owl:onProperty :gjelder ; owl:maxCardinality 1 ] .
            :Dokumentasjon a owl:Class ; rdfs:subClassOf
                [ a owl:Restriction ; owl:onProperty :gjelder ; owl:allValuesFrom :Deltaker ],
                [ a owl:Restriction ; owl:onProperty :navn ; owl:allValuesFrom xsd:string ] .
        """)
        view = display_model(rdf, "Test")
        links = {(view.value(p, RDFS.domain), view.value(p, RDFS.range), str(view.value(p, META.cardinality)))
                 for p in view.subjects(RDF.type, OWL.ObjectProperty)}
        self.assertEqual(links, {(ns.Resultat, ns.Tilbud, "many-to-one"),
                                 (ns.Dokumentasjon, ns.Deltaker, "many-to-many")})
        self.assertIn((ns.Deltaker, RDFS.subClassOf, ns.Rolle), view)
        field, = view.subjects(RDF.type, OWL.DatatypeProperty)
        self.assertIn((field, RDFS.label, Literal("navn")), view)
        self.assertIn((field, RDFS.range, XSD.string), view)
