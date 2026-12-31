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
    Persons with the disease do not have the feature.
    """


class HpoaEvidenceEnum(str, Enum):
    """
    Evidence codes used by the HPO project.
    """
    IEA = "IEA"
    """
    Inferred from electronic annotation: text mining of the clinical descriptions in OMIM, used until about 2018.
    """
    PCS = "PCS"
    """
    Published clinical study: curated from an article, normally with a PubMed identifier in `reference`.
    """
    TAS = "TAS"
    """
    Traceable author statement: taken from a review or a disease entry in OMIM or Orphanet that refers to the original publication.
    """


class AnnotationSexEnum(str, Enum):
    """
    Sexes an annotation can be limited to.
    """
    MALE = "MALE"
    """
    The row applies to males only.
    """
    FEMALE = "FEMALE"
    """
    The row applies to females only.
    """


class AspectEnum(str, Enum):
    """
    The HPO branch an annotation term is in.
    """
    P = "P"
    """
    Phenotypic abnormality, e.g. Seizure.
    """
    I = "I"
    """
    Mode of inheritance, e.g. Autosomal recessive inheritance.
    """
    C = "C"
    """
    Clinical course, e.g. the onset of the disease or its mortality.
    """
    M = "M"
    """
    Clinical modifier, e.g. Variable expressivity.
    """
    H = "H"
    """
    Past medical history, e.g. Maternal diabetes.
    """


class GeneDiseaseAssociationTypeEnum(str, Enum):
    """
    Kinds of association in genes_to_disease.txt. The HPO documentation lists the values without defining them. The descriptions here follow the code that writes the file.
    """
    MENDELIAN = "MENDELIAN"
    """
    An OMIM disease that NCBI links to the gene without calling the link a susceptibility.
    """
    POLYGENIC = "POLYGENIC"
    """
    An OMIM disease that NCBI links to the gene with the comment "susceptibility": variants raise the risk but do not cause the disease on their own.
    """
    UNKNOWN = "UNKNOWN"
    """
    An Orphanet disease. The kind of association is not taken over from Orphanet.
    """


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
    Traceable author statement, e.g. in a review that refers to the original publication.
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
    The main annotation file of the HPO project. Each row says that a phenotypic feature, a mode of inheritance or a clinical course is present, or explicitly absent, in persons with a disease, and gives the source for it. The three gene files are derived from this one.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'command': {'tag': 'command', 'value': 'hpoa'},
                         'download': {'tag': 'download',
                                      'value': 'https://github.com/obophenotype/human-phenotype-ontology/releases/latest/download/phenotype.hpoa'},
                         'file_name': {'tag': 'file_name', 'value': 'phenotype.hpoa'},
                         'file_type': {'tag': 'file_type', 'value': 'phenotype'},
                         'header_class': {'tag': 'header_class',
                                          'value': 'PhenotypeFileHeader'}},
         'comments': ['Filter out rows with `NOT` in `qualifier` and rows with a '
                      'frequency of 0, such as `0/19`, before you treat a row as "the '
                      'disease has this feature".',
                      'Not every row is a phenotypic feature. Keep only `aspect` `P` '
                      'for phenotype similarity; the other rows are inheritance, '
                      'clinical course, modifiers and past medical history.',
                      'A disease can have several rows for the same HPO term, one per '
                      'publication, each with its own frequency.',
                      'OMIM, Orphanet and DECIPHER entries for the same disease are '
                      'separate diseases here. The file has no mapping between them.',
                      'The HPO documentation asks you to contact OMIM before you reuse '
                      'rows with the evidence code `IEA` in other software products.'],
         'examples': [{'description': 'Rectovaginal fistula with onset in infancy, '
                                      'seen in the one female examined in '
                                      'PMID:19890111.',
                       'object': {'aspect': 'P',
                                  'biocuration': ['HPO:probinson[2013-03-12]',
                                                  'HPO:probinson[2020-11-01]'],
                                  'database_id': 'OMIM:612567',
                                  'disease_name': 'Inflammatory bowel disease 25, '
                                                  'early onset, autosomal recessive',
                                  'evidence': 'PCS',
                                  'frequency': '1/1',
                                  'hpo_id': 'HP:0000143',
                                  'onset': 'HP:0003593',
                                  'reference': ['PMID:19890111'],
                                  'sex': 'FEMALE'}}],
         'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_phenotype',
         'see_also': ['https://obophenotype.github.io/human-phenotype-ontology/annotations/phenotype_hpoa/',
                      'https://obophenotype.github.io/human-phenotype-ontology/annotations/creation/'],
         'title': 'Disease to phenotype annotations'})

    database_id: str = Field(default=..., description="""The disease the row is about, as an identifier of the database that defines it: OMIM, Orphanet (prefix `ORPHA`) or DECIPHER. The prefix also tells you who made the annotation. `OMIM` and `DECIPHER` rows are curated by the HPO team, `ORPHA` rows come from Orphanet.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'disease'}},
         'comments': ['The HPO documentation also mentions the prefixes `MIM` and '
                      '`MONDO`. They are not used in the released file.'],
         'domain_of': ['PhenotypeAnnotation'],
         'examples': [{'description': 'Marfan syndrome in OMIM',
                       'value': 'OMIM:154700'},
                      {'description': 'Woolly hair nevus in Orphanet',
                       'value': 'ORPHA:79414'},
                      {'description': '22q11 deletion syndrome in DECIPHER',
                       'value': 'DECIPHER:16'}]} })
    disease_name: str = Field(default=..., description="""The name of the disease in the database that `database_id` comes from. Use it for display and `database_id` for joins.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'disease'}},
         'comments': ['Some names end with a space, and a few identifiers occur with '
                      'more than one spelling of the name. Trim the name before you '
                      'compare it.'],
         'domain_of': ['PhenotypeAnnotation', 'TreatmentAnnotation'],
         'examples': [{'value': 'Marfan syndrome'},
                      {'value': '22q11 deletion syndrome (Velocardiofacial / DiGeorge '
                                'syndrome)'}]} })
    qualifier: Optional[QualifierEnum] = Field(default=None, description="""`NOT` if persons with the disease do not have the feature in `hpo_id`, otherwise empty. An empty cell means that the row is a normal, positive annotation.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'comments': ['Only Orphanet rows use `NOT`. The HPO team records absence as a '
                      'frequency of 0, for example `0/19`, because it keeps the size '
                      'of the cohort. To find all negative annotations, check both '
                      'columns.',
                      'The HPO project plans to replace this column by such '
                      'frequencies.'],
         'domain_of': ['PhenotypeAnnotation'],
         'examples': [{'description': 'The feature is not part of the disease',
                       'value': 'NOT'}],
         'see_also': ['https://obophenotype.github.io/human-phenotype-ontology/annotations/normal/']} })
    hpo_id: str = Field(default=..., description="""The HPO term that describes the feature, inheritance, course, modifier or history. The column `aspect` says which of these it is. The file has no term label, look it up in the HPO release named in the `hpo-version` line.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'comments': ['Rows give the most specific term that the source supports. A '
                      'disease annotated with a term also has all ancestors of the '
                      'term, unless the row is negated.'],
         'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation'],
         'examples': [{'description': 'Arachnodactyly', 'value': 'HP:0001166'},
                      {'description': 'Autosomal dominant inheritance',
                       'value': 'HP:0000006'},
                      {'description': 'Infantile onset, here the onset of the disease',
                       'value': 'HP:0003593'}]} })
    reference: list[str] = Field(default=..., description="""Where the information was taken from. Usually a publication (`PMID`), or the disease entry itself in OMIM, Orphanet or DECIPHER. A few rows cite a book or a web address. Several sources are separated by semicolons.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'comments': ['If `reference` is the same as `database_id`, the information '
                      'comes from the entry in the disease database and not from a '
                      'study.'],
         'domain_of': ['PhenotypeAnnotation'],
         'examples': [{'description': 'A publication', 'value': 'PMID:19890111'},
                      {'description': 'Two publications',
                       'value': 'PMID:21519361;PMID:19890111'},
                      {'description': 'The OMIM entry of the disease',
                       'value': 'OMIM:607155'},
                      {'description': 'A book', 'value': 'ISBN-10:0-19-262896-8'}]} })
    evidence: HpoaEvidenceEnum = Field(default=..., description="""What kind of source the annotation is based on: text mining (`IEA`), a statement in a database or review (`TAS`), or a published study (`PCS`). Use it to restrict an analysis to annotations from the literature.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'comments': ['All Orphanet rows are `TAS`.'],
         'domain_of': ['PhenotypeAnnotation', 'TreatmentAnnotation'],
         'examples': [{'description': 'From a published clinical study',
                       'value': 'PCS'}],
         'see_also': ['https://obophenotype.github.io/human-phenotype-ontology/annotations/creation/']} })
    onset: Optional[str] = Field(default=None, description="""The age at which the feature in `hpo_id` appears, as a term below Onset (HP:0003674). Empty if the onset is not known, which is the case for almost all rows.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'comments': ['This is the onset of the feature. The onset of the disease as a '
                      'whole is a row of its own, with the onset term in `hpo_id` and '
                      '`aspect` `C`.',
                      'The schema checks that the value is an HPO identifier, not that '
                      'it is an onset term.'],
         'domain_of': ['PhenotypeAnnotation'],
         'examples': [{'description': 'Congenital onset', 'value': 'HP:0003577'},
                      {'description': 'Infantile onset', 'value': 'HP:0003593'},
                      {'description': 'Childhood onset', 'value': 'HP:0011463'}]} })
    frequency: Optional[str] = Field(default=None, description="""How many of the persons with the disease have the feature. There are three notations: a count of affected and examined persons (`7/13`), an HPO frequency term that stands for a range, or a percentage. An empty cell means that the frequency is not known.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'comments': ['Counts come from the study in `reference`. In `7/13`, 7 of 13 '
                      'examined persons had the feature, and it was ruled out in the '
                      'other 6. To combine studies, add up the numerators and the '
                      'denominators.',
                      'Orphanet rows always use frequency terms.',
                      'The HPO project is phasing out percentages, so do not write new '
                      'ones.'],
         'domain_of': ['PhenotypeAnnotation', 'GeneToPhenotypeAssociation'],
         'examples': [{'description': '7 of 13 examined persons', 'value': '7/13'},
                      {'description': 'Looked for in 19 persons and found in none',
                       'value': '0/19'},
                      {'description': 'Frequent, 30 to 79% of persons',
                       'value': 'HP:0040282'},
                      {'description': '25% of persons, without the size of the cohort',
                       'value': '25%'}],
         'see_also': ['https://obophenotype.github.io/human-phenotype-ontology/annotations/frequency/']} })
    sex: Optional[AnnotationSexEnum] = Field(default=None, description="""Filled if the row applies to one sex only, for example because the feature affects an organ of that sex. It is the phenotypic sex, not the chromosomal sex. Empty means that the row is not limited to a sex.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'domain_of': ['PhenotypeAnnotation'],
         'examples': [{'description': 'A rectovaginal fistula in females',
                       'value': 'FEMALE'}]} })
    modifier: Optional[list[str]] = Field(default=None, description="""Terms that describe the feature further, such as its severity, laterality or triggers. They are terms below Clinical modifier (HP:0012823), separated by semicolons.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'comments': ['The schema checks that the values are HPO identifiers, not that '
                      'they are modifiers.'],
         'domain_of': ['PhenotypeAnnotation'],
         'examples': [{'description': 'Mild', 'value': 'HP:0012825'},
                      {'description': 'Severe', 'value': 'HP:0012828'},
                      {'description': 'Recurrent, and triggered by cold',
                       'value': 'HP:0031796;HP:0025206'}]} })
    aspect: AspectEnum = Field(default=..., description="""The branch of HPO that the term in `hpo_id` belongs to, as one letter. Most analyses use only `P`, the phenotypic abnormalities.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'domain_of': ['PhenotypeAnnotation'],
         'examples': [{'description': 'A phenotypic abnormality', 'value': 'P'}]} })
    biocuration: list[str] = Field(default=..., description="""Who made the annotation and when, followed by later revisions. Each entry is a curator and a date in square brackets, entries are separated by semicolons. The first entry is the creation of the annotation.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'comments': ['Curators are given by ORCID in newer rows and by a short name '
                      'after `HPO:` in older ones, so the same person can occur in '
                      'both forms.',
                      'Orphanet rows all have the entry `ORPHA:orphadata` with the '
                      'release date, not the date of the annotation.',
                      'Entries are not always in order of time. Sort them if you need '
                      'the latest date.'],
         'domain_of': ['PhenotypeAnnotation'],
         'examples': [{'description': 'Created on 21 June 2021 and not revised',
                       'value': 'HPO:probinson[2021-06-21]'},
                      {'description': 'Created in 2013 and revised in 2020',
                       'value': 'HPO:probinson[2013-03-12];HPO:probinson[2020-11-01]'},
                      {'description': 'A curator given by ORCID',
                       'value': 'ORCID:0000-0002-0736-9199[2026-01-13]'}]} })


class PhenotypeFileHeader(ConfiguredBaseModel):
    """
    The \"#key: value\" lines at the top of phenotype.hpoa. A hyphen in a key is an underscore here (hpo-version is hpo_version).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_phenotype',
         'title': 'Lines at the top of phenotype.hpoa'})

    description: str = Field(default=..., description="""What the file contains, with the number of diseases per database.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['PhenotypeFileHeader', 'DiagnosticFileHeader'],
         'examples': [{'value': '"HPO annotations for rare diseases [8495: OMIM; 47: '
                                'DECIPHER; 4357 ORPHANET]"'}]} })
    version: str = Field(default=..., description="""Release date of the file. Cite it when you publish results.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['PhenotypeFileHeader', 'DiagnosticFileHeader'],
         'examples': [{'value': '2026-12-09'}]} })
    tracker: str = Field(default=..., description="""Where to report errors in the annotations.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['PhenotypeFileHeader'],
         'examples': [{'value': 'https://github.com/obophenotype/human-phenotype-ontology/issues'}]} })
    hpo_version: str = Field(default=..., description="""Address of the HPO release the file was built with. Use this release to look up labels and ancestors, so that all terms are found.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['PhenotypeFileHeader'],
         'examples': [{'value': 'http://purl.obolibrary.org/obo/hp/releases/2026-12-09/hp.json'}]} })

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
    For each gene, the HPO terms of the diseases it is associated with. A row joins genes_to_disease.txt and phenotype.hpoa: the gene is linked to the disease, and the disease is annotated with the term. It lists the annotated terms only, not their ancestors.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'command': {'tag': 'command', 'value': 'hpoa'},
                         'download': {'tag': 'download',
                                      'value': 'https://github.com/obophenotype/human-phenotype-ontology/releases/latest/download/genes_to_phenotype.txt'},
                         'file_name': {'tag': 'file_name',
                                       'value': 'genes_to_phenotype.txt'},
                         'file_type': {'tag': 'file_type',
                                       'value': 'genes-to-phenotype'}},
         'comments': ['The link between gene and phenotype always goes through a '
                      'disease. A row does not say that a study observed the feature '
                      'in carriers of a variant in the gene.',
                      'Negative annotations are included without a mark. If the '
                      'disease has the term with `NOT` in phenotype.hpoa, the row is '
                      'still here, with `-` as its frequency. Join with phenotype.hpoa '
                      'on `disease_id` and `hpo_id` to remove these rows.',
                      'Diseases from OMIM and Orphanet only. DECIPHER diseases are '
                      'left out.',
                      'The file includes terms for inheritance, clinical course, '
                      'modifiers and past medical history, not only phenotypic '
                      'abnormalities.'],
         'examples': [{'description': 'All 15 examined persons with the disease '
                                      'OMIM:613287, which is caused by AARS1, had '
                                      'distal muscle weakness.',
                       'object': {'disease_id': 'OMIM:613287',
                                  'frequency': '15/15',
                                  'gene_symbol': 'AARS1',
                                  'hpo_id': 'HP:0002460',
                                  'hpo_name': 'Distal muscle weakness',
                                  'ncbi_gene_id': '16'}}],
         'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_genes_to_phenotype',
         'see_also': ['https://obophenotype.github.io/human-phenotype-ontology/annotations/genes_to_phenotype/'],
         'title': 'Genes and the phenotypes of their diseases'})

    ncbi_gene_id: str = Field(default=..., description="""The gene, as an NCBI Gene identifier without a prefix. It is the stable key for the gene.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'gene'}},
         'comments': ['genes_to_disease.txt writes the same identifier with a prefix, '
                      'as `NCBIGene:16`. Add or remove the prefix before you join the '
                      'two files.'],
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation'],
         'examples': [{'description': 'AARS1', 'value': '16'}]} })
    gene_symbol: str = Field(default=..., description="""The symbol of the gene, for display. It is `-` if no symbol was found for the identifier.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'gene'}},
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation'],
         'examples': [{'value': 'AARS1'},
                      {'description': 'No symbol found, use `ncbi_gene_id`',
                       'value': '-'}]} })
    hpo_id: str = Field(default=..., description="""An HPO term that the disease in `disease_id` is annotated with. Ancestors of the term are not listed, they are in phenotype_to_genes.txt.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation'],
         'examples': [{'description': 'Distal muscle weakness', 'value': 'HP:0002460'}]} })
    hpo_name: str = Field(default=..., description="""The label of the HPO term in `hpo_id`.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'domain_of': ['GeneToPhenotypeAssociation', 'PhenotypeToGeneAssociation'],
         'examples': [{'value': 'Distal muscle weakness'}]} })
    frequency: str = Field(default=..., description="""How many of the persons with the disease have the feature, taken from `frequency` in phenotype.hpoa. It is `-` if that cell is empty. It is the frequency in persons with the disease, not in carriers of a variant in the gene.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'comments': ['If phenotype.hpoa has several rows for the disease and the '
                      'term, this is the value of one of them. The counts are not '
                      'added up. Use phenotype.hpoa if you need the frequency over all '
                      'studies.'],
         'domain_of': ['PhenotypeAnnotation', 'GeneToPhenotypeAssociation'],
         'examples': [{'description': 'All 15 examined persons', 'value': '15/15'},
                      {'description': 'Occasional, 5 to 29% of persons',
                       'value': 'HP:0040283'},
                      {'description': 'Not known, or the annotation is negated',
                       'value': '-'}],
         'see_also': ['https://obophenotype.github.io/human-phenotype-ontology/annotations/frequency/']} })
    disease_id: str = Field(default=..., description="""The disease that links the gene and the HPO term. The same gene and term have one row for each disease that links them.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'disease'}},
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation',
                       'TreatmentAnnotation'],
         'examples': [{'description': 'A disease in OMIM', 'value': 'OMIM:613287'},
                      {'description': 'A disease in Orphanet', 'value': 'ORPHA:33364'}]} })


