from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.12.0"
version = "None"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'p2gx',
     'default_range': 'string',
     'description': 'All P2GX data asset schemas in one place, for documentation '
                    'and code generation. Each file type has its own schema file; '
                    'add new ones to the imports below.',
     'id': 'https://w3id.org/P2GX/p2gx-schemas/p2gx_schemas',
     'imports': ['hpoa_phenotype',
                 'hpoa_genes_to_phenotype',
                 'hpoa_phenotype_to_genes',
                 'hpoa_genes_to_disease',
                 'maxoa_treatment',
                 'maxoa_diagnostic'],
     'license': 'MIT',
     'name': 'p2gx_schemas',
     'prefixes': {'HP': {'prefix_prefix': 'HP',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/HP_'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'p2gx': {'prefix_prefix': 'p2gx',
                           'prefix_reference': 'https://w3id.org/P2GX/p2gx-schemas/'}},
     'source_file': 'src/p2gx_schemas/schema/p2gx_schemas.yaml',
     'title': 'P2GX schemas'} )

class QualifierEnum(str, Enum):
    """
    Negation of an annotation.
    """
    NOT = "NOT"
    """
    The disease is not characterised by the HPO term.
    """


class HpoaEvidenceEnum(str, Enum):
    """
    Evidence codes used by the HPO project.
    """
    IEA = "IEA"
    """
    Inferred from electronic annotation, by parsing the clinical features sections of OMIM.
    """
    PCS = "PCS"
    """
    Published clinical study, normally with a PubMed identifier.
    """
    TAS = "TAS"
    """
    Traceable author statement, e.g. a review or a disease entry in OMIM or Orphanet that points to the original publication.
    """


class AnnotationSexEnum(str, Enum):
    """
    Sexes an annotation can be limited to.
    """
    MALE = "MALE"
    """
    The annotation is limited to males.
    """
    FEMALE = "FEMALE"
    """
    The annotation is limited to females.
    """


class AspectEnum(str, Enum):
    """
    The HPO branch an annotation term is in.
    """
    P = "P"
    """
    Phenotypic abnormality.
    """
    I = "I"
    """
    Mode of inheritance.
    """
    C = "C"
    """
    Clinical course.
    """
    M = "M"
    """
    Clinical modifier.
    """
    H = "H"
    """
    Past medical history.
    """


class GeneDiseaseAssociationTypeEnum(str, Enum):
    """
    Kinds of association in genes_to_disease.txt. The HPO documentation lists the values without defining them.
    """
    MENDELIAN = "MENDELIAN"
    POLYGENIC = "POLYGENIC"
    UNKNOWN = "UNKNOWN"


class MaxoaRelationEnum(str, Enum):
    """
    The relations in docs/_static/relations.csv of maxo-annotations.
    """
    treats = "treats"
    """
    The medical action can be used to treat the phenotypic feature in persons with the disease.
    """
    prevents = "prevents"
    """
    The medical action can be used to prevent the phenotypic feature in persons with the disease.
    """
    investigates = "investigates"
    """
    The medical action can be used to investigate the phenotypic feature in persons with the disease.
    """
    contraindicated = "contraindicated"
    """
    The medical action should not be used because it may be harmful to persons with the disease.
    """
    lack_of_observed_response = "lack of observed response"
    """
    The medical action was applied to persons with the disease without a positive or negative response being observed.
    """


class MaxoaEvidenceEnum(str, Enum):
    """
    Evidence codes used in the treatment annotations.
    """
    PCS = "PCS"
    """
    Published clinical study.
    """
    TAS = "TAS"
    """
    Traceable author statement.
    """


class DiagnosticPredicateEnum(str, Enum):
    """
    Ways a feature can be observed through a medical action.
    """
    is_observable_through = "is_observable_through"
    """
    The feature can be observed through the medical action.
    """
    is_prenatally_observable_through = "is_prenatally_observable_through"
    """
    The feature can be observed through the medical action before birth.
    """



