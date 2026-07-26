from pinecone import Pinecone, ServerlessSpec
from config import PINECONE_API_KEY, EMBEDDING_MODEL, HUGGINGFACE_API_KEY
from langchain_huggingface import HuggingFaceEndpointEmbeddings

# vector_store = PineconeVectorStore(index=index,embedding=embeddings)


class PineconeDocumentStore:
    def __init__(self, index_name="ragapplication"):

        self.pinecone = Pinecone(api_key=PINECONE_API_KEY)

        self.index_name = index_name

        self._initialize_index()

        self.index = self.pinecone.Index(self.index_name)

        self.embedding_model = HuggingFaceEndpointEmbeddings(
                    repo_id=EMBEDDING_MODEL,
                    huggingfacehub_api_token=HUGGINGFACE_API_KEY,
                )

    def _initialize_index(self):
        """Create Pinecone index if it does not exist."""
        existing_indexes = self.pinecone.list_indexes().names()

        if self.index_name not in existing_indexes:
            self.pinecone.create_index(
                name=self.index_name,
                dimension=384,
                metric="cosine",
                spec=ServerlessSpec(cloud="aws", region="us-east-1"),
            )

    def create_embedding(self,text):
        
        return self.embedding_model.embed_query(text)

    def store_document(self, document_id, document):

        embedding = self.create_embedding(document.page_content)

        self.index.upsert(
            vectors=[
                {
                    "id": document_id,
                    "values": embedding,
                    "metadata": {"text": document.page_content, **document.metadata},
                }
            ]
        )

    def search_context(self,query: str, top_k: int = 5):
        embedding = self.create_embedding(query)

        # gets top_k matches based on similarity search
        results = self.index.query(
            vector=embedding,
            top_k=top_k,
            include_metadata=True
        )

        # get text from the matches
        contexts = [
            match["metadata"]["text"]
            for match in results["matches"]
        ]

        return "\n\n".join(contexts)

    