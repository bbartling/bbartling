# Hi, I'm Ben Bartling 👋

HVAC controls engineer building open-source tools for smart buildings in **Python** and **Rust**: fault detection, functional testing, BACnet, and control sequences as code.

Founder of **Bens Software Solutions LLC** (Wisconsin, USA). I am currently pursuing smart-building research grants and am open to hourly consulting, as well as joining research projects on smart buildings, building optimization, fault detection and diagnostics, ASHRAE standards (223P semantic models, 231P CDL, Guideline 36), and grid-interactive controls.

YouTube: [@TalkShopWithBen](https://www.youtube.com/@TalkShopWithBen) — BACnet stacks in Python and Rust, Normal Framework, vibe-coding your own dashboards, and HVAC troubleshooting.

Discord: [Join the Open-FDD & Smart Buildings Discord](https://discord.gg/qjT3w9y3pu) — started for Open-FDD, with channels across smart buildings and HVAC controls for technical folks asking and answering real technical questions. No salespeople or IoT/recruiter bots looking for work — technical collaboration only.

Contact: **ben [at] benssoftwaresolutions.com** · Bens Software Solutions LLC, Wisconsin, USA

![Profile views](https://komarev.com/ghpvc/?username=bbartling&style=flat-square&color=blue&label=Profile+views)

**<!-- repos:count -->28<!-- /repos -->** original public repositories · **<!-- stars:total -->355<!-- /stars -->** stars across them

## Background

In the HVAC industry since 2008:

- **Field controls:** building automation programming, commissioning, building startup, and controls service as a field technician
- **Retro-commissioning:** point-to-point recommissioning of older control systems and functional testing of existing HVAC
- **Today:** software development for building optimization and grid flexibility

**Certifications:** Niagara AX and Niagara 4 (Cochrane Supply); formerly Certified Energy Manager (CEM) and Certified Measurement and Verification Professional (CMVP), Association of Energy Engineers

## My projects

| Project | Stars | What it does |
|---|---|---|
| [open-fdd](https://github.com/bbartling/open-fdd) | ⭐ <!-- stars:bbartling/open-fdd -->194<!-- /stars --> | Fault detection and diagnostics (FDD) for HVAC data, with rules and analytics driven by ASHRAE 223P |
| [niagara4-vibe-code-addict](https://github.com/bbartling/niagara4-vibe-code-addict) | ⭐ <!-- stars:bbartling/niagara4-vibe-code-addict -->65<!-- /stars --> | Niagara 4 optimization blocks |
| [py-bacnet-stacks-playground](https://github.com/bbartling/py-bacnet-stacks-playground) | ⭐ <!-- stars:bbartling/py-bacnet-stacks-playground -->21<!-- /stars --> | BACnet, IoT, and HVAC fault equation mini challenges in Python |
| [hvac-optimal-start-math-playground](https://github.com/bbartling/hvac-optimal-start-math-playground) | ⭐ <!-- stars:bbartling/hvac-optimal-start-math-playground -->7<!-- /stars --> | Optimal-start math for HVAC, with Python learning material |

## Normal Framework plugins

Apps I build for the [Normal Framework](https://github.com/normalframework) IoT platform:

| Plugin | Stars | What it does |
|---|---|---|
| [nf-open-fdd](https://github.com/normalframework/nf-open-fdd) | ⭐ <!-- stars:normalframework/nf-open-fdd -->1<!-- /stars --> | Open-FDD fault detection as a Normal Framework plugin |
| [nf-hvac-functional-test](https://github.com/normalframework/nf-hvac-functional-test) | ⭐ <!-- stars:normalframework/nf-hvac-functional-test -->1<!-- /stars --> | Automated AHU functional testing, with an optional VAV max cooling airflow step |
| [boptest-sdk](https://github.com/normalframework/boptest-sdk) | ⭐ <!-- stars:normalframework/boptest-sdk -->1<!-- /stars --> | Run Normal Framework against BOPTEST building simulations, with EnergyPlus co-simulation through [alfalfa-energyplus-worker](https://github.com/normalframework/alfalfa-energyplus-worker) |

## Control sequences as code (CDL)

One control sequence written in CDL (ASHRAE 231), compiled to different building automation platforms:

| Project | Owner | Stars | What it does |
|---|---|---|---|
| [pybog](https://github.com/bbartling/pybog) | Me | ⭐ <!-- stars:bbartling/pybog -->23<!-- /stars --> | Compile ASHRAE CDL sequences written in Modelica into validated Niagara kitControl wire sheets · [AI CDL benchmark](https://github.com/bbartling/pybog/blob/develop/research/ai-modelica-bench/results/REPORT.md) |
| [obc](https://github.com/normalframework/obc) | Normal Framework | ⭐ <!-- stars:normalframework/obc -->8<!-- /stars --> | OpenBuildingControls (CDL) to Normal Framework compiler |
| [open-control-engine](https://github.com/jscott3201/open-control-engine) | Justin Scott | ⭐ <!-- stars:jscott3201/open-control-engine -->9<!-- /stars --> | Deterministic Rust engine that runs CDL sequences |
| [open-building-twin](https://github.com/bbartling/open-building-twin) | Me | ⭐ <!-- stars:bbartling/open-building-twin -->3<!-- /stars --> | EnergyPlus digital twin for physics-based fault detection: compare what a building should do with what it measures, with a React viewer, external controllers and IoT adapters over HTTP (started as the Modelica, BOPTEST and CDL [YouTube series](https://youtu.be/x9L6it51Tdg)) |

## Open-source contributions

- **[BACpypes3](https://github.com/JoelBender/BACpypes3)** by Joel Bender: wrote the README and beginner SHACL walkthrough for the [BACnet site scan to RDF sample](https://github.com/JoelBender/BACpypes3/tree/main/samples/bacnet-rdf), a read-only BACnet/IP scan that writes CSV tables and an RDF graph in ASHRAE's `bacnet.ttl` data model, then uses SHACL to flag missing or blank point names, descriptions, and units ([#213](https://github.com/JoelBender/BACpypes3/pull/213), [#254](https://github.com/JoelBender/BACpypes3/pull/254), shipped in v0.3.0). Also RDF encoding fixes for bit strings, arrays, and values ([#181](https://github.com/JoelBender/BACpypes3/pull/181), [#183](https://github.com/JoelBender/BACpypes3/pull/183)), typing every object node in the device graph ([#193](https://github.com/JoelBender/BACpypes3/pull/193)), optional network and router modeling ([#194](https://github.com/JoelBender/BACpypes3/pull/194), open), plus 223P scanning and mini device samples.
- Projects by others I fork and build on: [rusty-bacnet](https://github.com/jscott3201/rusty-bacnet) and [rusty-haystack](https://github.com/jscott3201/rusty-haystack) by Justin Scott, [bacnet-stack](https://github.com/bacnet-stack/bacnet-stack), and the [DIEF_BTS](https://github.com/cruiseresearchgroup/DIEF_BTS) building time-series dataset.

## Field guides & study notes

- [Certified Energy Manager (CEM) — Sample 26-Week Study Guide](https://gist.github.com/bbartling/73f280afa85f7c5d9fc98088e1014088) — Calculation-first 26-week AEE CEM/EMIT prep roadmap with 112 core equations, HVAC control-volume balance drills, and worked answers.
- [BACpypes3 Shell Field Troubleshooting Cheat Sheet](https://gist.github.com/bbartling/bb08c2f81fa4e6189d608fac1f7fef73) — Beginner-friendly BACnet/IP troubleshooting from Linux using BACpypes3 directly on a BAS network to verify devices, routers, BBMDs, and points.

## Focus areas

- HVAC fault detection, retro-commissioning, and functional testing
- BACnet, Niagara, and Normal Framework integrations
- Semantic building models (ASHRAE 223P, Brick, Project Haystack, RDF)
- Control sequences as code (CDL)

## Tools

Python · Rust · SQL (DuckDB, TimescaleDB) · BACnet · Niagara 4 · Normal Framework · Docker
