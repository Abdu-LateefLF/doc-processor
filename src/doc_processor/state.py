from typing import TypedDict, Literal


DocumentType = Literal["resume", "invoice", "unknown"]

class InputState(TypedDict):
    document: str

class OutputState(TypedDict):
    analysis: dict
    metadata: dict
    keywords: list[str]
    document_type: DocumentType
    processing_result: str

class OverallState(TypedDict):
    document: str
    analysis: dict
    metadata: dict
    keywords: list[str]
    document_type: DocumentType
    processing_result: str


class AnalyzeDocumentInput(TypedDict):
    document: str


class AnalyzeDocumentOutput(TypedDict):
    analysis: dict


class ExtractMetadataInput(TypedDict):
    document: str
    analysis: dict


class ExtractMetadataOutput(TypedDict):
    metadata: dict


class ExtractKeywordsInput(TypedDict):
    document: str
    analysis: dict


class ExtractKeywordsOutput(TypedDict):
    keywords: list[str]


class DocumentClassificationInput(TypedDict):
    keywords: list[str]


class DocumentClassificationOutput(TypedDict):
    document_type: DocumentType


class ProcessorInput(TypedDict):
    document: str


class ProcessorOutput(TypedDict):
    processing_result: str



