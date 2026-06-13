def chunk_text(text:str,chunk_size:int=500)->list[str]:
    cleaned_text=text.strip()
    if not cleaned_text:
        return []
    
    chunks:list[str]=[]
    start=0
    text_length = len(cleaned_text)

    while start<text_length:
        end=start+chunk_size
        chunk=cleaned_text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start=end 
    return chunks