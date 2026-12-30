
from pathlib import Path
from pypdf import PdfReader
import requests
from bs4 import BeautifulSoup


DATA_FOLDER = Path(__file__).parent.parent / "daily" / "data"


# Selected PDF pages (1-indexed)
PDF_PAGE_RANGES = {
    "Introduction to AI.pdf": [(3, 25)],
    "Introduction to ML.pdf": [(114, 160)],
    "Introduction to DL.pdf": [(2, 25)]
}


def load_pdf(file_path):

    reader = PdfReader(file_path)
    filename = Path(file_path).name

    selected_ranges = PDF_PAGE_RANGES.get(
        filename,
        [(1, min(10, len(reader.pages)))]
    )

    documents = []

    for start, end in selected_ranges:

        for page_number in range(start, min(end, len(reader.pages)) + 1):

            page = reader.pages[page_number - 1]
            content = page.extract_text() or ""

            if content.strip():

                documents.append({
                    "content": content,
                    "metadata": {
                        "source": filename,
                        "page": page_number
                    }
                })

    return documents


def load_text(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return [{
        "content": text,
        "metadata": {
            "source": Path(file_path).name
        }
    }]


def load_web(url):

    response = requests.get(
        url,
        timeout=15,
        headers={"User-Agent": "StudyBuddy/1.0"}
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()

    return [{
        "content": soup.get_text(separator=" ", strip=True),
        "metadata": {
            "source": url
        }
    }]


def load_all(folder=DATA_FOLDER):

    documents = []

    for file_path in Path(folder).glob("*.pdf"):
        documents.extend(load_pdf(file_path))

    for file_path in Path(folder).glob("*.txt"):
        documents.extend(load_text(file_path))

    return documents