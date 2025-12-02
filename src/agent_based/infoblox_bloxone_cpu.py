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
# <usage>
# <<<infoblox_bloxone_cpu:sep(124)>>>
# 5.67

import time
from dataclasses import dataclass

from cmk.plugins.lib.cpu_util import check_cpu_util
from cmk.agent_based.v2 import (
    AgentSection,
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    Service,
    get_value_store
)


@dataclass(frozen=True)
class cpu():
    usage: float


def parse_infoblox_bloxone_cpu(string_table):
    return cpu(*string_table[0])


def discovery_infoblox_bloxone_cpu(section) -> DiscoveryResult:
    yield Service()


def check_infoblox_bloxone_cpu(params, section) -> CheckResult:
    yield from check_cpu_util(
        util=float(section.usage),
        params=params,
        value_store=get_value_store(),
        this_time=time.time()
    )


agent_section_infoblox_bloxone_cpu = AgentSection(
    name="infoblox_bloxone_cpu",
    parse_function=parse_infoblox_bloxone_cpu,
    parsed_section_name="infoblox_bloxone_cpu",
)

check_plugin_infoblox_bloxone_cpu = CheckPlugin(
    name="infoblox_bloxone_cpu",
    service_name="CPU utilization",
    discovery_function=discovery_infoblox_bloxone_cpu,
    check_function=check_infoblox_bloxone_cpu,
    check_ruleset_name="cpu_utilization_os",
    check_default_parameters={"util": (80.0, 90.0)}
)
