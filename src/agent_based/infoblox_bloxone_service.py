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
# <name>|<state>|<severity>|<message>
# <<<infoblox_bloxone_service:sep(124)>>>
# dhcp|started|info|[]

from dataclasses import dataclass

from cmk.agent_based.v2 import (
    AgentSection,
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    Result,
    Service,
    State,

)


@dataclass(frozen=True)
class service():
    name: str
    state: str
    severity: str
    message: str


state_mapping = {
    "online": State.OK,
    "started": State.OK,
    "starting": State.WARN,
    "stopping": State.WARN,
    "stopped": State.CRIT,
    "error": State.CRIT,
    "warning": State.WARN,
    "degraded": State.CRIT
}


def parse_infoblox_bloxone_service(string_table):
    return [
        service(name, state, severity, message) for
        name, state, severity, message in string_table
    ]


def discovery_infoblox_bloxone_service(section) -> DiscoveryResult:
    for service in section:
        yield Service(item=service.name)


def check_infoblox_bloxone_service(item, section) -> CheckResult:
    service = next((sec for sec in section if item == sec.name), None)
    if not service:
        return
    state = state_mapping.get(service.state, State.UNKNOWN)
    yield Result(state=state, summary=f"State: {service.state}")
    yield Result(state=state, notice=f"Severity: {service.severity}, Message: {service.message}")


agent_section_infoblox_bloxone_service = AgentSection(
    name="infoblox_bloxone_service",
    parse_function=parse_infoblox_bloxone_service,
    parsed_section_name="infoblox_bloxone_service",
)

check_plugin_infoblox_bloxone_service = CheckPlugin(
    name="infoblox_bloxone_service",
    service_name="Service %s",
    discovery_function=discovery_infoblox_bloxone_service,
    check_function=check_infoblox_bloxone_service,
)
