from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('dl-curriculum')

docs = loader.load()

spliter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 25,
    separator=''
)

result = spliter.split_documents(docs)

print(result)
