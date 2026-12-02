"""Chat with PDF pages and cite the page number."""
from __future__ import annotations
import re

def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 2}

class PdfChat:
    def __init__(self) -> None:
        self.pages: dict[int, str] = {}
    def add_page(self, number: int, text: str) -> None:
        if not isinstance(number, int) or number < 1:
            raise ValueError("page number starts at 1")
        body = str(text).strip()
        if not body:
            raise ValueError("page text required")
        if number in self.pages:
            raise ValueError("page already added")
        self.pages[number] = body
    def ask(self, question: str) -> dict:
        query = words(question)
        if not query:
            raise ValueError("question required")
        best = None
        for number, text in self.pages.items():
            score = len(query & words(text))
            if score and (best is None or score > best[0]):
                best = (score, number, text)
        if best is None:
            raise LookupError("no page answers that question")
        _, number, text = best
        sentence = next(part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if words(part) & query)
        return {"answer": sentence, "page": number}

def main() -> None:
    pdf = PdfChat()
    pdf.add_page(2, "A vector index stores embeddings for each chunk.")
    print(pdf.ask("Where are embeddings stored?"))

if __name__ == "__main__":
    main()
