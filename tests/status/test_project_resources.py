import pytest
from marshmallow import ValidationError

from boinc_client.models.project_status import ProjectState
from boinc_client.status import project_status


def test_can_get_multi_resource_project_status(mocker, mock_rpc_client):
    xml = """
    <projects>
        <project>
            <venue>home</venue>
            <rsc_backoff_time><name>CPU</name><value>0</value></rsc_backoff_time>
            <rsc_backoff_interval><name>CPU</name><value>0</value></rsc_backoff_interval>
            <rsc_backoff_time><name>NVIDIA</name><value>12.5</value></rsc_backoff_time>
            <rsc_backoff_interval><name>NVIDIA</name><value>60</value></rsc_backoff_interval>
            <no_rsc_ams>CPU</no_rsc_ams>
            <no_rsc_apps>NVIDIA</no_rsc_apps>
            <no_rsc_pref>CPU</no_rsc_pref>
            <no_rsc_pref>NVIDIA</no_rsc_pref>
            <no_rsc_config>intel_gpu</no_rsc_config>
        </project>
    </projects>
    """
    mocker.patch.object(mock_rpc_client, "make_request", return_value=xml)
    project = project_status(client=mock_rpc_client)["project_status"][0]
    assert project["venue"] == "home"
    assert project["no_rsc_ams"] == ["CPU"]
    assert project["no_rsc_apps"] == ["NVIDIA"]
    assert project["no_rsc_pref"] == ["CPU", "NVIDIA"]
    assert project["no_rsc_config"] == ["intel_gpu"]
    assert project["rsc_backoff_time"] == [
        {"name": "CPU", "value": 0.0},
        {"name": "NVIDIA", "value": 12.5},
    ]
    assert project["rsc_backoff_interval"] == [
        {"name": "CPU", "value": 0.0},
        {"name": "NVIDIA", "value": 60.0},
    ]
    assert ProjectState().dump(project) == project


def test_single_resource_backoff_stays_a_dictionary(project_status_dict):
    project = project_status_dict["project_status"][0]
    assert ProjectState().dump(project)["rsc_backoff_time"] == {
        "name": "CPU",
        "value": 0.0,
    }


@pytest.mark.parametrize("invalid", [{"value": "bad"}, {"unknown": "CPU"}])
def test_repeated_resource_backoffs_are_validated(invalid):
    with pytest.raises(ValidationError):
        ProjectState().load(
            {"rsc_backoff_time": [{"name": "CPU", "value": "0"}, invalid]}
        )