class PhenotypeToGeneAssociation(ConfiguredBaseModel):
    """
    For each HPO term, all genes linked to the term or to any term below it. Use it to get the genes for a broad term such as Abnormality of the cardiovascular system without reading the ontology. It is the opposite view of genes_to_phenotype.txt, with the ancestors added.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'command': {'tag': 'command', 'value': 'hpoa'},
                         'download': {'tag': 'download',
                                      'value': 'https://github.com/obophenotype/human-phenotype-ontology/releases/latest/download/phenotype_to_genes.txt'},
                         'file_name': {'tag': 'file_name',
                                       'value': 'phenotype_to_genes.txt'},
                         'file_type': {'tag': 'file_type',
                                       'value': 'phenotype-to-genes'}},
         'comments': ['The genes of a term are complete, the diseases are not. For a '
                      'term with annotated terms below it, a gene is listed with the '
                      'diseases of only one of those terms. For the diseases of a '
                      'gene, use genes_to_phenotype.txt or genes_to_disease.txt.',
                      'Negative annotations are included without a mark, as in '
                      'genes_to_phenotype.txt.',
                      'The HPO documentation says that the file only has terms below '
                      'Phenotypic abnormality (HP:0000118). The released file also has '
                      'inheritance, clinical course, modifiers, past medical history '
                      'and the root term All (HP:0000001).',
                      'Do not count rows to compare terms. Broad terms contain the '
                      'genes of all terms below them.',
                      'Diseases from OMIM and Orphanet only. DECIPHER diseases are '
                      'left out, and so are genes without a symbol.'],
         'examples': [{'description': 'SNX27 is linked to Abnormal hair whorl through '
                                      'the disease OMIM:621591.',
                       'object': {'disease_id': 'OMIM:621591',
                                  'gene_symbol': 'SNX27',
                                  'hpo_id': 'HP:0010721',
                                  'hpo_name': 'Abnormal hair whorl',
                                  'ncbi_gene_id': '81609'}}],
         'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_phenotype_to_genes',
         'see_also': ['https://obophenotype.github.io/human-phenotype-ontology/annotations/phenotype_to_genes/'],
         'title': 'Phenotypes and the genes of their diseases'})

    hpo_id: str = Field(default=..., description="""An HPO term. The disease in `disease_id` is annotated with this term or with a term below it. The file does not say which of the two it is, check genes_to_phenotype.txt for the annotated term.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation'],
         'examples': [{'description': 'Abnormal hair whorl', 'value': 'HP:0010721'},
                      {'description': 'Phenotypic abnormality, with the genes of all '
                                      'terms below it',
                       'value': 'HP:0000118'}]} })
    hpo_name: str = Field(default=..., description="""The label of the HPO term in `hpo_id`.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'domain_of': ['GeneToPhenotypeAssociation', 'PhenotypeToGeneAssociation'],
         'examples': [{'value': 'Abnormal hair whorl'}]} })
    ncbi_gene_id: str = Field(default=..., description="""The gene, as an NCBI Gene identifier without a prefix. It is the stable key for the gene.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'gene'}},
         'comments': ['genes_to_disease.txt writes the same identifier with a prefix, '
                      'as `NCBIGene:81609`. Add or remove the prefix before you join '
                      'the two files.'],
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation'],
         'examples': [{'description': 'SNX27', 'value': '81609'}]} })
    gene_symbol: str = Field(default=..., description="""The symbol of the gene, for display.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'gene'}},
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation'],
         'examples': [{'value': 'SNX27'}]} })
    disease_id: str = Field(default=..., description="""A disease that links the gene and the HPO term. For broad terms this is not the full list of diseases, see the notes on the file.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'disease'}},
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation',
                       'TreatmentAnnotation'],
         'examples': [{'description': 'A disease in OMIM', 'value': 'OMIM:621591'},
                      {'description': 'A disease in Orphanet',
                       'value': 'ORPHA:506358'}]} })


