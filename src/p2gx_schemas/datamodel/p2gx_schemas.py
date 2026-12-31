# Auto generated from p2gx_schemas.yaml by pythongen.py version: 0.0.1
# Schema: p2gx_schemas
#
# id: https://w3id.org/P2GX/p2gx-schemas/p2gx_schemas
# description: All P2GX data asset schemas in one place, for documentation and code generation. Each file type has its own schema file; add new ones to the imports below.
# license: MIT

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import String

metamodel_version = "1.12.0"
version = None

# Namespaces
HP = CurieNamespace('HP', 'http://purl.obolibrary.org/obo/HP_')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
P2GX = CurieNamespace('p2gx', 'https://w3id.org/P2GX/p2gx-schemas/')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = P2GX


# Types
class AnnotationReference(String):
    """ A publication (PMID), an entry in OMIM, Orphanet or DECIPHER, a book (ISBN) or a web address. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "AnnotationReference"
    type_model_uri = P2GX.AnnotationReference


class PhenotypeFrequency(String):
    """ A count of affected and examined persons (7/13), a term below Frequency (HP:0040279) or a percentage (17%). The terms are HP:0040280 Obligate (100%), HP:0040281 Very frequent (80 to 99%), HP:0040282 Frequent (30 to 79%), HP:0040283 Occasional (5 to 29%), HP:0040284 Very rare (1 to 4%) and HP:0040285 Excluded (0%). """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "PhenotypeFrequency"
    type_model_uri = P2GX.PhenotypeFrequency


class BiocurationEntry(String):
    """ Curator and date, e.g. HPO:probinson[2021-06-21] or ORCID:0000-0002-0736-9199[2026-01-13]. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "BiocurationEntry"
    type_model_uri = P2GX.BiocurationEntry


class GeneToPhenotypeFrequency(String):
    """ A count of affected and examined persons (15/15), a term below Frequency (HP:0040279), a percentage (17%), or "-" if the frequency is not known. The terms are HP:0040280 Obligate (100%), HP:0040281 Very frequent (80 to 99%), HP:0040282 Frequent (30 to 79%), HP:0040283 Occasional (5 to 29%), HP:0040284 Very rare (1 to 4%) and HP:0040285 Excluded (0%). """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "GeneToPhenotypeFrequency"
    type_model_uri = P2GX.GeneToPhenotypeFrequency


class MaxoaTarget(String):
    """ Identifier of an HPO term, or of a disease in Mondo. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "MaxoaTarget"
    type_model_uri = P2GX.MaxoaTarget


class MaxoaSource(String):
    """ PubMed identifier, address of an NCBI Bookshelf entry, or OMIM entry. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "MaxoaSource"
    type_model_uri = P2GX.MaxoaSource


class Label(String):
    """ A name or label with at least one visible character. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "Label"
    type_model_uri = P2GX.Label


class HpoId(String):
    """ Identifier of a term in the Human Phenotype Ontology, e.g. HP:0001166. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "HpoId"
    type_model_uri = P2GX.HpoId


class MaxoId(String):
    """ Identifier of a term in the Medical Action Ontology, e.g. MAXO:0001175. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "MaxoId"
    type_model_uri = P2GX.MaxoId


class MondoId(String):
    """ Identifier of a disease in Mondo, e.g. MONDO:0010200. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "MondoId"
    type_model_uri = P2GX.MondoId


class ChebiId(String):
    """ Identifier of a substance in ChEBI, e.g. CHEBI:6367. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "ChebiId"
    type_model_uri = P2GX.ChebiId


class RareDiseaseId(String):
    """ Identifier of a disease in OMIM (OMIM:154700), Orphanet (ORPHA:79414) or DECIPHER (DECIPHER:16). """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "RareDiseaseId"
    type_model_uri = P2GX.RareDiseaseId


class NcbiGeneNumber(String):
    """ NCBI Gene identifier without a prefix, e.g. 16. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "NcbiGeneNumber"
    type_model_uri = P2GX.NcbiGeneNumber


class NcbiGeneCurie(String):
    """ NCBI Gene identifier with a prefix, e.g. NCBIGene:16. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "NcbiGeneCurie"
    type_model_uri = P2GX.NcbiGeneCurie


class GeneSymbol(String):
    """ Gene symbol, or "-" if no symbol was found. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "GeneSymbol"
    type_model_uri = P2GX.GeneSymbol


