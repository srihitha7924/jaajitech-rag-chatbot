# ✅ Function to return the QA chain (used by UI)
def build_qa_chain():
    # Place all your vectorstore, embedding, and qa setup here
    # Docs, Chroma, HuggingFaceEmbeddings, OllamaLLM, RetrievalQA...
    
    import csv
    from langchain.docstore.document import Document
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    from langchain_huggingface import HuggingFaceEmbeddings
    from langchain_community.vectorstores import Chroma
    from langchain_ollama import OllamaLLM
    from langchain.chains import RetrievalQA

    def load_csv():
        docs = []
        with open("jaaji_data.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                text = str(row.get("Text", "")).strip()
                title = str(row.get("Title", "")).strip()
                url = str(row.get("URL", "")).strip()
                if text:
                    content = f"{title} - {text} (URL: {url})"
                    docs.append(Document(page_content=content))
        return docs

    docs = load_csv()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectordb = Chroma.from_documents(chunks, embedding=embeddings)

    retriever = vectordb.as_retriever(search_kwargs={"k": 3})
    llm = OllamaLLM(model="llama3")

    qa = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)
    return qa
