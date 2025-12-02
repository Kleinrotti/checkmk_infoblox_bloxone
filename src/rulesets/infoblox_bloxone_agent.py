#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) 2025 Kleinrotti

# This is free software;  you can redistribute it and/or modify it
# under the  terms of the  GNU General Public License  as published by
# the Free Software Foundation in version 2.  check_mk is  distributed
# in the hope that it will be useful, but WITHOUT ANY WARRANTY;  with-
# out even the implied warranty of  MERCHANTABILITY  or  FITNESS FOR A
# PARTICULAR PURPOSE. See the  GNU General Public License for more de-
# ails.  You should have  received  a copy of the  GNU  General Public
# License along with GNU Make; see the file  COPYING.  If  not,  write
# to the Free Software Foundation, Inc., 51 Franklin St,  Fifth Floor,
# Boston, MA 02110-1301 USA.

from cmk.rulesets.v1 import Title, Help
from cmk.rulesets.v1.form_specs import (
    DictElement,
    Dictionary,
    Password,
    String,
    BooleanChoice,
)
from cmk.rulesets.v1.rule_specs import Topic, SpecialAgent


def _valuespec_special_agents_infoblox_bloxone():
    return Dictionary(
        title=Title("Infoblox (Bloxone) via WebAPI"),
        help_text=Help("Monitor Infoblox (Bloxone) with special agent."),
        elements={
            "username": DictElement(
                parameter_form=String(
                    title=Title("Username"),
                ),
                required=True,
            ),
            "password": DictElement(
                parameter_form=Password(
                    title=Title("Password"),
                ),
                required=True,
            ),
            "ssl_verify": DictElement(
                parameter_form=BooleanChoice(
                    title=Title("SSL verify"),
                    help_text=Help("Verify the SSL certificate")
                ),
                required=True
            ),
        }
    )


rule_spec_infoblox_bloxone_datasource_programs = SpecialAgent(
    name="infoblox_bloxone",
    title=Title("Infoblox via WebAPI"),
    topic=Topic.APPLICATIONS,
    parameter_form=_valuespec_special_agents_infoblox_bloxone,
    help_text=(
        "This rule selects the Agent Infoblox instead of the normal Check_MK Agent "
        "which collects the data through the Infoblox BloxOne REST API (Status/Metrics)"
    ),
)
