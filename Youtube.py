from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
load_dotenv()
import ollama
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled

video_id = "J5_-l7WIO_w"

try:
    ytt_api = YouTubeTranscriptApi()                      # create an instance first
    fetched = ytt_api.fetch(video_id, languages=["hi"])   # CHANGED: get_transcript -> fetch
    transcript = " ".join(snippet.text for snippet in fetched)
    print(transcript[:500])
except TranscriptsDisabled:
    print("No captions available for this video.")


splitter = RecursiveCharacterTextSplitter(chunk_size = 1000,chunk_overlap = 200)
chunks = splitter.create_documents([transcript])



embedding = OllamaEmbeddings(model="bge-m3")

vector_store = FAISS.from_documents(chunks,embedding)

retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})


result = retriever.invoke("how to make youtube transcript project")

from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate(
    template="""
You are a helpful assistant.
Answer the question only using the provided transcript context.

If the context is insufficient to answer the question, simply say:
"I don't know."

Context:
{context}

Question:
{question}

Answer:
""",
    input_variables=["context", "question"]
)

question = "क्या वीडियो में AI Agent के बारे में बताया गया है ?"
retrieve_doc = retriever.invoke(question)

context_text = "\n\n".join(doc.page_content for doc in retrieve_doc)

final_prompt = prompt.invoke({"context" : context_text, "question" : question })

llm = ChatOllama(model = "gemma3:4b")

answer = llm.invoke(final_prompt)
print(answer.content)