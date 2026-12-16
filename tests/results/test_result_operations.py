import pytest
import xmltodict


@pytest.mark.parametrize(
    "operation", ["abort_result", "suspend_result", "resume_result"]
)
@pytest.mark.parametrize(
    ("reply", "expected"),
    [
        ("<success/>", {"success": True}),
        (
            "<error>no such result</error>",
            {"success": False, "error": "no such result"},
        ),
    ],
)
def test_result_operation(mock_boinc_client, mocker, operation, reply, expected):
    project_url = "https://example.com/project/?a=1&b=2"
    name = "task & <alpha>"
    request = mocker.patch.object(
        mock_boinc_client.rpc_client, "make_request", return_value=reply
    )

    response = getattr(mock_boinc_client, operation)(project_url=project_url, name=name)

    assert response == expected
    request.assert_called_once()
    assert xmltodict.parse(request.call_args.args[0]) == {
        operation: {"project_url": project_url, "name": name}
    }
