# CheckMK Special Agent for Infoblox (Bloxone) appliances

## Requirements

- CheckMK >=2.3.0p1
- Configured "Server Metrics Connector" in Infoblox Dashboard with Basic Authentication

## How to use

- Install the mkp package in Checkmk. [HowTo](https://docs.checkmk.com/latest/en/mkps.html)
- Create a rule "Infoblox via WebAPI"
- Do a service discovery

## What is monitored

- CPU and Memory usage
- Service states and messages