# Chat with PDF

Chat with a PDF: add pages of text, ask a question, and get the page number under the answer.

People look this up as `chat with pdf github` when they want source code they can run, read, and change.

## Features

- Each page is stored with its page number.
- The answer is a sentence from the best matching page.
- The citation is the page number.
- A question that matches nothing is refused.

## Quick start

```bash
python chat_with_pdf.py
python test_chat_with_pdf.py
```

## Example

```python
from chat_with_pdf import PdfChat
pdf = PdfChat()
pdf.add_page(1, "RAG retrieves notes before answering.")
print(pdf.ask("What does RAG retrieve?"))
```

## How it fits together

Paste text per page, or extract it before you call add_page(). ask() scores pages by shared words and returns the best sentence plus the page.

## Limits

This file does not parse a binary PDF. Pass the page text. The answer is extractive, so it cannot invent a sentence the page never wrote.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
