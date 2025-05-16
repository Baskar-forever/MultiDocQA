import os
from dotenv import load_dotenv  
from langchain_mistralai import ChatMistralAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_community.document_loaders import UnstructuredPowerPointLoader


load_dotenv()

os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN")
os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")
class DocQA:

    def __init__(self, pdf_path):
        
        self.embedding_model = HuggingFaceEmbeddings()
        self.vector_store = self.create_vectore_store(pdf_path)
        self.llm = ChatMistralAI(
            model="mistral-large-latest",
            temperature=0,
            max_retries=2)
              
    def create_vectore_store(self,pdf_path):

        path_extention = pdf_path.split(".")[-1]
        # print(path_extention)
        if path_extention == "pdf":
            loader = PyPDFLoader(pdf_path)
            documents = loader.load()
            return FAISS.from_documents(documents, self.embedding_model)

        elif path_extention == "csv":
            loader = CSVLoader(file_path=pdf_path)
            documents = loader.load()
            return FAISS.from_documents(documents, self.embedding_model)

        elif path_extention == "docx":
            loader = Docx2txtLoader(pdf_path)
            documents = loader.load()
            return FAISS.from_documents(documents, self.embedding_model)
        
        elif path_extention == "pptx":
            loader = UnstructuredPowerPointLoader(pdf_path)
            documents = loader.load()
            return FAISS.from_documents(documents, self.embedding_model)

        else:
            raise ValueError("Unsupported file type")
      
    def get_relevent_docs(self,question):
        results = self.vector_store.similarity_search(question)
        context= [text.page_content for text in results]
        return context
        
    def response(self,question):
        context = self.get_relevent_docs(question)
        llm = ChatMistralAI(
            model="mistral-large-latest",
            temperature=0,
            max_retries=2)

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    """You are an expert assistant specialized in providing clear, concise, and accurate answers.
        Use the provided context to ground your responses. If the context does not contain the answer,
        politely indicate that you don't have enough information rather than guessing.
                
        Context:
        {context}""",
                ),
                ("human", "User question :{question}"),
            ]
        )

        chain = prompt | llm

        result = chain.invoke(
            {
                "context":context,
                "question": question,
            }
        )
        
        return result.content


# if __name__ == "__main__":
#     # Example usage
#     doc_qa = DocQA("OnePageContract.pdf")  # Replace with your PDF file path
#     question = "What is the main topic of the document?"
#     answer = doc_qa.response(question)
#     print(answer)