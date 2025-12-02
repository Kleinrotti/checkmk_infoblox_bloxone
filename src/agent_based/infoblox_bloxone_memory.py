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

# Sample agent output
# <total>|<used>
# <<<infoblox_bloxone_memory:sep(124)>>>
# 16790642688|3794599936

from cmk.rulesets.v1.form_specs import SimpleLevelsConfigModel
from dataclasses import dataclass
from typing import TypedDict
from cmk.agent_based.v2 import (
    AgentSection,
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    Service,
)
from cmk.plugins.lib.memory import check_element


@dataclass(frozen=True)
class memory():
    total: int
    used: int


class Params(TypedDict):
    levels: SimpleLevelsConfigModel[float]


def parse_infoblox_bloxone_memory(string_table):
    return memory(*string_table[0])


def discovery_infoblox_bloxone_memory(section) -> DiscoveryResult:
    yield Service()


def check_infoblox_bloxone_memory(params, section) -> CheckResult:
    yield from check_element(
        label="Memory",
        used=int(section.used),
        total=int(section.total),
        levels=("perc_used", params["levels"]),
        create_percent_metric=True
    )


agent_section_infoblox_bloxone_memory = AgentSection(
    name="infoblox_bloxone_memory",
    parse_function=parse_infoblox_bloxone_memory,
    parsed_section_name="infoblox_bloxone_memory",
)

check_plugin_infoblox_bloxone_memory = CheckPlugin(
    name="infoblox_bloxone_memory",
    service_name="Memory",
    discovery_function=discovery_infoblox_bloxone_memory,
    check_function=check_infoblox_bloxone_memory,
    check_ruleset_name="memory_percentage_used",
    check_default_parameters=Params(levels=(70.0, 80.0))
)