class GeneToDiseaseAssociation(ConfiguredBaseModel):
    """
    The gene and disease pairs that the HPO project uses to connect genes with phenotypes. They are taken from NCBI for OMIM diseases and from Orphanet for Orphanet diseases, and are not curated by the HPO team.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'command': {'tag': 'command', 'value': 'hpoa'},
                         'download': {'tag': 'download',
                                      'value': 'https://github.com/obophenotype/human-phenotype-ontology/releases/latest/download/genes_to_disease.txt'},
                         'file_name': {'tag': 'file_name',
                                       'value': 'genes_to_disease.txt'},
                         'file_type': {'tag': 'file_type',
                                       'value': 'genes-to-disease'}},
         'comments': ['The same disease can be in the file twice, once with its OMIM '
                      'and once with its Orphanet identifier.',
                      'A disease can be listed here without phenotype annotations. '
                      'Such pairs do not occur in genes_to_phenotype.txt.'],
         'examples': [{'description': 'CARD9 is associated with the disease '
                                      'OMIM:212050.',
                       'object': {'association_type': 'MENDELIAN',
                                  'disease_id': 'OMIM:212050',
                                  'gene_symbol': 'CARD9',
                                  'ncbi_gene_id': 'NCBIGene:64170',
                                  'source': 'ftp://ftp.ncbi.nlm.nih.gov/gene/DATA/mim2gene_medgen'}}],
         'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/hpoa_genes_to_disease',
         'see_also': ['https://obophenotype.github.io/human-phenotype-ontology/annotations/genes_to_disease/'],
         'title': 'Genes and their diseases'})

    ncbi_gene_id: str = Field(default=..., description="""The gene, as an NCBI Gene identifier with the prefix `NCBIGene`. It is the stable key for the gene.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'gene'}},
         'comments': ['genes_to_phenotype.txt and phenotype_to_genes.txt write the '
                      'same identifier without the prefix, as `64170`. Add or remove '
                      'the prefix before you join the files.'],
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation'],
         'examples': [{'description': 'CARD9', 'value': 'NCBIGene:64170'}]} })
    gene_symbol: str = Field(default=..., description="""The symbol of the gene, for display. It is `-` if no symbol was found for the identifier.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'gene'}},
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation'],
         'examples': [{'value': 'CARD9'},
                      {'description': 'No symbol found, use `ncbi_gene_id`',
                       'value': '-'}]} })
    association_type: GeneDiseaseAssociationTypeEnum = Field(default=..., description="""Whether the gene causes the disease or contributes to the risk for it, as far as the source says so.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'comments': ['The value follows from the source. It is `MENDELIAN` or '
                      '`POLYGENIC` for OMIM diseases and always `UNKNOWN` for Orphanet '
                      'diseases, so a filter on `MENDELIAN` removes all Orphanet '
                      'rows.'],
         'domain_of': ['GeneToDiseaseAssociation'],
         'examples': [{'description': 'CARD9 and OMIM:212050', 'value': 'MENDELIAN'}],
         'see_also': ['https://github.com/monarch-initiative/phenol/blob/master/phenol-annotations/src/main/java/org/monarchinitiative/phenol/annotations/assoc/Mim2GeneMedgenLoader.java']} })
    disease_id: str = Field(default=..., description="""The disease, as an OMIM or Orphanet identifier. It is the same identifier as `database_id` in phenotype.hpoa.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'disease'}},
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation',
                       'TreatmentAnnotation'],
         'examples': [{'description': 'A disease in OMIM', 'value': 'OMIM:212050'},
                      {'description': 'Woolly hair nevus in Orphanet',
                       'value': 'ORPHA:79414'}]} })
    source: str = Field(default=..., description="""Address of the file the pair was taken from: `mim2gene_medgen` of NCBI for OMIM diseases, `en_product6.xml` of Orphanet for Orphanet diseases.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['GeneToDiseaseAssociation'],
         'examples': [{'description': 'OMIM diseases',
                       'value': 'ftp://ftp.ncbi.nlm.nih.gov/gene/DATA/mim2gene_medgen'},
                      {'description': 'Orphanet diseases',
                       'value': 'http://www.orphadata.org/data/xml/en_product6.xml'}]} })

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
    Medical actions for persons with a rare disease, such as drugs, surgery, diets or things to avoid. Each row links an action to a phenotypic feature in a disease, says whether the action treats or prevents it or should be avoided, and cites the publication.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'command': {'tag': 'command', 'value': 'maxoa'},
                         'download': {'tag': 'download',
                                      'value': 'https://github.com/monarch-initiative/MAxO/releases/latest/download/maxo-annotations.tsv'},
                         'file_name': {'tag': 'file_name',
                                       'value': 'maxo-annotations.tsv'},
                         'file_type': {'tag': 'file_type', 'value': 'treatment'}},
         'comments': ['This is a record of the literature, not a treatment guideline. '
                      'A row can be based on a case report or a small number of '
                      'persons.',
                      'Read `relation` before you use a row. Some rows say that an '
                      'action is contraindicated or had no observed effect.',
                      'Diseases are Mondo identifiers, the HPOA files use OMIM, '
                      'Orphanet and DECIPHER. You need the Mondo mappings to join '
                      'them.',
                      'The released file has rows that do not follow this schema, for '
                      'example dates like `7/20/24` and `unknown` in `relation`. Run '
                      'the validator to list them.'],
         'examples': [{'description': 'Sodium channel inhibitors, here lamotrigine, '
                                      'are contraindicated for myoclonic seizures in '
                                      'Dravet syndrome.',
                       'object': {'author': 'ORCID:0000-0002-1735-8178',
                                  'comment': 'Seizures can worsen on withdrawing '
                                             'lamotrigine.',
                                  'created': '2023-07-12',
                                  'disease_id': 'MONDO:0100079',
                                  'disease_name': 'Epileptic Encephalopathy, Early '
                                                  'Infantile, 6 (dravet Syndrome)',
                                  'evidence': 'TAS',
                                  'extension_id': 'CHEBI:6367',
                                  'extension_name': 'lamotrigine',
                                  'hpo_id': 'HP:0032794',
                                  'last_updated': '2023-07-12',
                                  'maxo_id': 'MAXO:0000208',
                                  'maxo_name': 'sodium channel inhibitor therapy',
                                  'relation': 'contraindicated',
                                  'source_id': 'PMID:9596203'}}],
         'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/maxoa_treatment',
         'see_also': ['https://monarch-initiative.github.io/maxo-annotations/guidelines.html',
                      'https://monarch-initiative.github.io/maxo-annotations/structure.html'],
         'title': 'Treatments for the phenotypes of a disease'})

    disease_id: str = Field(default=..., description="""The disease of the persons who receive the medical action, as a Mondo identifier. It can be a single disease or a group, such as all subtypes of Bardet-Biedl syndrome.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'disease'}},
         'domain_of': ['GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'GeneToDiseaseAssociation',
                       'TreatmentAnnotation'],
         'examples': [{'description': 'Wilson disease', 'value': 'MONDO:0010200'}]} })
    disease_name: str = Field(default=..., description="""The name of the disease, for display. Use `disease_id` for joins.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'disease'}},
         'comments': ['Names are not always the Mondo label, and their capitalisation '
                      'differs between rows.'],
         'domain_of': ['PhenotypeAnnotation', 'TreatmentAnnotation'],
         'examples': [{'value': 'Wilson disease'}]} })
    source_id: str = Field(default=..., description="""The publication the annotation was taken from, as a PubMed identifier, the address of a chapter in NCBI Bookshelf, such as a GeneReviews entry, or an OMIM entry.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'description': 'An article', 'value': 'PMID:31113589'},
                      {'description': 'A chapter in NCBI Bookshelf',
                       'value': 'https://www.ncbi.nlm.nih.gov/books/NBK1345/'},
                      {'description': 'A statement in the summary of an OMIM entry',
                       'value': 'OMIM:175100'}]} })
    maxo_id: str = Field(default=..., description="""The medical action, as a term of the Medical Action Ontology. MAxO has terms for kinds of drugs but not for single drugs, these are in `extension_id`.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'action'}},
         'domain_of': ['TreatmentAnnotation', 'DiagnosticAnnotation'],
         'examples': [{'description': 'liver transplantation', 'value': 'MAXO:0001175'},
                      {'description': 'sodium channel inhibitor therapy',
                       'value': 'MAXO:0000208'}]} })
    maxo_name: str = Field(default=..., description="""The label of the MAxO term in `maxo_id`.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'action'}},
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'value': 'liver transplantation'}]} })
    hpo_id: str = Field(default=..., description="""The phenotypic feature that the action is aimed at, as an HPO term. If the action is for the disease as a whole and not for a single feature, this is the Mondo identifier in `disease_id`.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'comments': ['In releases up to v2026-12-30, some rows for the disease as a '
                      'whole have the root term Phenotypic abnormality (HP:0000118) '
                      'instead. The schema does not report them.',
                      'The file has no label for this term.'],
         'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation'],
         'examples': [{'description': 'Diabetes mellitus', 'value': 'HP:0000819'},
                      {'description': 'Wilson disease as a whole, in a row with the '
                                      'same `disease_id`',
                       'value': 'MONDO:0010200'}],
         'see_also': ['https://github.com/monarch-initiative/maxo-annotations/issues/92']} })
    relation: MaxoaRelationEnum = Field(default=..., description="""What the medical action does for the phenotypic feature in persons with the disease.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'action'}},
         'comments': ['Some released rows have `unknown` or `no_observed_benefit`, '
                      'which are not defined in the MAxOA documentation. The schema '
                      'reports them.'],
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'description': 'Dietary intervention treats diabetes mellitus '
                                      'in Bardet-Biedl syndrome 1',
                       'value': 'treats'},
                      {'description': 'Lamotrigine should not be used in Dravet '
                                      'syndrome',
                       'value': 'contraindicated'}],
         'see_also': ['https://monarch-initiative.github.io/maxo-annotations/relations.html']} })
    evidence: MaxoaEvidenceEnum = Field(default=..., description="""What kind of source the annotation is based on, a published study (`PCS`) or a statement in a review (`TAS`).""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['PhenotypeAnnotation', 'TreatmentAnnotation'],
         'examples': [{'description': 'From a published clinical study',
                       'value': 'PCS'}]} })
    extension_id: Optional[str] = Field(default=None, description="""The substance that makes the medical action specific, as a ChEBI term. Mostly used for the drug, because MAxO only has terms for kinds of drugs. Empty if the MAxO term says it all.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'action'}},
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'description': 'lamotrigine, with the action sodium channel '
                                      'inhibitor therapy',
                       'value': 'CHEBI:6367'}]} })
    extension_name: Optional[str] = Field(default=None, description="""The label of the ChEBI term in `extension_id`.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'action'}},
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'value': 'lamotrigine'}]} })
    comment: Optional[str] = Field(default=None, description="""Free text of the curator, such as the route of a drug or the exact procedure. Do not parse it.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'value': 'reconstruction by a neurosurgeon'}]} })
    other: Optional[str] = Field(default=None, description="""Additional notes. So far it is empty in all released rows.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'detail'}},
         'domain_of': ['TreatmentAnnotation']} })
    author: str = Field(default=..., description="""The curator who made the annotation, as an ORCID.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'value': 'ORCID:0000-0002-0736-9199'}]} })
    last_updated: Optional[str] = Field(default=None, description="""The date of the last change to the annotation. Empty in rows without a recorded change.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'value': '2023-07-12'}]} })
    created: str = Field(default=..., description="""The date the annotation was made.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'comments': ['Some released rows have dates like `7/20/24` (month, day, '
                      'year). The schema reports them.'],
         'domain_of': ['TreatmentAnnotation'],
         'examples': [{'value': '2024-07-22'}]} })


class DiagnosticAnnotation(ConfiguredBaseModel):
    """
    For each HPO term, the medical actions that can show whether a person has the feature. For example, rib fusion can be seen on a chest radiograph. The rows do not depend on a disease, the same action works for every disease with the feature.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'command': {'tag': 'command', 'value': 'maxoa'},
                         'download': {'tag': 'download',
                                      'value': 'https://raw.githubusercontent.com/monarch-initiative/maxo-annotations/main/data/poet/maxo_diagnostic_annotations.tsv'},
                         'file_name': {'tag': 'file_name',
                                       'value': 'maxo_diagnostic_annotations.tsv'},
                         'file_type': {'tag': 'file_type', 'value': 'diagnostic'},
                         'header_class': {'tag': 'header_class',
                                          'value': 'DiagnosticFileHeader'}},
         'comments': ['A term has one row per action, and separate rows for before and '
                      'after birth.',
                      'The file is not in the MAxO releases. The download is the '
                      'current version in the maxo-annotations repository.'],
         'examples': [{'description': 'An abnormal body height can be seen before '
                                      'birth by fetal ultrasonography.',
                       'object': {'creator_id': 'ORCID:0000-0003-1502-5000',
                                  'hpo_id': 'HP:0000002',
                                  'hpo_label': 'Abnormality of body height',
                                  'maxo_id': 'MAXO:0000520',
                                  'maxo_label': 'fetal ultrasonography',
                                  'predicate_id': 'is_prenatally_observable_through'}}],
         'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/maxoa_diagnostic',
         'see_also': ['https://monarch-initiative.github.io/maxo-annotations/format_diagnostic.html',
                      'https://monarch-initiative.github.io/maxo-annotations/guidelines.html'],
         'title': 'How to observe a phenotype'})

    hpo_id: str = Field(default=..., description="""The phenotypic feature to look for, as an HPO term.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'domain_of': ['PhenotypeAnnotation',
                       'GeneToPhenotypeAssociation',
                       'PhenotypeToGeneAssociation',
                       'TreatmentAnnotation',
                       'DiagnosticAnnotation'],
         'examples': [{'description': 'Rib fusion', 'value': 'HP:0000902'}]} })
    hpo_label: str = Field(default=..., description="""The label of the HPO term in `hpo_id`. The HPOA files call this column `hpo_name`.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'phenotype'}},
         'domain_of': ['DiagnosticAnnotation'],
         'examples': [{'value': 'Rib fusion'}]} })
    predicate_id: DiagnosticPredicateEnum = Field(default=..., description="""Whether the action shows the feature after birth or before birth.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'action'}},
         'domain_of': ['DiagnosticAnnotation'],
         'examples': [{'description': 'Rib fusion on a chest radiograph',
                       'value': 'is_observable_through'},
                      {'description': 'Rib fusion by fetal ultrasonography',
                       'value': 'is_prenatally_observable_through'}]} })
    maxo_id: str = Field(default=..., description="""The medical action that can show the feature, as a term of the Medical Action Ontology. It can be a procedure or an examination by a specialist.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'action'}},
         'domain_of': ['TreatmentAnnotation', 'DiagnosticAnnotation'],
         'examples': [{'description': 'clinical assessment', 'value': 'MAXO:0000487'},
                      {'description': 'fetal ultrasonography',
                       'value': 'MAXO:0000520'}]} })
    maxo_label: str = Field(default=..., description="""The label of the MAxO term in `maxo_id`. The treatment file calls this column `maxo_name`.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'action'}},
         'domain_of': ['DiagnosticAnnotation'],
         'examples': [{'value': 'fetal ultrasonography'}]} })
    creator_id: str = Field(default=..., description="""The curator who made the annotation, as an ORCID.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'comments': ['Some rows have the ORCID without the prefix `ORCID:`. The '
                      'schema reports them.'],
         'domain_of': ['DiagnosticAnnotation'],
         'examples': [{'value': 'ORCID:0000-0003-1502-5000'}]} })


class DiagnosticFileHeader(ConfiguredBaseModel):
    """
    The \"#key: value\" lines at the top of the file.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/P2GX/p2gx-schemas/maxoa_diagnostic',
         'title': 'Lines at the top of maxo_diagnostic_annotations.tsv'})

    description: str = Field(default=..., description="""What the file contains.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['PhenotypeFileHeader', 'DiagnosticFileHeader'],
         'examples': [{'value': 'MAxO/HPO curation file: diagnostic observability of '
                                'HPO terms'}]} })
    version: str = Field(default=..., description="""Date of the file.""", json_schema_extra = { "linkml_meta": {'annotations': {'about': {'tag': 'about', 'value': 'provenance'}},
         'domain_of': ['PhenotypeFileHeader', 'DiagnosticFileHeader'],
         'examples': [{'value': '2025-05-31'}]} })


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
