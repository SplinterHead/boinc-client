import pytest


@pytest.mark.parametrize(
    ("response_xml", "expected"),
    [
        pytest.param(
            """<acct_mgr_info>
   <acct_mgr_url></acct_mgr_url>
   <acct_mgr_name></acct_mgr_name>
</acct_mgr_info>""",
            {
                "acct_mgr_info": {
                    "acct_mgr_url": "",
                    "acct_mgr_name": "",
                    "have_credentials": False,
                    "cookie_required": False,
                }
            },
            id="no_manager",
        ),
        pytest.param(
            """<acct_mgr_info>
   <acct_mgr_url>https://bam.boincstats.com/</acct_mgr_url>
   <acct_mgr_name>BOINCstatsBAM!</acct_mgr_name>
</acct_mgr_info>""",
            {
                "acct_mgr_info": {
                    "acct_mgr_url": "https://bam.boincstats.com/",
                    "acct_mgr_name": "BOINCstatsBAM!",
                    "have_credentials": False,
                    "cookie_required": False,
                }
            },
            id="attached_no_flags",
        ),
        pytest.param(
            """<acct_mgr_info>
   <acct_mgr_url>https://bam.boincstats.com/</acct_mgr_url>
   <acct_mgr_name>BOINCstatsBAM!</acct_mgr_name>
   <have_credentials/>
</acct_mgr_info>""",
            {
                "acct_mgr_info": {
                    "acct_mgr_url": "https://bam.boincstats.com/",
                    "acct_mgr_name": "BOINCstatsBAM!",
                    "have_credentials": True,
                    "cookie_required": False,
                }
            },
            id="attached_have_credentials_only",
        ),
        pytest.param(
            """<acct_mgr_info>
   <acct_mgr_url>https://scienceunited.org/</acct_mgr_url>
   <acct_mgr_name>Science United</acct_mgr_name>
   <cookie_required/>
   <cookie_failure_url></cookie_failure_url>
</acct_mgr_info>""",
            {
                "acct_mgr_info": {
                    "acct_mgr_url": "https://scienceunited.org/",
                    "acct_mgr_name": "Science United",
                    "have_credentials": False,
                    "cookie_required": True,
                    "cookie_failure_url": "",
                }
            },
            id="attached_cookie_required_empty_failure_url",
        ),
        pytest.param(
            """<acct_mgr_info>
   <acct_mgr_url>https://scienceunited.org/</acct_mgr_url>
   <acct_mgr_name>Science United</acct_mgr_name>
   <have_credentials/>
   <cookie_required/>
   <cookie_failure_url>https://example.com/cookie-failure</cookie_failure_url>
</acct_mgr_info>""",
            {
                "acct_mgr_info": {
                    "acct_mgr_url": "https://scienceunited.org/",
                    "acct_mgr_name": "Science United",
                    "have_credentials": True,
                    "cookie_required": True,
                    "cookie_failure_url": "https://example.com/cookie-failure",
                }
            },
            id="attached_both_flags_genuine_failure_url",
        ),
    ],
)
def test_get_account_manager_info(
    mock_boinc_client, mocker, response_xml: str, expected: dict
) -> None:
    mock_make_request = mocker.patch.object(
        mock_boinc_client.rpc_client,
        "make_request",
        return_value=response_xml,
    )

    result = mock_boinc_client.get_account_manager_info()

    mock_make_request.assert_called_once_with("<acct_mgr_info/>")
    assert result == expected