class OrcidCurie(String):
    """ ORCID of a person with the prefix, e.g. ORCID:0000-0002-0736-9199. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "OrcidCurie"
    type_model_uri = P2GX.OrcidCurie


class IsoDate(String):
    """ Date in the form YYYY-MM-DD. """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "IsoDate"
    type_model_uri = P2GX.IsoDate


# Class references



@dataclass(repr=False)
class PhenotypeAnnotation(YAMLRoot):
    """
    The main annotation file of the HPO project. Each row says that a phenotypic feature, a mode of inheritance or a
    clinical course is present, or explicitly absent, in persons with a disease, and gives the source for it. The
    three gene files are derived from this one.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = P2GX["PhenotypeAnnotation"]
    class_class_curie: ClassVar[str] = "p2gx:PhenotypeAnnotation"
    class_name: ClassVar[str] = "PhenotypeAnnotation"
    class_model_uri: ClassVar[URIRef] = P2GX.PhenotypeAnnotation

    database_id: Union[str, RareDiseaseId] = None
    disease_name: Union[str, Label] = None
    hpo_id: Union[str, HpoId] = None
    reference: Union[Union[str, AnnotationReference], list[Union[str, AnnotationReference]]] = None
    evidence: Union[str, "HpoaEvidenceEnum"] = None
    aspect: Union[str, "AspectEnum"] = None
    biocuration: Union[Union[str, BiocurationEntry], list[Union[str, BiocurationEntry]]] = None
    qualifier: Optional[Union[str, "QualifierEnum"]] = None
    onset: Optional[Union[str, HpoId]] = None
    frequency: Optional[Union[str, PhenotypeFrequency]] = None
    sex: Optional[Union[str, "AnnotationSexEnum"]] = None
    modifier: Optional[Union[Union[str, HpoId], list[Union[str, HpoId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.database_id):
            self.MissingRequiredField("database_id")
        if not isinstance(self.database_id, RareDiseaseId):
            self.database_id = RareDiseaseId(self.database_id)

        if self._is_empty(self.disease_name):
            self.MissingRequiredField("disease_name")
        if not isinstance(self.disease_name, Label):
            self.disease_name = Label(self.disease_name)

        if self._is_empty(self.hpo_id):
            self.MissingRequiredField("hpo_id")
        if not isinstance(self.hpo_id, HpoId):
            self.hpo_id = HpoId(self.hpo_id)

        if self._is_empty(self.reference):
            self.MissingRequiredField("reference")
        if not isinstance(self.reference, list):
            self.reference = [self.reference] if self.reference is not None else []
        self.reference = [v if isinstance(v, AnnotationReference) else AnnotationReference(v) for v in self.reference]

        if self._is_empty(self.evidence):
            self.MissingRequiredField("evidence")
        if not isinstance(self.evidence, HpoaEvidenceEnum):
            self.evidence = HpoaEvidenceEnum(self.evidence)

        if self._is_empty(self.aspect):
            self.MissingRequiredField("aspect")
        if not isinstance(self.aspect, AspectEnum):
            self.aspect = AspectEnum(self.aspect)

        if self._is_empty(self.biocuration):
            self.MissingRequiredField("biocuration")
        if not isinstance(self.biocuration, list):
            self.biocuration = [self.biocuration] if self.biocuration is not None else []
        self.biocuration = [v if isinstance(v, BiocurationEntry) else BiocurationEntry(v) for v in self.biocuration]

        if self.qualifier is not None and not isinstance(self.qualifier, QualifierEnum):
            self.qualifier = QualifierEnum(self.qualifier)

        if self.onset is not None and not isinstance(self.onset, HpoId):
            self.onset = HpoId(self.onset)

        if self.frequency is not None and not isinstance(self.frequency, PhenotypeFrequency):
            self.frequency = PhenotypeFrequency(self.frequency)

        if self.sex is not None and not isinstance(self.sex, AnnotationSexEnum):
            self.sex = AnnotationSexEnum(self.sex)

        if not isinstance(self.modifier, list):
            self.modifier = [self.modifier] if self.modifier is not None else []
        self.modifier = [v if isinstance(v, HpoId) else HpoId(v) for v in self.modifier]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PhenotypeFileHeader(YAMLRoot):
    """
    The "#key: value" lines at the top of phenotype.hpoa. A hyphen in a key is an underscore here (hpo-version is
    hpo_version).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = P2GX["PhenotypeFileHeader"]
    class_class_curie: ClassVar[str] = "p2gx:PhenotypeFileHeader"
    class_name: ClassVar[str] = "PhenotypeFileHeader"
    class_model_uri: ClassVar[URIRef] = P2GX.PhenotypeFileHeader

    description: Union[str, Label] = None
    version: Union[str, IsoDate] = None
    tracker: str = None
    hpo_version: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.description):
            self.MissingRequiredField("description")
        if not isinstance(self.description, Label):
            self.description = Label(self.description)

        if self._is_empty(self.version):
            self.MissingRequiredField("version")
        if not isinstance(self.version, IsoDate):
            self.version = IsoDate(self.version)

        if self._is_empty(self.tracker):
            self.MissingRequiredField("tracker")
        if not isinstance(self.tracker, str):
            self.tracker = str(self.tracker)

        if self._is_empty(self.hpo_version):
            self.MissingRequiredField("hpo_version")
        if not isinstance(self.hpo_version, str):
            self.hpo_version = str(self.hpo_version)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GeneToPhenotypeAssociation(YAMLRoot):
    """
    For each gene, the HPO terms of the diseases it is associated with. A row joins genes_to_disease.txt and
    phenotype.hpoa: the gene is linked to the disease, and the disease is annotated with the term. It lists the
    annotated terms only, not their ancestors.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = P2GX["GeneToPhenotypeAssociation"]
    class_class_curie: ClassVar[str] = "p2gx:GeneToPhenotypeAssociation"
    class_name: ClassVar[str] = "GeneToPhenotypeAssociation"
    class_model_uri: ClassVar[URIRef] = P2GX.GeneToPhenotypeAssociation

    ncbi_gene_id: Union[str, NcbiGeneNumber] = None
    gene_symbol: Union[str, GeneSymbol] = None
    hpo_id: Union[str, HpoId] = None
    hpo_name: Union[str, Label] = None
    frequency: Union[str, GeneToPhenotypeFrequency] = None
    disease_id: Union[str, RareDiseaseId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.ncbi_gene_id):
            self.MissingRequiredField("ncbi_gene_id")
        if not isinstance(self.ncbi_gene_id, NcbiGeneNumber):
            self.ncbi_gene_id = NcbiGeneNumber(self.ncbi_gene_id)

        if self._is_empty(self.gene_symbol):
            self.MissingRequiredField("gene_symbol")
        if not isinstance(self.gene_symbol, GeneSymbol):
            self.gene_symbol = GeneSymbol(self.gene_symbol)

        if self._is_empty(self.hpo_id):
            self.MissingRequiredField("hpo_id")
        if not isinstance(self.hpo_id, HpoId):
            self.hpo_id = HpoId(self.hpo_id)

        if self._is_empty(self.hpo_name):
            self.MissingRequiredField("hpo_name")
        if not isinstance(self.hpo_name, Label):
            self.hpo_name = Label(self.hpo_name)

        if self._is_empty(self.frequency):
            self.MissingRequiredField("frequency")
        if not isinstance(self.frequency, GeneToPhenotypeFrequency):
            self.frequency = GeneToPhenotypeFrequency(self.frequency)

        if self._is_empty(self.disease_id):
            self.MissingRequiredField("disease_id")
        if not isinstance(self.disease_id, RareDiseaseId):
            self.disease_id = RareDiseaseId(self.disease_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PhenotypeToGeneAssociation(YAMLRoot):
    """
    For each HPO term, all genes linked to the term or to any term below it. Use it to get the genes for a broad term
    such as Abnormality of the cardiovascular system without reading the ontology. It is the opposite view of
    genes_to_phenotype.txt, with the ancestors added.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = P2GX["PhenotypeToGeneAssociation"]
    class_class_curie: ClassVar[str] = "p2gx:PhenotypeToGeneAssociation"
    class_name: ClassVar[str] = "PhenotypeToGeneAssociation"
    class_model_uri: ClassVar[URIRef] = P2GX.PhenotypeToGeneAssociation

    hpo_id: Union[str, HpoId] = None
    hpo_name: Union[str, Label] = None
    ncbi_gene_id: Union[str, NcbiGeneNumber] = None
    gene_symbol: Union[str, GeneSymbol] = None
    disease_id: Union[str, RareDiseaseId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.hpo_id):
            self.MissingRequiredField("hpo_id")
        if not isinstance(self.hpo_id, HpoId):
            self.hpo_id = HpoId(self.hpo_id)

        if self._is_empty(self.hpo_name):
            self.MissingRequiredField("hpo_name")
        if not isinstance(self.hpo_name, Label):
            self.hpo_name = Label(self.hpo_name)

        if self._is_empty(self.ncbi_gene_id):
            self.MissingRequiredField("ncbi_gene_id")
        if not isinstance(self.ncbi_gene_id, NcbiGeneNumber):
            self.ncbi_gene_id = NcbiGeneNumber(self.ncbi_gene_id)

        if self._is_empty(self.gene_symbol):
            self.MissingRequiredField("gene_symbol")
        if not isinstance(self.gene_symbol, GeneSymbol):
            self.gene_symbol = GeneSymbol(self.gene_symbol)

        if self._is_empty(self.disease_id):
            self.MissingRequiredField("disease_id")
        if not isinstance(self.disease_id, RareDiseaseId):
            self.disease_id = RareDiseaseId(self.disease_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GeneToDiseaseAssociation(YAMLRoot):
    """
    The gene and disease pairs that the HPO project uses to connect genes with phenotypes. They are taken from NCBI
    for OMIM diseases and from Orphanet for Orphanet diseases, and are not curated by the HPO team.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = P2GX["GeneToDiseaseAssociation"]
    class_class_curie: ClassVar[str] = "p2gx:GeneToDiseaseAssociation"
    class_name: ClassVar[str] = "GeneToDiseaseAssociation"
    class_model_uri: ClassVar[URIRef] = P2GX.GeneToDiseaseAssociation

    ncbi_gene_id: Union[str, NcbiGeneCurie] = None
    gene_symbol: Union[str, GeneSymbol] = None
    association_type: Union[str, "GeneDiseaseAssociationTypeEnum"] = None
    disease_id: Union[str, RareDiseaseId] = None
    source: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.ncbi_gene_id):
            self.MissingRequiredField("ncbi_gene_id")
        if not isinstance(self.ncbi_gene_id, NcbiGeneCurie):
            self.ncbi_gene_id = NcbiGeneCurie(self.ncbi_gene_id)

        if self._is_empty(self.gene_symbol):
            self.MissingRequiredField("gene_symbol")
        if not isinstance(self.gene_symbol, GeneSymbol):
            self.gene_symbol = GeneSymbol(self.gene_symbol)

        if self._is_empty(self.association_type):
            self.MissingRequiredField("association_type")
        if not isinstance(self.association_type, GeneDiseaseAssociationTypeEnum):
            self.association_type = GeneDiseaseAssociationTypeEnum(self.association_type)

        if self._is_empty(self.disease_id):
            self.MissingRequiredField("disease_id")
        if not isinstance(self.disease_id, RareDiseaseId):
            self.disease_id = RareDiseaseId(self.disease_id)

        if self._is_empty(self.source):
            self.MissingRequiredField("source")
        if not isinstance(self.source, str):
            self.source = str(self.source)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TreatmentAnnotation(YAMLRoot):
    """
    Medical actions for persons with a rare disease, such as drugs, surgery, diets or things to avoid. Each row links
    an action to a phenotypic feature in a disease, says whether the action treats or prevents it or should be
    avoided, and cites the publication.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = P2GX["TreatmentAnnotation"]
    class_class_curie: ClassVar[str] = "p2gx:TreatmentAnnotation"
    class_name: ClassVar[str] = "TreatmentAnnotation"
    class_model_uri: ClassVar[URIRef] = P2GX.TreatmentAnnotation

    disease_id: Union[str, MondoId] = None
    disease_name: Union[str, Label] = None
    source_id: Union[str, MaxoaSource] = None
    maxo_id: Union[str, MaxoId] = None
    maxo_name: Union[str, Label] = None
    hpo_id: Union[str, MaxoaTarget] = None
    relation: Union[str, "MaxoaRelationEnum"] = None
    evidence: Union[str, "MaxoaEvidenceEnum"] = None
    author: Union[str, OrcidCurie] = None
    created: Union[str, IsoDate] = None
    extension_id: Optional[Union[str, ChebiId]] = None
    extension_name: Optional[str] = None
    comment: Optional[str] = None
    other: Optional[str] = None
    last_updated: Optional[Union[str, IsoDate]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.disease_id):
            self.MissingRequiredField("disease_id")
        if not isinstance(self.disease_id, MondoId):
            self.disease_id = MondoId(self.disease_id)

        if self._is_empty(self.disease_name):
            self.MissingRequiredField("disease_name")
        if not isinstance(self.disease_name, Label):
            self.disease_name = Label(self.disease_name)

        if self._is_empty(self.source_id):
            self.MissingRequiredField("source_id")
        if not isinstance(self.source_id, MaxoaSource):
            self.source_id = MaxoaSource(self.source_id)

        if self._is_empty(self.maxo_id):
            self.MissingRequiredField("maxo_id")
        if not isinstance(self.maxo_id, MaxoId):
            self.maxo_id = MaxoId(self.maxo_id)

        if self._is_empty(self.maxo_name):
            self.MissingRequiredField("maxo_name")
        if not isinstance(self.maxo_name, Label):
            self.maxo_name = Label(self.maxo_name)

        if self._is_empty(self.hpo_id):
            self.MissingRequiredField("hpo_id")
        if not isinstance(self.hpo_id, MaxoaTarget):
            self.hpo_id = MaxoaTarget(self.hpo_id)

        if self._is_empty(self.relation):
            self.MissingRequiredField("relation")
        if not isinstance(self.relation, MaxoaRelationEnum):
            self.relation = MaxoaRelationEnum(self.relation)

        if self._is_empty(self.evidence):
            self.MissingRequiredField("evidence")
        if not isinstance(self.evidence, MaxoaEvidenceEnum):
            self.evidence = MaxoaEvidenceEnum(self.evidence)

        if self._is_empty(self.author):
            self.MissingRequiredField("author")
        if not isinstance(self.author, OrcidCurie):
            self.author = OrcidCurie(self.author)

        if self._is_empty(self.created):
            self.MissingRequiredField("created")
        if not isinstance(self.created, IsoDate):
            self.created = IsoDate(self.created)

        if self.extension_id is not None and not isinstance(self.extension_id, ChebiId):
            self.extension_id = ChebiId(self.extension_id)

        if self.extension_name is not None and not isinstance(self.extension_name, str):
            self.extension_name = str(self.extension_name)

        if self.comment is not None and not isinstance(self.comment, str):
            self.comment = str(self.comment)

        if self.other is not None and not isinstance(self.other, str):
            self.other = str(self.other)

        if self.last_updated is not None and not isinstance(self.last_updated, IsoDate):
            self.last_updated = IsoDate(self.last_updated)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DiagnosticAnnotation(YAMLRoot):
    """
    For each HPO term, the medical actions that can show whether a person has the feature. For example, rib fusion can
    be seen on a chest radiograph. The rows do not depend on a disease, the same action works for every disease with
    the feature.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = P2GX["DiagnosticAnnotation"]
    class_class_curie: ClassVar[str] = "p2gx:DiagnosticAnnotation"
    class_name: ClassVar[str] = "DiagnosticAnnotation"
    class_model_uri: ClassVar[URIRef] = P2GX.DiagnosticAnnotation

    hpo_id: Union[str, HpoId] = None
    hpo_label: Union[str, Label] = None
    predicate_id: Union[str, "DiagnosticPredicateEnum"] = None
    maxo_id: Union[str, MaxoId] = None
    maxo_label: Union[str, Label] = None
    creator_id: Union[str, OrcidCurie] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.hpo_id):
            self.MissingRequiredField("hpo_id")
        if not isinstance(self.hpo_id, HpoId):
            self.hpo_id = HpoId(self.hpo_id)

        if self._is_empty(self.hpo_label):
            self.MissingRequiredField("hpo_label")
        if not isinstance(self.hpo_label, Label):
            self.hpo_label = Label(self.hpo_label)

        if self._is_empty(self.predicate_id):
            self.MissingRequiredField("predicate_id")
        if not isinstance(self.predicate_id, DiagnosticPredicateEnum):
            self.predicate_id = DiagnosticPredicateEnum(self.predicate_id)

        if self._is_empty(self.maxo_id):
            self.MissingRequiredField("maxo_id")
        if not isinstance(self.maxo_id, MaxoId):
            self.maxo_id = MaxoId(self.maxo_id)

        if self._is_empty(self.maxo_label):
            self.MissingRequiredField("maxo_label")
        if not isinstance(self.maxo_label, Label):
            self.maxo_label = Label(self.maxo_label)

        if self._is_empty(self.creator_id):
            self.MissingRequiredField("creator_id")
        if not isinstance(self.creator_id, OrcidCurie):
            self.creator_id = OrcidCurie(self.creator_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DiagnosticFileHeader(YAMLRoot):
    """
    The "#key: value" lines at the top of the file.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = P2GX["DiagnosticFileHeader"]
    class_class_curie: ClassVar[str] = "p2gx:DiagnosticFileHeader"
    class_name: ClassVar[str] = "DiagnosticFileHeader"
    class_model_uri: ClassVar[URIRef] = P2GX.DiagnosticFileHeader

    description: Union[str, Label] = None
    version: Union[str, IsoDate] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.description):
            self.MissingRequiredField("description")
        if not isinstance(self.description, Label):
            self.description = Label(self.description)

        if self._is_empty(self.version):
            self.MissingRequiredField("version")
        if not isinstance(self.version, IsoDate):
            self.version = IsoDate(self.version)

        super().__post_init__(**kwargs)


# Enumerations
class QualifierEnum(EnumDefinitionImpl):
    """
    Negation of an annotation.
    """
    NOT = PermissibleValue(
        text="NOT",
        description="Persons with the disease do not have the feature.")

    _defn = EnumDefinition(
        name="QualifierEnum",
        description="Negation of an annotation.",
    )

class HpoaEvidenceEnum(EnumDefinitionImpl):
    """
    Evidence codes used by the HPO project.
    """
    IEA = PermissibleValue(
        text="IEA",
        description="""Inferred from electronic annotation: text mining of the clinical descriptions in OMIM, used until about 2018.""")
    PCS = PermissibleValue(
        text="PCS",
        description="""Published clinical study: curated from an article, normally with a PubMed identifier in `reference`.""")
    TAS = PermissibleValue(
        text="TAS",
        description="""Traceable author statement: taken from a review or a disease entry in OMIM or Orphanet that refers to the original publication.""")

    _defn = EnumDefinition(
        name="HpoaEvidenceEnum",
        description="Evidence codes used by the HPO project.",
    )

class AnnotationSexEnum(EnumDefinitionImpl):
    """
    Sexes an annotation can be limited to.
    """
    MALE = PermissibleValue(
        text="MALE",
        description="The row applies to males only.")
    FEMALE = PermissibleValue(
        text="FEMALE",
        description="The row applies to females only.")

    _defn = EnumDefinition(
        name="AnnotationSexEnum",
        description="Sexes an annotation can be limited to.",
    )

class AspectEnum(EnumDefinitionImpl):
    """
    The HPO branch an annotation term is in.
    """
    P = PermissibleValue(
        text="P",
        description="Phenotypic abnormality, e.g. Seizure.",
        meaning=HP["0000118"])
    I = PermissibleValue(
        text="I",
        description="Mode of inheritance, e.g. Autosomal recessive inheritance.",
        meaning=HP["0000005"])
    C = PermissibleValue(
        text="C",
        description="Clinical course, e.g. the onset of the disease or its mortality.",
        meaning=HP["0031797"])
    M = PermissibleValue(
        text="M",
        description="Clinical modifier, e.g. Variable expressivity.",
        meaning=HP["0012823"])
    H = PermissibleValue(
        text="H",
        description="Past medical history, e.g. Maternal diabetes.",
        meaning=HP["0032443"])

    _defn = EnumDefinition(
        name="AspectEnum",
        description="The HPO branch an annotation term is in.",
    )

class GeneDiseaseAssociationTypeEnum(EnumDefinitionImpl):
    """
    Kinds of association in genes_to_disease.txt. The HPO documentation lists the values without defining them. The
    descriptions here follow the code that writes the file.
    """
    MENDELIAN = PermissibleValue(
        text="MENDELIAN",
        description="An OMIM disease that NCBI links to the gene without calling the link a susceptibility.")
    POLYGENIC = PermissibleValue(
        text="POLYGENIC",
        description="""An OMIM disease that NCBI links to the gene with the comment \"susceptibility\": variants raise the risk but do not cause the disease on their own.""")
    UNKNOWN = PermissibleValue(
        text="UNKNOWN",
        description="An Orphanet disease. The kind of association is not taken over from Orphanet.")

    _defn = EnumDefinition(
        name="GeneDiseaseAssociationTypeEnum",
        description="""Kinds of association in genes_to_disease.txt. The HPO documentation lists the values without defining them. The descriptions here follow the code that writes the file.""",
    )

class MaxoaRelationEnum(EnumDefinitionImpl):
    """
    The relations in docs/_static/relations.csv of maxo-annotations.
    """
    treats = PermissibleValue(
        text="treats",
        description="The medical action can be used to treat the phenotypic feature in persons with the disease.")
    prevents = PermissibleValue(
        text="prevents",
        description="The medical action can be used to prevent the phenotypic feature in persons with the disease.")
    investigates = PermissibleValue(
        text="investigates",
        description="""The medical action can be used to investigate the phenotypic feature in persons with the disease.""")
    contraindicated = PermissibleValue(
        text="contraindicated",
        description="The medical action should not be used because it may be harmful to persons with the disease.")

    _defn = EnumDefinition(
        name="MaxoaRelationEnum",
        description="The relations in docs/_static/relations.csv of maxo-annotations.",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "lack of observed response",
            PermissibleValue(
                text="lack of observed response",
                description="""The medical action was applied to persons with the disease without a positive or negative response being observed."""))

class MaxoaEvidenceEnum(EnumDefinitionImpl):
    """
    Evidence codes used in the treatment annotations.
    """
    PCS = PermissibleValue(
        text="PCS",
        description="Published clinical study.")
    TAS = PermissibleValue(
        text="TAS",
        description="Traceable author statement, e.g. in a review that refers to the original publication.")

    _defn = EnumDefinition(
        name="MaxoaEvidenceEnum",
        description="Evidence codes used in the treatment annotations.",
    )

class DiagnosticPredicateEnum(EnumDefinitionImpl):
    """
    Ways a feature can be observed through a medical action.
    """
    is_observable_through = PermissibleValue(
        text="is_observable_through",
        description="The feature can be observed through the medical action.")
    is_prenatally_observable_through = PermissibleValue(
        text="is_prenatally_observable_through",
        description="The feature can be observed through the medical action before birth.")

    _defn = EnumDefinition(
        name="DiagnosticPredicateEnum",
        description="Ways a feature can be observed through a medical action.",
    )

# Slots
class slots:
    pass

slots.phenotypeAnnotation__database_id = Slot(uri=P2GX.database_id, name="phenotypeAnnotation__database_id", curie=P2GX.curie('database_id'),
                   model_uri=P2GX.phenotypeAnnotation__database_id, domain=None, range=Union[str, RareDiseaseId])

slots.phenotypeAnnotation__disease_name = Slot(uri=P2GX.disease_name, name="phenotypeAnnotation__disease_name", curie=P2GX.curie('disease_name'),
                   model_uri=P2GX.phenotypeAnnotation__disease_name, domain=None, range=Union[str, Label])

slots.phenotypeAnnotation__qualifier = Slot(uri=P2GX.qualifier, name="phenotypeAnnotation__qualifier", curie=P2GX.curie('qualifier'),
                   model_uri=P2GX.phenotypeAnnotation__qualifier, domain=None, range=Optional[Union[str, "QualifierEnum"]])

slots.phenotypeAnnotation__hpo_id = Slot(uri=P2GX.hpo_id, name="phenotypeAnnotation__hpo_id", curie=P2GX.curie('hpo_id'),
                   model_uri=P2GX.phenotypeAnnotation__hpo_id, domain=None, range=Union[str, HpoId])

slots.phenotypeAnnotation__reference = Slot(uri=P2GX.reference, name="phenotypeAnnotation__reference", curie=P2GX.curie('reference'),
                   model_uri=P2GX.phenotypeAnnotation__reference, domain=None, range=Union[Union[str, AnnotationReference], list[Union[str, AnnotationReference]]])

slots.phenotypeAnnotation__evidence = Slot(uri=P2GX.evidence, name="phenotypeAnnotation__evidence", curie=P2GX.curie('evidence'),
                   model_uri=P2GX.phenotypeAnnotation__evidence, domain=None, range=Union[str, "HpoaEvidenceEnum"])

slots.phenotypeAnnotation__onset = Slot(uri=P2GX.onset, name="phenotypeAnnotation__onset", curie=P2GX.curie('onset'),
                   model_uri=P2GX.phenotypeAnnotation__onset, domain=None, range=Optional[Union[str, HpoId]])

slots.phenotypeAnnotation__frequency = Slot(uri=P2GX.frequency, name="phenotypeAnnotation__frequency", curie=P2GX.curie('frequency'),
                   model_uri=P2GX.phenotypeAnnotation__frequency, domain=None, range=Optional[Union[str, PhenotypeFrequency]])

slots.phenotypeAnnotation__sex = Slot(uri=P2GX.sex, name="phenotypeAnnotation__sex", curie=P2GX.curie('sex'),
                   model_uri=P2GX.phenotypeAnnotation__sex, domain=None, range=Optional[Union[str, "AnnotationSexEnum"]])

slots.phenotypeAnnotation__modifier = Slot(uri=P2GX.modifier, name="phenotypeAnnotation__modifier", curie=P2GX.curie('modifier'),
                   model_uri=P2GX.phenotypeAnnotation__modifier, domain=None, range=Optional[Union[Union[str, HpoId], list[Union[str, HpoId]]]])

slots.phenotypeAnnotation__aspect = Slot(uri=P2GX.aspect, name="phenotypeAnnotation__aspect", curie=P2GX.curie('aspect'),
                   model_uri=P2GX.phenotypeAnnotation__aspect, domain=None, range=Union[str, "AspectEnum"])

slots.phenotypeAnnotation__biocuration = Slot(uri=P2GX.biocuration, name="phenotypeAnnotation__biocuration", curie=P2GX.curie('biocuration'),
                   model_uri=P2GX.phenotypeAnnotation__biocuration, domain=None, range=Union[Union[str, BiocurationEntry], list[Union[str, BiocurationEntry]]])

slots.phenotypeFileHeader__description = Slot(uri=P2GX.description, name="phenotypeFileHeader__description", curie=P2GX.curie('description'),
                   model_uri=P2GX.phenotypeFileHeader__description, domain=None, range=Union[str, Label])

slots.phenotypeFileHeader__version = Slot(uri=P2GX.version, name="phenotypeFileHeader__version", curie=P2GX.curie('version'),
                   model_uri=P2GX.phenotypeFileHeader__version, domain=None, range=Union[str, IsoDate])

slots.phenotypeFileHeader__tracker = Slot(uri=P2GX.tracker, name="phenotypeFileHeader__tracker", curie=P2GX.curie('tracker'),
                   model_uri=P2GX.phenotypeFileHeader__tracker, domain=None, range=str,
                   pattern=re.compile(r'^https?://\S+$'))

slots.phenotypeFileHeader__hpo_version = Slot(uri=P2GX.hpo_version, name="phenotypeFileHeader__hpo_version", curie=P2GX.curie('hpo_version'),
                   model_uri=P2GX.phenotypeFileHeader__hpo_version, domain=None, range=str,
                   pattern=re.compile(r'^http://purl\.obolibrary\.org/obo/hp/releases/\d{4}-\d{2}-\d{2}/hp\.(json|owl|obo)$'))

slots.geneToPhenotypeAssociation__ncbi_gene_id = Slot(uri=P2GX.ncbi_gene_id, name="geneToPhenotypeAssociation__ncbi_gene_id", curie=P2GX.curie('ncbi_gene_id'),
                   model_uri=P2GX.geneToPhenotypeAssociation__ncbi_gene_id, domain=None, range=Union[str, NcbiGeneNumber])

slots.geneToPhenotypeAssociation__gene_symbol = Slot(uri=P2GX.gene_symbol, name="geneToPhenotypeAssociation__gene_symbol", curie=P2GX.curie('gene_symbol'),
                   model_uri=P2GX.geneToPhenotypeAssociation__gene_symbol, domain=None, range=Union[str, GeneSymbol])

slots.geneToPhenotypeAssociation__hpo_id = Slot(uri=P2GX.hpo_id, name="geneToPhenotypeAssociation__hpo_id", curie=P2GX.curie('hpo_id'),
                   model_uri=P2GX.geneToPhenotypeAssociation__hpo_id, domain=None, range=Union[str, HpoId])

slots.geneToPhenotypeAssociation__hpo_name = Slot(uri=P2GX.hpo_name, name="geneToPhenotypeAssociation__hpo_name", curie=P2GX.curie('hpo_name'),
                   model_uri=P2GX.geneToPhenotypeAssociation__hpo_name, domain=None, range=Union[str, Label])

slots.geneToPhenotypeAssociation__frequency = Slot(uri=P2GX.frequency, name="geneToPhenotypeAssociation__frequency", curie=P2GX.curie('frequency'),
                   model_uri=P2GX.geneToPhenotypeAssociation__frequency, domain=None, range=Union[str, GeneToPhenotypeFrequency])

slots.geneToPhenotypeAssociation__disease_id = Slot(uri=P2GX.disease_id, name="geneToPhenotypeAssociation__disease_id", curie=P2GX.curie('disease_id'),
                   model_uri=P2GX.geneToPhenotypeAssociation__disease_id, domain=None, range=Union[str, RareDiseaseId])

slots.phenotypeToGeneAssociation__hpo_id = Slot(uri=P2GX.hpo_id, name="phenotypeToGeneAssociation__hpo_id", curie=P2GX.curie('hpo_id'),
                   model_uri=P2GX.phenotypeToGeneAssociation__hpo_id, domain=None, range=Union[str, HpoId])

slots.phenotypeToGeneAssociation__hpo_name = Slot(uri=P2GX.hpo_name, name="phenotypeToGeneAssociation__hpo_name", curie=P2GX.curie('hpo_name'),
                   model_uri=P2GX.phenotypeToGeneAssociation__hpo_name, domain=None, range=Union[str, Label])

slots.phenotypeToGeneAssociation__ncbi_gene_id = Slot(uri=P2GX.ncbi_gene_id, name="phenotypeToGeneAssociation__ncbi_gene_id", curie=P2GX.curie('ncbi_gene_id'),
                   model_uri=P2GX.phenotypeToGeneAssociation__ncbi_gene_id, domain=None, range=Union[str, NcbiGeneNumber])

slots.phenotypeToGeneAssociation__gene_symbol = Slot(uri=P2GX.gene_symbol, name="phenotypeToGeneAssociation__gene_symbol", curie=P2GX.curie('gene_symbol'),
                   model_uri=P2GX.phenotypeToGeneAssociation__gene_symbol, domain=None, range=Union[str, GeneSymbol])

slots.phenotypeToGeneAssociation__disease_id = Slot(uri=P2GX.disease_id, name="phenotypeToGeneAssociation__disease_id", curie=P2GX.curie('disease_id'),
                   model_uri=P2GX.phenotypeToGeneAssociation__disease_id, domain=None, range=Union[str, RareDiseaseId])

slots.geneToDiseaseAssociation__ncbi_gene_id = Slot(uri=P2GX.ncbi_gene_id, name="geneToDiseaseAssociation__ncbi_gene_id", curie=P2GX.curie('ncbi_gene_id'),
                   model_uri=P2GX.geneToDiseaseAssociation__ncbi_gene_id, domain=None, range=Union[str, NcbiGeneCurie])

slots.geneToDiseaseAssociation__gene_symbol = Slot(uri=P2GX.gene_symbol, name="geneToDiseaseAssociation__gene_symbol", curie=P2GX.curie('gene_symbol'),
                   model_uri=P2GX.geneToDiseaseAssociation__gene_symbol, domain=None, range=Union[str, GeneSymbol])

slots.geneToDiseaseAssociation__association_type = Slot(uri=P2GX.association_type, name="geneToDiseaseAssociation__association_type", curie=P2GX.curie('association_type'),
                   model_uri=P2GX.geneToDiseaseAssociation__association_type, domain=None, range=Union[str, "GeneDiseaseAssociationTypeEnum"])

slots.geneToDiseaseAssociation__disease_id = Slot(uri=P2GX.disease_id, name="geneToDiseaseAssociation__disease_id", curie=P2GX.curie('disease_id'),
                   model_uri=P2GX.geneToDiseaseAssociation__disease_id, domain=None, range=Union[str, RareDiseaseId])

slots.geneToDiseaseAssociation__source = Slot(uri=P2GX.source, name="geneToDiseaseAssociation__source", curie=P2GX.curie('source'),
                   model_uri=P2GX.geneToDiseaseAssociation__source, domain=None, range=str,
                   pattern=re.compile(r'^(https?|ftp)://\S+$'))

slots.treatmentAnnotation__disease_id = Slot(uri=P2GX.disease_id, name="treatmentAnnotation__disease_id", curie=P2GX.curie('disease_id'),
                   model_uri=P2GX.treatmentAnnotation__disease_id, domain=None, range=Union[str, MondoId])

slots.treatmentAnnotation__disease_name = Slot(uri=P2GX.disease_name, name="treatmentAnnotation__disease_name", curie=P2GX.curie('disease_name'),
                   model_uri=P2GX.treatmentAnnotation__disease_name, domain=None, range=Union[str, Label])

slots.treatmentAnnotation__source_id = Slot(uri=P2GX.source_id, name="treatmentAnnotation__source_id", curie=P2GX.curie('source_id'),
                   model_uri=P2GX.treatmentAnnotation__source_id, domain=None, range=Union[str, MaxoaSource])

slots.treatmentAnnotation__maxo_id = Slot(uri=P2GX.maxo_id, name="treatmentAnnotation__maxo_id", curie=P2GX.curie('maxo_id'),
                   model_uri=P2GX.treatmentAnnotation__maxo_id, domain=None, range=Union[str, MaxoId])

slots.treatmentAnnotation__maxo_name = Slot(uri=P2GX.maxo_name, name="treatmentAnnotation__maxo_name", curie=P2GX.curie('maxo_name'),
                   model_uri=P2GX.treatmentAnnotation__maxo_name, domain=None, range=Union[str, Label])

slots.treatmentAnnotation__hpo_id = Slot(uri=P2GX.hpo_id, name="treatmentAnnotation__hpo_id", curie=P2GX.curie('hpo_id'),
                   model_uri=P2GX.treatmentAnnotation__hpo_id, domain=None, range=Union[str, MaxoaTarget])

slots.treatmentAnnotation__relation = Slot(uri=P2GX.relation, name="treatmentAnnotation__relation", curie=P2GX.curie('relation'),
                   model_uri=P2GX.treatmentAnnotation__relation, domain=None, range=Union[str, "MaxoaRelationEnum"])

slots.treatmentAnnotation__evidence = Slot(uri=P2GX.evidence, name="treatmentAnnotation__evidence", curie=P2GX.curie('evidence'),
                   model_uri=P2GX.treatmentAnnotation__evidence, domain=None, range=Union[str, "MaxoaEvidenceEnum"])

slots.treatmentAnnotation__extension_id = Slot(uri=P2GX.extension_id, name="treatmentAnnotation__extension_id", curie=P2GX.curie('extension_id'),
                   model_uri=P2GX.treatmentAnnotation__extension_id, domain=None, range=Optional[Union[str, ChebiId]])

slots.treatmentAnnotation__extension_name = Slot(uri=P2GX.extension_name, name="treatmentAnnotation__extension_name", curie=P2GX.curie('extension_name'),
                   model_uri=P2GX.treatmentAnnotation__extension_name, domain=None, range=Optional[str])

slots.treatmentAnnotation__comment = Slot(uri=P2GX.comment, name="treatmentAnnotation__comment", curie=P2GX.curie('comment'),
                   model_uri=P2GX.treatmentAnnotation__comment, domain=None, range=Optional[str])

slots.treatmentAnnotation__other = Slot(uri=P2GX.other, name="treatmentAnnotation__other", curie=P2GX.curie('other'),
                   model_uri=P2GX.treatmentAnnotation__other, domain=None, range=Optional[str])

slots.treatmentAnnotation__author = Slot(uri=P2GX.author, name="treatmentAnnotation__author", curie=P2GX.curie('author'),
                   model_uri=P2GX.treatmentAnnotation__author, domain=None, range=Union[str, OrcidCurie])

slots.treatmentAnnotation__last_updated = Slot(uri=P2GX.last_updated, name="treatmentAnnotation__last_updated", curie=P2GX.curie('last_updated'),
                   model_uri=P2GX.treatmentAnnotation__last_updated, domain=None, range=Optional[Union[str, IsoDate]])

slots.treatmentAnnotation__created = Slot(uri=P2GX.created, name="treatmentAnnotation__created", curie=P2GX.curie('created'),
                   model_uri=P2GX.treatmentAnnotation__created, domain=None, range=Union[str, IsoDate])

slots.diagnosticAnnotation__hpo_id = Slot(uri=P2GX.hpo_id, name="diagnosticAnnotation__hpo_id", curie=P2GX.curie('hpo_id'),
                   model_uri=P2GX.diagnosticAnnotation__hpo_id, domain=None, range=Union[str, HpoId])

slots.diagnosticAnnotation__hpo_label = Slot(uri=P2GX.hpo_label, name="diagnosticAnnotation__hpo_label", curie=P2GX.curie('hpo_label'),
                   model_uri=P2GX.diagnosticAnnotation__hpo_label, domain=None, range=Union[str, Label])

slots.diagnosticAnnotation__predicate_id = Slot(uri=P2GX.predicate_id, name="diagnosticAnnotation__predicate_id", curie=P2GX.curie('predicate_id'),
                   model_uri=P2GX.diagnosticAnnotation__predicate_id, domain=None, range=Union[str, "DiagnosticPredicateEnum"])

slots.diagnosticAnnotation__maxo_id = Slot(uri=P2GX.maxo_id, name="diagnosticAnnotation__maxo_id", curie=P2GX.curie('maxo_id'),
                   model_uri=P2GX.diagnosticAnnotation__maxo_id, domain=None, range=Union[str, MaxoId])

slots.diagnosticAnnotation__maxo_label = Slot(uri=P2GX.maxo_label, name="diagnosticAnnotation__maxo_label", curie=P2GX.curie('maxo_label'),
                   model_uri=P2GX.diagnosticAnnotation__maxo_label, domain=None, range=Union[str, Label])

slots.diagnosticAnnotation__creator_id = Slot(uri=P2GX.creator_id, name="diagnosticAnnotation__creator_id", curie=P2GX.curie('creator_id'),
                   model_uri=P2GX.diagnosticAnnotation__creator_id, domain=None, range=Union[str, OrcidCurie])

slots.diagnosticFileHeader__description = Slot(uri=P2GX.description, name="diagnosticFileHeader__description", curie=P2GX.curie('description'),
                   model_uri=P2GX.diagnosticFileHeader__description, domain=None, range=Union[str, Label])

slots.diagnosticFileHeader__version = Slot(uri=P2GX.version, name="diagnosticFileHeader__version", curie=P2GX.curie('version'),
                   model_uri=P2GX.diagnosticFileHeader__version, domain=None, range=Union[str, IsoDate])
