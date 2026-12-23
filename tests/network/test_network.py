from boinc_client.network import get_proxy_settings


def test_can_get_proxy_settings(
    mocker, mock_rpc_client, proxy_settings_xml, proxy_settings_dict
):
    mocker.patch(
        "boinc_client.clients.rpc_client.RpcClient.make_request",
        return_value=proxy_settings_xml,
    )
    assert get_proxy_settings(client=mock_rpc_client) == proxy_settings_dict
    assert True


def test_network_available_success(mocker, mock_boinc_client):
    mock_request = mocker.patch(
        "boinc_client.clients.rpc_client.RpcClient.make_request",
        return_value="<success/>",
    )
    assert mock_boinc_client.network_available() == {"success": True}
    mock_request.assert_called_once_with("<network_available/>")


def test_network_available_error(mocker, mock_boinc_client):
    mock_request = mocker.patch(
        "boinc_client.clients.rpc_client.RpcClient.make_request",
        return_value="<error>unrecognized op: network_available</error>",
    )
    assert mock_boinc_client.network_available() == {
        "error": "unrecognized op: network_available",
        "success": False,
    }
    mock_request.assert_called_once_with("<network_available/>")
