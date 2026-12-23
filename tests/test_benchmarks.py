def test_run_benchmarks_success(mock_boinc_client, mocker):
    mock_request = mocker.patch.object(
        mock_boinc_client.rpc_client,
        "make_request",
        return_value="<success/>",
    )

    response = mock_boinc_client.run_benchmarks()

    mock_request.assert_called_once_with("<run_benchmarks/>")
    assert response == {"success": True}


def test_run_benchmarks_error(mock_boinc_client, mocker):
    mock_request = mocker.patch.object(
        mock_boinc_client.rpc_client,
        "make_request",
        return_value="<error>unrecognized op: run_benchmarks</error>",
    )

    response = mock_boinc_client.run_benchmarks()

    mock_request.assert_called_once_with("<run_benchmarks/>")
    assert response == {"error": "unrecognized op: run_benchmarks", "success": False}
