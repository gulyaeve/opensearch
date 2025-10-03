# Примеры поиска
from opensearch_client import client

index_name = "nobel_laureate"


def search_match(field: str, value: str):
    query_body = {
        "query": {
            "match": {
                field: value
            }
        }
    }
    return client.search(index=index_name, body=query_body)


def search_match_phrase(field: str, value: str):
    query_body = {
        "query": {
            "match_phrase": {
                field:
                    {"query": value}
            }
        }
    }
    return client.search(index=index_name, body=query_body)


def search_multi_match(fields: list, value: str):
    query_body = {
        "query": {
            "multi_match": {
                "query": value, "fields": fields
            }
        }
    }
    return client.search(index=index_name, body=query_body)


def search_range(field: str, gte, lte):
    query_body = {
        "query": {
            "range": {
                field: {"gte": gte, "lte": lte}
            }
        },
        "track_total_hits": True
    }
    return client.search(index=index_name, body=query_body)