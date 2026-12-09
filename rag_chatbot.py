
import csv
import os
import re
import math
from pathlib import Path
from collections import Counter

import streamlit as st
from groq import Groq


def load_csv():

    documents = []

    file_path = Path(__file__).parent / "jaaji_data.csv"

    with open(file_path, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            title = str(row.get("Title", "")).strip()
            text = str(row.get("Text", "")).strip()
            url = str(row.get("URL", "")).strip()

            if text:

                content = f"{title}. {text}"

                documents.append({
                    "content": content,
                    "title": title,
                    "url": url
                })

    return documents


def get_words(text):

    return re.findall(r"\b\w+\b", text.lower())


def calculate_similarity(query, document):

    query_words = Counter(get_words(query))
    document_words = Counter(get_words(document))

    if not query_words or not document_words:
        return 0

    common_words = set(query_words) & set(document_words)

    score = 0

    for word in common_words:

        score += query_words[word] * document_words[word]

    query_length = math.sqrt(
        sum(value ** 2 for value in query_words.values())
    )

    document_length = math.sqrt(
        sum(value ** 2 for value in document_words.values())
    )

    if query_length == 0 or document_length == 0:
        return 0

    return score / (query_length * document_length)


class RAGChatbot:

    def __init__(self, documents, client):

        self.documents = documents
        self.client = client

    def invoke(self, inputs):

        query = inputs.get("query") or inputs.get("question", "")

        if not query:
            return {"result": "Please enter a question."}

        ranked_documents = []

        for document in self.documents:

            score = calculate_similarity(
                query,
                document["content"]
            )

            ranked_documents.append((score, document))

        ranked_documents.sort(
            key=lambda item: item[0],
            reverse=True
        )

        relevant_documents = [
            document
            for score, document in ranked_documents[:3]
            if score > 0
        ]

        if not relevant_documents:

            return {
                "query": query,
                "result": "Sorry, I could not find relevant information in the JaajiTech data."
            }

        context = "\n\n".join(
            document["content"]
            for document in relevant_documents
        )

        prompt = f"""
You are JaajiTech's AI assistant.

Answer the user's question using only the information
provided in the context below.

If the answer is not available in the context,
clearly say that the information is not available
in the JaajiTech dataset.

Keep the answer clear, simple and helpful.

Context:
{context}

User Question:
{query}
"""

        response = self.client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful JaajiTech information assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.2,
            max_completion_tokens=500
        )

        answer = response.choices[0].message.content

        return {
            "query": query,
            "result": answer,
            "source_documents": relevant_documents
        }

    def run(self, query):

        return self.invoke({"query": query})["result"]

    def __call__(self, inputs):

        return self.invoke(inputs)


def build_qa_chain():

    api_key = st.secrets.get(
        "GROQ_API_KEY",
        os.environ.get("GROQ_API_KEY")
    )

    if not api_key:

        raise ValueError(
            "GROQ_API_KEY is missing. Add it in Streamlit Secrets."
        )

    client = Groq(api_key=api_key)

    documents = load_csv()

    if not documents:

        raise ValueError(
            "No data found in jaaji_data.csv"
        )

    return RAGChatbot(documents, client)
