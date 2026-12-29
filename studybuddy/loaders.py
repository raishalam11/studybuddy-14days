from pathlib import Path
from pypdf import PdfReader
import requests
from bs4 import BeautifulSoup


DATA_FOLDER = Path(__file__).parent.parent / "daily" / "data"


def load_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page_number, page in enumerate(reader.pages, start=1):
        content = page.extract_text() or ""
        text += content + "\n"

    return {
        "content": text,
        "metadata": {
            "source": Path(file_path).name,
            "pages": len(reader.pages)
        }
    }


def load_text(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return {
        "content": text,
        "metadata": {
            "source": Path(file_path).name
        }
    }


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

    return {
        "content": soup.get_text(separator=" ", strip=True),
        "metadata": {
            "source": url
        }
    }


def load_all(folder=DATA_FOLDER):
    documents = []

    for file_path in Path(folder).glob("*.pdf"):
        documents.append(load_pdf(file_path))

    for file_path in Path(folder).glob("*.txt"):
        documents.append(load_text(file_path))

    return documents