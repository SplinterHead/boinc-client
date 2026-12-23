import xmltodict

from boinc_client.clients.rpc_client import RpcClient
from boinc_client.models.generic_response import GenericResponse


def run_benchmarks(client: RpcClient) -> dict:
    rpc_resp = client.make_request("<run_benchmarks/>")
    rpc_json = xmltodict.parse(rpc_resp)
    return GenericResponse().load(rpc_json)
