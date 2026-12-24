import pytest


@pytest.mark.parametrize("language", ["en", "pt_BR", "zh-Hant", "es_419", "a" * 15])
def test_set_language_valid(mock_boinc_client, mocker, language):
    make_request = mocker.patch.object(
        mock_boinc_client.rpc_client, "make_request", return_value="<success/>"
    )
    assert mock_boinc_client.set_language(language) == {"success": True}
    make_request.assert_called_once_with(
        f"<set_language><language>{language}</language></set_language>"
    )


def test_set_language_error_response(mock_boinc_client, mocker):
    make_request = mocker.patch.object(
        mock_boinc_client.rpc_client,
        "make_request",
        return_value="<error>no language found</error>",
    )
    assert mock_boinc_client.set_language("fr") == {
        "error": "no language found",
        "success": False,
    }
    make_request.assert_called_once_with(
        "<set_language><language>fr</language></set_language>"
    )


@pytest.mark.parametrize(
    "language",
    ["", "123", "1_en", "en_é", "a" * 16, "fr</language>", "en\n", "en--US", "en__US"],
)
def test_set_language_rejects_invalid(mock_boinc_client, mocker, language):
    make_request = mocker.patch.object(mock_boinc_client.rpc_client, "make_request")
    with pytest.raises(ValueError):
        mock_boinc_client.set_language(language)
    make_request.assert_not_called()


def test_set_language_rejects_non_string(mock_boinc_client, mocker):
    make_request = mocker.patch.object(mock_boinc_client.rpc_client, "make_request")
    with pytest.raises(TypeError):
        mock_boinc_client.set_language(None)
    make_request.assert_not_called()
