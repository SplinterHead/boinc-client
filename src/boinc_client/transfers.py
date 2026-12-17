import xml.etree.ElementTree as ET

import xmltodict

from boinc_client.clients.rpc_client import RpcClient
from boinc_client.models.generic_response import GenericResponse


def _file_transfer_op(
    client: RpcClient, operation: str, project_url: str, filename: str
) -> dict:
    """Send a file transfer operation RPC request."""
    request = ET.Element(operation)
    ET.SubElement(request, "project_url").text = project_url
    ET.SubElement(request, "filename").text = filename
    request_xml = ET.tostring(request, encoding="unicode", short_empty_elements=False)
    rpc_resp = client.make_request(request_xml)
    rpc_json = xmltodict.parse(rpc_resp)
    return GenericResponse().load(rpc_json)


def abort_file_transfer(client: RpcClient, project_url: str, filename: str) -> dict:
    """Abort a file transfer."""
    return _file_transfer_op(client, "abort_file_transfer", project_url, filename)


def retry_file_transfer(client: RpcClient, project_url: str, filename: str) -> dict:
    """Retry a file transfer."""
    return _file_transfer_op(client, "retry_file_transfer", project_url, filename)
