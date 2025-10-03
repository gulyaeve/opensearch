# Примеры для работы с индексами
from pprint import pprint
# from opensearchpy import ConflictError
from opensearch_client import client
import json
from opensearchpy import helpers


index_name = "nobel_laureate"
my_mapping = {
    "properties": {
        "died": {
            "type": "date",
            "ignore_malformed": True
        },
        "born": {
            "type": "date",
            "ignore_malformed": True
        }
    }
}

def create():
    create_index = client.indices.create(index=index_name)
    pprint(create_index)
    set_mapping = client.indices.put_mapping(body=my_mapping, index=index_name)
    pprint(set_mapping)


def add_data_loop():
    with open("laureate.json", "r") as file:
        data = json.load(file)
        for id, person in enumerate(data["laureates"]):
            # print(person["id"], person)
            new_doc = client.create(
                index=index_name,
                id=person["id"],
                body=person
            )
            pprint(new_doc)


def add_data_bulk():
    pprint("start")
    def load_data():
        with open("laureate.json", "r") as file:
            data = json.load(file)
            for id, person in enumerate(data["laureates"]):
                # print(person["id"], person)
                yield {"_index": index_name, "_id": person["id"], "_source": person}
    
    data = load_data()
    create_bulk = helpers.bulk(client, data)
    pprint(create_bulk)


if __name__ == "__main__":
    add_data_bulk()