class PhenotypeAnnotation(ConfiguredBaseModel):
    """
    A phenotypic feature, mode of inheritance or course that is present, or explicitly absent, in persons with a disease.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_phenotype'})

    database_id: str = Field(default=..., description="""Disease the annotation is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation']} })
    disease_name: str = Field(default=..., description="""Name of the disease in its source database.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation', 'TreatmentAnnotation']} })
    qualifier: Optional[QualifierEnum] = Field(default=None, description="""NOT if the disease is not characterised by the HPO term. The HPO documentation plans to replace it by precise frequencies (e.g. 0/19).""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation']} })
    hpo_id: str = Field(default=..., description="""HPO term the disease is annotated with.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation']} })
    reference: list[str] = Field(default=..., description="""Sources of the annotation, separated by semicolons.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation']} })
    evidence: HpoaEvidenceEnum = Field(default=..., description="""Kind of evidence for the annotation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation', 'TreatmentAnnotation']} })
    onset: Optional[str] = Field(default=None, description="""Onset of the feature, a term below Onset (HP:0003674).""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation']} })
    frequency: Optional[str] = Field(default=None, description="""How often the feature occurs in persons with the disease.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation', 'GeneToPhenotypeAssociation']} })
    sex: Optional[AnnotationSexEnum] = Field(default=None, description="""Sex the annotation is limited to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation']} })
    modifier: Optional[list[str]] = Field(default=None, description="""Terms below Clinical modifier (HP:0012823), separated by semicolons.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation']} })
    aspect: AspectEnum = Field(default=..., description="""Branch of HPO that hpo_id is in.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation']} })
    biocuration: list[str] = Field(default=..., description="""Who made and revised the annotation, and when. The first entry is the creation, later entries are separated by semicolons.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation']} })


class PhenotypeFileHeader(ConfiguredBaseModel):
    """
    The \"#key: value\" lines at the top of phenotype.hpoa. A hyphen in a key is an underscore here (hpo-version is hpo_version).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_phenotype'})

    description: str = Field(default=..., description="""What the file contains, with the number of diseases per source.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeFileHeader', 'DiagnosticFileHeader']} })
    version: str = Field(default=..., description="""Release date of the file.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeFileHeader', 'DiagnosticFileHeader']} })
    tracker: str = Field(default=..., description="""Issue tracker for the annotations.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeFileHeader']} })
    hpo_version: str = Field(default=..., description="""Versioned PURL of the HPO release the file was built with.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeFileHeader']} })

    @field_validator('tracker')
    def pattern_tracker(cls, v):
        pattern=re.compile(r"^https?://\S+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid tracker format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid tracker format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('hpo_version')
    def pattern_hpo_version(cls, v):
        pattern=re.compile(r"^http://purl\.obolibrary\.org/obo/hp/releases/\d{4}-\d{2}-\d{2}/hp\.(json|owl|obo)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid hpo_version format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid hpo_version format: {v}"
            raise ValueError(err_msg)
        return v


class GeneToPhenotypeAssociation(ConfiguredBaseModel):
    """
    A gene, an HPO term, and the disease that links them.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_genes_to_phenotype'})

    ncbi_gene_id: str = Field(default=..., description="""NCBI Gene identifier, without a prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation']} })
    gene_symbol: str = Field(default=..., description="""Symbol of the gene.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation']} })
    hpo_id: str = Field(default=..., description="""HPO term the disease is annotated with.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation']} })
    hpo_name: str = Field(default=..., description="""Label of the HPO term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation', 'PhenotypeToGeneAssociation']} })
    frequency: str = Field(default=..., description="""How often the feature occurs in persons with the disease, or \"-\" if it is not known.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation', 'GeneToPhenotypeAssociation']} })
    disease_id: str = Field(default=..., description="""Disease that links the gene and the HPO term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation',
                       'TreatmentAnnotation']} })


class PhenotypeToGeneAssociation(ConfiguredBaseModel):
    """
    An HPO term, a gene, and the disease that links them.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_phenotype_to_genes'})

    hpo_id: str = Field(default=..., description="""HPO term the disease is annotated with, or an ancestor of it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation']} })
    hpo_name: str = Field(default=..., description="""Label of the HPO term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation', 'PhenotypeToGeneAssociation']} })
    ncbi_gene_id: str = Field(default=..., description="""NCBI Gene identifier, without a prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation']} })
    gene_symbol: str = Field(default=..., description="""Symbol of the gene.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation']} })
    disease_id: str = Field(default=..., description="""Disease that links the HPO term and the gene.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation',
                       'TreatmentAnnotation']} })


class GeneToDiseaseAssociation(ConfiguredBaseModel):
    """
    An association between a gene and a disease.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_genes_to_disease'})

    ncbi_gene_id: str = Field(default=..., description="""NCBI Gene identifier, with a prefix (unlike genes_to_phenotype.txt and phenotype_to_genes.txt).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation']} })
    gene_symbol: str = Field(default=..., description="""Symbol of the gene.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation']} })
    association_type: GeneDiseaseAssociationTypeEnum = Field(default=..., description="""Kind of association.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToDiseaseAssociation']} })
    disease_id: str = Field(default=..., description="""Disease the gene is associated with.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation',
                       'TreatmentAnnotation']} })
    source: str = Field(default=..., description="""Address of the file the association was taken from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToDiseaseAssociation']} })

    @field_validator('source')
    def pattern_source(cls, v):
        pattern=re.compile(r"^(https?|ftp)://\S+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid source format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid source format: {v}"
            raise ValueError(err_msg)
        return v


class TreatmentAnnotation(ConfiguredBaseModel):
    """
    A medical action applied to a phenotypic feature in persons with a disease, with the publication it was taken from.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/maxoa_treatment'})

    disease_id: str = Field(default=..., description="""Mondo identifier of the disease.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation',
                       'TreatmentAnnotation']} })
    disease_name: str = Field(default=..., description="""Name of the disease.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation', 'TreatmentAnnotation']} })
    source_id: str = Field(default=..., description="""Publication the annotation was taken from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    maxo_id: str = Field(default=..., description="""MAxO term for the medical action.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation', 'DiagnosticAnnotation']} })
    maxo_name: str = Field(default=..., description="""Label of the MAxO term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    hpo_id: str = Field(default=..., description="""HPO term for the phenotypic feature.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation']} })
    relation: MaxoaRelationEnum = Field(default=..., description="""How the medical action relates to the phenotypic feature.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    evidence: MaxoaEvidenceEnum = Field(default=..., description="""Kind of evidence for the annotation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation', 'TreatmentAnnotation']} })
    extension_id: Optional[str] = Field(default=None, description="""ChEBI term that specialises the medical action, e.g. the drug.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    extension_name: Optional[str] = Field(default=None, description="""Label of the extension term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    comment: Optional[str] = Field(default=None, description="""Free text comment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    other: Optional[str] = Field(default=None, description="""Additional notes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    author: str = Field(default=..., description="""ORCID of the curator.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    last_updated: Optional[str] = Field(default=None, description="""Date of the last change.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })
    created: str = Field(default=..., description="""Date the annotation was created.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation']} })


class DiagnosticAnnotation(ConfiguredBaseModel):
    """
    A medical action through which a phenotypic feature can be observed.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/maxoa_diagnostic'})

    hpo_id: str = Field(default=..., description="""HPO term for the phenotypic feature.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation']} })
    hpo_label: str = Field(default=..., description="""Label of the HPO term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DiagnosticAnnotation']} })
    predicate_id: DiagnosticPredicateEnum = Field(default=..., description="""How the feature is observable through the medical action.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DiagnosticAnnotation']} })
    maxo_id: str = Field(default=..., description="""MAxO term for the medical action.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TreatmentAnnotation', 'DiagnosticAnnotation']} })
    maxo_label: str = Field(default=..., description="""Label of the MAxO term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DiagnosticAnnotation']} })
    creator_id: str = Field(default=..., description="""ORCID of the curator.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DiagnosticAnnotation']} })


class DiagnosticFileHeader(ConfiguredBaseModel):
    """
    The \"#key: value\" lines at the top of the file.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/maxoa_diagnostic'})

    description: str = Field(default=..., description="""What the file contains.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeFileHeader', 'DiagnosticFileHeader']} })
    version: str = Field(default=..., description="""Date of the file.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeFileHeader', 'DiagnosticFileHeader']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
PhenotypeAnnotation.model_rebuild()
PhenotypeFileHeader.model_rebuild()
GeneToPhenotypeAssociation.model_rebuild()
PhenotypeToGeneAssociation.model_rebuild()
GeneToDiseaseAssociation.model_rebuild()
TreatmentAnnotation.model_rebuild()
DiagnosticAnnotation.model_rebuild()
DiagnosticFileHeader.model_rebuild()
