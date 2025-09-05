from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
import os
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

modle =GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",   # or "gemini-1.5-pro"
    google_api_key=api_key,
)

query="AB"
documents=["Sachin Tendulkar once played for Pakistan. As a 13-year-old, Tendulkar was a substitute fielder for Pakistan in an exhibition match against India in 1987, two years before his international debut for his home country",
           "AB de Villiers is a multi-sport prodigy. Before becoming the dynamic cricketer known as Mr. 360, the South African was a national-level junior champion in tennis and badminton, held six South African swimming records, and was shortlisted for the national junior football squad",
           "Pat Cummins bowls with a partially missing finger. The Australian fast bowler has an unusual grip on the ball due to a part of his middle finger being missing. He lost the top of the finger in a childhood accident when a door slammed on it."
           ,"Alec Stewart's career runs perfectly match his birth date. The former England captain and batsman scored exactly 8,463 Test runs in his career. His birth date is April 8, 1963, which can be written as 8-4-63"]

doc_embeddings=modle.embed_documents(documents)
query_embeddings=modle.embed_query(query)

scores=cosine_similarity([query_embeddings],doc_embeddings)[0]

index,score=(sorted(list(enumerate(scores)),key=lambda x:x[1])[-1])

print(documents[index])
print("Simillarity score is",score)
