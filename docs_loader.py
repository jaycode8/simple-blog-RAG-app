import bs4
from langchain_community.document_loaders import WebBaseLoader

def load_docs(blog_url="https://medium.com/@ananiann/mastering-django-rest-framework-a-comprehensive-guide-to-authentication-serialization-and-650eed9b01a6"):
    """
    Loads content from a specified blog post URL.

    We use BeautifulSoup's `SoupStrainer` to focus on the main content
    of the blog post. This avoids scraping irrelevant information like
    navigation menus, footers, and ads, which can pollute the context.
    """

    bs4_strainer = bs4.SoupStrainer(
        class_=("ow", "pw-post-body-paragraph", "qe") # specify what we need to scrap
    )

    loader = WebBaseLoader(
        web_paths=(blog_url,),
        # bs_kwargs={"parse_only": bs4_strainer},
    )

    docs = loader.load()

    # Optional: Add a simple check to make sure the scraping worked.
    if docs:
        print(f"Successfully loaded document from {docs[0].metadata['source']}")
        print(f"Total characters loaded: {len(docs[0].page_content)}")
    else:
        print("Failed to load document.")

    return docs


if __name__ == '__main__':
    load_docs()