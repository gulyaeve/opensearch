from opensearchpy import OpenSearch
from settings import settings


# Create the client with SSL/TLS enabled, but hostname verification disabled.
client = OpenSearch(
    hosts = [
        {
            "host": "192.168.219.116",
            "port": 9200
            }
        ],
    http_compress = True, # enables gzip compression for request bodies
    http_auth = (
        settings.OPENSEARCH_USER,
        settings.OPENSEARCH_INITIAL_ADMIN_PASSWORD
    ),
    use_ssl = True,
    verify_certs = False,
    ssl_assert_hostname = False,
    ssl_show_warn = False,
    # ca_certs = ca_certs_path
)


def main():
    print("Hello from opensearch!")
    result = client.search(index="dataprep-index-2025.10.02")
    print(result)
    print(client.info())


if __name__ == "__main__":
    main()
