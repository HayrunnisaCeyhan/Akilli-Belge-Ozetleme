import pandas as pd
import pymupdf as fitz 
from pathlib import Path 
from google import genai


def read_document(file_input) -> str:
    
    if hasattr(file_input, "read"):
        file_bytes = file_input.read()
        file_ext = Path(file_input.name).suffix.lower()
        
        if file_ext == ".pdf":
            text= ""
            with fitz.open(stream=file_bytes, filetype="pdf") as doc:
                for page in doc:
                    text += page.get_text() + "\n"
            return text.strip()
        
    elif file_ext == ".txt":
        return file_input.read().decode("utf-8").strip()

    else:
        raise ValueError(f"Desteklenmeyen dosya formatı: {file_ext}. Yalnızca .pdf ve .txt dosyaları desteklenmektedir.")



def chunk_text(text : str ,chunk_size: int= 1000, overlap :int=150 ):
    if not text :
        return []

    chunks= []
    start = 0
    text_lenght =len(text)


    while start < text_lenght:
        end= start + chunk_size
        chunks.append(text[start:end])

        start += chunk_size - overlap
    return chunks

def analyze_with_gemini(
    text: str,
    api_key: str = None,
    summary_style: str = "Kısa & Öz"
) -> str:
    client = genai.Client(api_key=api_key)

    prompts ={
        "Kısa & Öz": "Metnin ana fikrini en fazla 3 kısa cümleyle açıkla ve lafı uzatma.",
        "Maddeler Halinde": "Dokümandaki temel noktaları dikkate alarak en fazla 3-4 madde halinde ver",
        "Detaylı Özet": "Dokümandaki ana başlıklar,detaylar ve sonuç şeklinde kapsamlı bir özet çıkar."
    }

    instruction = prompts.get(summary_style)
    system_prompt = "Sen profesyonel bir doküman asistanısın. " + instruction
    response = client.models.generate_content(
        model="models/gemini-3.5-flash-lite",
        contents=f"Aşağıdaki doküman içeriğini incele ve özetle:\n\n{text}",
        config=genai.types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
        ),
    )
    return response.text


