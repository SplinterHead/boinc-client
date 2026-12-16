import xml.etree.ElementTree as ET

import xmltodict

from boinc_client.clients.rpc_client import RpcClient
from boinc_client.models.generic_response import GenericResponse
from boinc_client.models.old_results import OldResults
from boinc_client.models.result import Results


def results(client: RpcClient, active_only: bool = False) -> dict:
    """Show tasks."""
    rpc_resp = client.make_request(
        f"<get_results><active_only>{int(active_only)}</active_only></get_results>"
    )
    rpc_json = xmltodict.parse(rpc_resp, force_list="result")
    return Results().load(rpc_json)


def old_results(client: RpcClient) -> dict:
    """Show old tasks."""
    rpc_resp = client.make_request("<get_old_results/>")
    rpc_json = xmltodict.parse(rpc_resp, force_list="old_result")
    return OldResults().load(rpc_json)


def _result_op(client: RpcClient, operation: str, project_url: str, name: str) -> dict:
    """Send a result operation RPC request."""
    request = ET.Element(operation)
    ET.SubElement(request, "project_url").text = project_url
    ET.SubElement(request, "name").text = name
    request_xml = ET.tostring(request, encoding="unicode", short_empty_elements=False)
    rpc_resp = client.make_request(request_xml)
    rpc_json = xmltodict.parse(rpc_resp)
    return GenericResponse().load(rpc_json)


def abort_result(client: RpcClient, project_url: str, name: str) -> dict:
    """Abort a task."""
    return _result_op(client, "abort_result", project_url, name)


def suspend_result(client: RpcClient, project_url: str, name: str) -> dict:
    """Suspend a running task."""
    return _result_op(client, "suspend_result", project_url, name)


def resume_result(client: RpcClient, project_url: str, name: str) -> dict:
    """Resume a suspended task."""
    return _result_op(client, "resume_result", project_url, name)
