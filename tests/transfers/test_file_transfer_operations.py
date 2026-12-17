import pytest
import xmltodict


@pytest.mark.parametrize("operation", ["abort_file_transfer", "retry_file_transfer"])
@pytest.mark.parametrize(
    ("reply", "expected"),
    [
        ("<success/>", {"success": True}),
        (
            "<error>No such transfer waiting</error>",
            {"success": False, "error": "No such transfer waiting"},
        ),
    ],
)
def test_file_transfer_operation(mock_boinc_client, mocker, operation, reply, expected):
    project_url = "https://example.com/project/?a=1&b=2"
    filename = "file & <alpha>.dat"
    request = mocker.patch.object(
        mock_boinc_client.rpc_client, "make_request", return_value=reply
    )

    response = getattr(mock_boinc_client, operation)(
        project_url=project_url, filename=filename
    )

    assert response == expected
    request.assert_called_once()
    assert xmltodict.parse(request.call_args.args[0]) == {
        operation: {"project_url": project_url, "filename": filename}
    }
