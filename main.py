from pprint import pprint
from index import add_data_bulk, create
from opensearch_client import client
from search import search_match, search_match_phrase, search_multi_match, search_range
from api.web import app
from uvicorn import run


def main():
    print("Hello from opensearch!")
    result = client.search(index="dataprep-index-2025.10.02")
    print(result)
    print(client.info())


if __name__ == "__main__":
    ...
    # run("api.web:app", workers=4)
    run("api.web:app", reload=True)
    # create()
    # add_data_bulk()
    # pprint(search_match("bornCountryCode", "NL"))
    # pprint(search_match_phrase("firstname", "Jacobus"))
    # pprint(search_multi_match(["bornCountryCode", "diedCountryCode"], "DE"))
    # pprint(search_range("id", 50, 70))

