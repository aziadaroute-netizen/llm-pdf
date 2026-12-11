import chromadb

from modules.embeddings import load_model


embedding_model = load_model()


def build_vector_db(chunks):
    """
    Build a Chroma client.

    Returns:
        chromadb.Client: A Chroma client instance.
    """
    client = chromadb.Client() # temporary in-memory database, for persistent storage use chromadb.PersistentClient(path="/path/to/db")
    collection = client.get_or_create_collection(name="pdf_collection")


    embedding = embedding_model.encode(chunks)

    ids = [str(i) for i in range(len(chunks))]


    collection.add(documents=chunks,
                    embeddings=embedding.tolist(), 
                    ids=ids)

    return collection


def retrieve_context(question, collection):
    """
    Retrieve context from the Chroma collection based on the query.

    Args:
        question (str): The question string.
        collection (chromadb.Collection): The Chroma collection to search in.
        n_results (int): The number of results to retrieve."""
    embedding_question = embedding_model.encode([question])

    results = collection.query(query_texts=[question], n_results=3)


    context = "\n\n".join(results['documents'][0])

    return context