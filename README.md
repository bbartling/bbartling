# Hi, I'm Ben Bartling 👋

HVAC controls engineer building open-source tools for smart buildings in **Python** and **Rust**: fault detection, functional testing, BACnet, and control sequences as code.

Founder of **Bens Software Solutions LLC** (Wisconsin, USA) — available for freelancing and consulting.

YouTube: [@TalkShopWithBen](https://www.youtube.com/@TalkShopWithBen) — BACnet stacks in Python and Rust, Normal Framework, vibe-coding your own dashboards, and HVAC troubleshooting.

Discord: [Join the Open-FDD & Smart Buildings Discord](https://discord.gg/qjT3w9y3pu) — started for Open-FDD, with channels across smart buildings and HVAC controls for technical folks asking and answering real technical questions. No salespeople or IoT/recruiter bots looking for work — technical collaboration only.

![Profile views](https://komarev.com/ghpvc/?username=bbartling&style=flat-square&color=blue&label=Profile+views)

**35** original public repositories · **336** stars across them

## Background

In the HVAC industry since 2008:

- **Field controls:** building automation programming, commissioning, building startup, and controls service as a field technician
- **Retro-commissioning:** point-to-point recommissioning of older control systems and functional testing of existing HVAC
- **Today:** software development for building optimization and grid flexibility

**Certifications:** Niagara AX and Niagara 4 (Cochrane Supply); formerly Certified Energy Manager (CEM) and Certified Measurement and Verification Professional (CMVP), Association of Energy Engineers

## My projects

| Project | Stars | What it does |
|---|---|---|
| [open-fdd](https://github.com/bbartling/open-fdd) | ⭐ 183 | Fault detection and diagnostics (FDD) for HVAC data, with rules and analytics driven by ASHRAE 223P |
| [niagara4-vibe-code-addict](https://github.com/bbartling/niagara4-vibe-code-addict) | ⭐ 63 | Niagara 4 optimization blocks |
| [py-bacnet-stacks-playground](https://github.com/bbartling/py-bacnet-stacks-playground) | ⭐ 20 | BACnet, IoT, and HVAC fault equation mini challenges in Python |
| [hvac-optimal-start-math-playground](https://github.com/bbartling/hvac-optimal-start-math-playground) | ⭐ 5 | Optimal-start math for HVAC, with Python learning material |
| [ECAM-resurrected](https://github.com/bbartling/ECAM-resurrected) | ⭐ 0 | Python port of the classic ECAM Excel add-in for energy charting and M&V |
| [demystifying-modelica-boptest-cdl](https://github.com/bbartling/demystifying-modelica-boptest-cdl) | ⭐ 0 | Hands-on EnergyPlus, OpenStudio, SciPy, Modelica, BOPTEST, and ASHRAE CDL tutorials ([YouTube series](https://youtu.be/x9L6it51Tdg)) |

## Normal Framework plugins

Apps I build for the [Normal Framework](https://github.com/normalframework) IoT platform:

| Plugin | Stars | What it does |
|---|---|---|
| [nf-open-fdd](https://github.com/normalframework/nf-open-fdd) | ⭐ 0 | Open-FDD fault detection as a Normal Framework plugin |
| [nf-hvac-functional-test](https://github.com/normalframework/nf-hvac-functional-test) | ⭐ 0 | Automated AHU functional testing, with an optional VAV max cooling airflow step |
| [boptest-sdk](https://github.com/normalframework/boptest-sdk) | ⭐ 0 | Run Normal Framework against BOPTEST building simulations, with EnergyPlus co-simulation through [alfalfa-energyplus-worker](https://github.com/normalframework/alfalfa-energyplus-worker) |

## Control sequences as code (CDL)

One control sequence written in CDL (ASHRAE 231), compiled to different building automation platforms:

| Project | Owner | Stars | What it does |
|---|---|---|---|
| [pybog](https://github.com/bbartling/pybog) | Me | ⭐ 17 | Build validated Niagara kitControl wire sheets from Python, heading toward CDL compilation |
| [obc](https://github.com/normalframework/obc) | Normal Framework | ⭐ 7 | OpenBuildingControls (CDL) to Normal Framework compiler |
| [open-control-engine](https://github.com/jscott3201/open-control-engine) | Justin Scott | ⭐ 8 | Deterministic Rust engine that runs CDL sequences |

## Open-source contributions

- **[BACpypes3](https://github.com/JoelBender/BACpypes3)** by Joel Bender: BACnet-to-RDF (semantic model) work, including fixes to RDF encoding of bit strings, arrays, and values ([#181](https://github.com/JoelBender/BACpypes3/pull/181), [#183](https://github.com/JoelBender/BACpypes3/pull/183)), typing every object node in the device graph ([#193](https://github.com/JoelBender/BACpypes3/pull/193)), optional network and router modeling ([#194](https://github.com/JoelBender/BACpypes3/pull/194), open), plus 223P scanning and mini device samples.
- Projects by others I fork and build on: [rusty-bacnet](https://github.com/jscott3201/rusty-bacnet) and [rusty-haystack](https://github.com/jscott3201/rusty-haystack) by Justin Scott, [bacnet-stack](https://github.com/bacnet-stack/bacnet-stack), and the [DIEF_BTS](https://github.com/cruiseresearchgroup/DIEF_BTS) building time-series dataset.

## Focus areas

- HVAC fault detection, retro-commissioning, and functional testing
- BACnet, Niagara, and Normal Framework integrations
- Semantic building models (ASHRAE 223P, Brick, Project Haystack, RDF)
- Control sequences as code (CDL)

## Tools

Python · Rust · SQL (DuckDB, TimescaleDB) · BACnet · Niagara 4 · Normal Framework · Docker
