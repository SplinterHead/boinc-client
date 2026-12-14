from marshmallow import Schema, fields, pre_load

from boinc_client.models.helpers import replace_none_string, set_bools


class AccountManagerInfo(Schema):
    acct_mgr_url = fields.Str()
    acct_mgr_name = fields.Str()
    have_credentials = fields.Bool()
    cookie_required = fields.Bool()
    cookie_failure_url = fields.Str()

    @pre_load
    def preprocess(self, data, **kwargs):
        data = replace_none_string(data)
        data = set_bools(data, ["have_credentials", "cookie_required"])
        return data


class AcctMgrInfo(Schema):
    acct_mgr_info = fields.Nested(AccountManagerInfo())
