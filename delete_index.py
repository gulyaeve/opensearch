from pprint import pprint

from opensearch_client import client


index_name = "nobel_laureate"
delete_index = client.indices.delete(index=index_name)
pprint(delete_index)