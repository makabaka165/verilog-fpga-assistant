# Timing Closure

Use this reference when a Vivado timing or methodology report shows negative slack, hold violations, route-heavy paths, suspicious clock relationships, or timing exceptions that need review.

## First Response

Do not change RTL or XDC until the path is understood. Collect:

- clock name and period
- WNS/TNS for setup or WHS/THS for hold
- startpoint and endpoint
- path group
- logic levels
- route delay compared with logic delay
- fanout on high-delay control nets
- clock relationship
- related methodology, DRC, CDC, and clock interaction messages

Load `vivado-xdc-guidelines.md` only when the timing question involves clocks, generated clocks, IO delays, false paths, multicycle paths, async clock groups, or an XDC edit. For pure same-clock datapath closure, keep the analysis here.

## Classification

Common root causes:

- missing or incorrect clock constraints
- missing generated-clock definition
- external IO timing not modeled
- unrelated clocks treated as related, or related clocks incorrectly cut
- too much logic in one cycle
- wide mux, comparator, adder, or priority decode
- unregistered module boundary
- long combinational ready/valid feedback
- high-fanout reset, enable, or control signal
- route delay caused by placement spread or congestion
- unsafe CDC or reset release

## Preferred Fixes

Use hardware fixes before tool-strategy tweaks:

- add pipeline registers on long datapaths
- register inputs/outputs at module boundaries
- split wide combinational logic into stages
- reduce high fanout with registered/local enables when behavior allows it
- add or correct primary/generated clocks
- add IO delays from real external timing requirements
- declare async clock groups only when CDC handling exists
- use multicycle paths only when the protocol truly allows them

## Avoid

- Hiding real setup violations with false paths.
- Cutting whole clock domains before inspecting CDC structure.
- Adding broad wildcard exceptions.
- Pipelining data without matching valid/control alignment.
- Weakening constraints just to improve reported slack.

## Result Explanation Template

```text
Symptom: <slack/report issue>.
Classification: <constraint | RTL/datapath | CDC/reset | IO | route/congestion>.
Change: <RTL/XDC/tool change>.
Hardware reason: <why the change is valid>.
Verification: <command/report and result>.
Residual risk: <remaining warnings or assumptions>.
```
