from opensearchpy import AsyncOpenSearch
from settings import settings


# Create the client with SSL/TLS enabled, but hostname verification disabled.
client = AsyncOpenSearch(
    settings.opensearch_url,
    # hosts = [
    #     {
    #         "host": "192.168.219.116",
    #         "port": 9200
    #         }
    #     ],
    # http_compress = True, # enables gzip compression for request bodies
    # http_auth = (
    #     settings.OPENSEARCH_USER,
    #     settings.OPENSEARCH_INITIAL_ADMIN_PASSWORD
    # ),
    use_ssl = False,
    verify_certs = False,
    ssl_assert_hostname = False,
    ssl_show_warn = False,
    # ca_certs = ca_certs_path
)


