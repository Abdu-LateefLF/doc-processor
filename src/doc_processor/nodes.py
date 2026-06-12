from langchain_core.runnables import RunnableConfig
import re
from doc_processor.state import AnalyzeDocumentInput, AnalyzeDocumentOutput, ExtractMetadataInput, \
    ExtractMetadataOutput, ExtractKeywordsInput, ExtractKeywordsOutput, DocumentClassificationInput, \
    DocumentClassificationOutput, OverallState, ProcessorInput, ProcessorOutput
from collections import Counter


resume_keywords = ["education", "work experience", "experience", "extracurricular", "projects", "skills", "achievements", "volunteer"]
invoice_keywords = ["invoice", "due", "total", "client", "quantity", "bill", "qty", "amount", "price"]


def analyze_document(state: AnalyzeDocumentInput, config: RunnableConfig) -> AnalyzeDocumentOutput:
    configurable = config["configurable"]
    detailed = configurable.get("detailed", False)
    
    document = state["document"]

    words = document.lower().split()
    word_count = len(words)
    char_count = len(document)
    line_count = document.count("\n") + 1

    most_common = None
    longest_word = None
    shortest_word = None

    if detailed:
        counter = Counter(words)

        most_common = counter.most_common(10)
        longest_word = max(words, key=len)
        shortest_word = min(words, key=len)

    analysis = {
        "word_count": word_count,
        "char_count": char_count,
        "line_count": line_count,
        "most_common_word": most_common[0][0] if most_common else None,
        "longest_word": longest_word or None,
        "shortest_word": shortest_word or None
    }

    return {
        "analysis": analysis
    }


def extract_metadata(state: ExtractMetadataInput) -> ExtractMetadataOutput:
    document = state["document"]
    analysis = state["analysis"]

    word_count = analysis["word_count"]

    title = document.split("\n")[0]
    length = "short" if word_count < 30 else "long"

    metadata = {
        "title": title,
        "length": length
    }

    return {
        "metadata": metadata
    }


def extract_keywords(state: ExtractKeywordsInput) -> ExtractKeywordsOutput:
    document = state["document"]

    possible_keywords = [*resume_keywords, *invoice_keywords]

    keywords = []
    for keyword in possible_keywords:
        if keyword in document.lower():
            keywords.append(keyword)

    return {
        "keywords": keywords
    }


def document_classification(state: DocumentClassificationInput) -> DocumentClassificationOutput:
    keywords = state["keywords"]

    document_type = None

    resume_kw_count = 0
    invoice_kw_count = 0

    for keyword in keywords:
        if keyword in resume_keywords:
            resume_kw_count += 1
        if keyword in invoice_keywords:
            invoice_kw_count += 1

    if resume_kw_count > invoice_kw_count:
        document_type = "resume"
    elif invoice_kw_count > resume_kw_count:
        document_type = "invoice"
    else:
        document_type = "unknown"

    return {
        "document_type": document_type
    }


def process_invoice(state: ProcessorInput) -> ProcessorOutput:
    document = state["document"]

    invoice_number = _extract_field(document, ["invoice number", "invoice"])
    client = _extract_field(document, ["client"])
    total_due = _extract_field(document, ["total due", "amount due", "total"])

    parts = []
    if invoice_number:
        parts.append(f"invoice_number={invoice_number}")
    if client:
        parts.append(f"client={client}")
    if total_due:
        parts.append(f"total_due={total_due}")

    result = ", ".join(parts)
    return {
        "processing_result": f"Invoice parsed: {result}" if result else "Invoice parsed: no recognizable fields"
    }


def process_resume(state: ProcessorInput) -> ProcessorOutput:
    document = state["document"]

    name = document.splitlines()[0].strip() if document.splitlines() else ""
    email = _extract_field(document, ["email", "e-mail"])
    phone = _extract_field(document, ["phone", "telephone", "mobile"])
    sections = _extract_resume_sections(document)

    parts = []
    if name:
        parts.append(f"name={name}")
    if email:
        parts.append(f"email={email}")
    if phone:
        parts.append(f"phone={phone}")
    if sections:
        parts.append(f"sections={', '.join(sections)}")

    result = ", ".join(parts)
    return {
        "processing_result": f"Resume parsed: {result}" if result else "Resume parsed: no recognizable fields"
    }


def process_unknown(state: ProcessorInput) -> ProcessorOutput:
    return {
        "processing_result": "Unable to classify document."
    }


def _extract_field(document: str, labels: list[str]) -> str | None:
    for label in labels:
        pattern = re.compile(rf"^{re.escape(label)}\s*[:\-]\s*(.+)$", re.IGNORECASE | re.MULTILINE)
        match = pattern.search(document)
        if match:
            return match.group(1).strip()
    return None


def _extract_resume_sections(document: str) -> list[str]:
    sections = []
    for line in document.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        for keyword in resume_keywords:
            if re.search(rf"\b{re.escape(keyword)}\b", stripped, re.IGNORECASE):
                normalized = keyword.lower()
                if normalized not in sections:
                    sections.append(normalized)
                break
    return sections


def check_document_type(state: OverallState) -> str:
    document_type = state["document_type"]

    if document_type == "resume":
        return "process_resume"
    elif document_type == "invoice":
        return "process_invoice"
    else:
        return "process_unknown"
    

def generate_final_report(state: OverallState) -> OverallState:
    return state