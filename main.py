from langchain_community.document_loaders import PyPDFLoader

def print_pages_with_head(documents):
    n_pages = len(documents)
    for i in range(n_pages):
        metadata = documents[i].metadata
        content = documents[i].page_content
        print(f"[Page {metadata['page_label']}/{metadata['total_pages']}] " 
              f"{content[:50]}...") 

def main():
    file_path = "cat-facts.pdf"
    pdf_loader = PyPDFLoader(file_path)
    documents = pdf_loader.load()
    print_pages_with_head(documents)

if __name__ == "__main__":
    main()