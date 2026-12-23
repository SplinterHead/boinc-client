import pytest
from marshmallow import ValidationError


@pytest.mark.parametrize(
    ("response", "expected"),
    [
        ("<success/>", {"success": True}),
        ("<success/><result><name>task_1</name></result>", {"success": True}),
        (
            "<success/>\n"
            "<result>\n"
            "<name>task_1</name>\n"
            "<active_task><slot>0</slot></active_task>\n"
            "</result>\n"
            "<result><name>task_2</name></result>\n",
            {"success": True},
        ),
        (
            "<error>unrecognized op: read_cc_config</error>",
            {"error": "unrecognized op: read_cc_config", "success": False},
        ),
        ("<error/>", {"error": None, "success": False}),
    ],
)
def test_read_cc_config(mocker, mock_boinc_client, response, expected):
    mock_request = mocker.patch.object(
        mock_boinc_client.rpc_client, "make_request", return_value=response
    )

    assert mock_boinc_client.read_cc_config() == expected
    mock_request.assert_called_once_with("<read_cc_config/>")


@pytest.mark.parametrize(
    "response",
    [
        "<success/><error>unrecognized op: read_cc_config</error>",
        "<error>unrecognized op: read_cc_config</error><success/>",
        "<success/><error>boom</error><result><name>task_1</name></result>",
        "<success/><success/>",
        "<success/><result><name>task_1</name></result><success/>",
        "<success>x</success>",
        '<success attr="1"/>',
        "<result><name>task_1</name></result><success/>",
        "<result><name>task_1</name></result>",
        "<error>boom</error><result><name>task_1</name></result>",
        "<success/><unexpected/>",
        "<unexpected/>",
        "<success/><result><name>task_1</name></result><unexpected/>",
        "<error>first</error><error>second</error>",
        "<error><detail>boom</detail></error>",
        "plain text",
        "<success/>plain text",
        "",
        "   \n",
    ],
)
def test_read_cc_config_invalid_response(mocker, mock_boinc_client, response):
    mock_request = mocker.patch.object(
        mock_boinc_client.rpc_client, "make_request", return_value=response
    )

    with pytest.raises(ValidationError):
        mock_boinc_client.read_cc_config()
    mock_request.assert_called_once_with("<read_cc_config/>")
