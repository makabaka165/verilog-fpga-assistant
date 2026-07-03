<p align="right">
  <a href="README.md">English</a> | <strong>简体中文</strong>
</p>

<div align="center">

# Verilog FPGA Assistant

**面向 Vivado Verilog/SystemVerilog FPGA 工作流的单助手 Codex Skill。**

![Skill](https://img.shields.io/badge/Skill-Verilog%20FPGA%20Assistant-2563eb)
![Mode](https://img.shields.io/badge/Mode-Single%20Agent-0f766e)
![Vivado](https://img.shields.io/badge/Vivado-Oriented-8b5cf6)
![License](https://img.shields.io/badge/License-Apache--2.0-111827)

</div>

## 这个 Skill 适合做什么？

Verilog FPGA Assistant 是一个紧凑的 FPGA assistant skill：适合日常 RTL、testbench、XDC、Vivado/XSim 报告和时序分析任务，默认由单个 agent 直接完成。

它的目标是让 AI Agent 更像 FPGA 工程师一样工作：先分类任务分支，收集硬件事实，只加载相关 reference，再对产物执行实现/审查/调试，最后报告已经验证的证据、没有运行的检查、假设和剩余风险。

适用场景：

| 分支 | 典型任务 |
| --- | --- |
| RTL 实现 | counter、PWM、FSM、UART/SPI 风格模块、FIFO、ready/valid slice、synchronizer |
| RTL 审查 | 综合安全、复位行为、CDC 风险、位宽问题、RAM/DSP 推断 |
| Testbench | 自检测试、timeout guard、scoreboard、复位和边界条件覆盖 |
| 约束 | XDC 主时钟、派生时钟、IO timing、clock group、false/multicycle path 审查 |
| Vivado 报告 | XSim log、综合 warning、utilization、DRC、methodology、timing summary |
| 时序调试 | 先分类 timing path，再提出 RTL 或 XDC 修改 |

如果任务需要明确的 AI 硬件角色、handoff packet、evidence ledger、Orchestrator 仲裁或 release-grade 团队流程，请使用 [fpga-multi-agent-team](https://github.com/makabaka165/fpga-multi-agent-team)。

## 安装

克隆仓库：

```powershell
git clone https://github.com/makabaka165/verilog-fpga-assistant.git
cd verilog-fpga-assistant
```

把可安装 skill 文件夹复制到 Codex skills 目录。

PowerShell：

```powershell
$dest = "$env:USERPROFILE\.codex\skills\verilog-fpga-assistant"
Remove-Item -Recurse -Force $dest -ErrorAction SilentlyContinue
Copy-Item -Recurse skill/verilog-fpga-assistant $dest
```

Bash：

```bash
mkdir -p ~/.codex/skills
rm -rf ~/.codex/skills/verilog-fpga-assistant
cp -R skill/verilog-fpga-assistant ~/.codex/skills/
```

可安装目录：

```text
skill/verilog-fpga-assistant/
  SKILL.md
  agents/openai.yaml
  references/
```

## 使用方式

让 Codex 或兼容 agent 按名称使用该 skill：

```text
Use verilog-fpga-assistant to implement a parameterized PWM module.
Before writing RTL, list clocks, resets, interfaces, widths, assumptions, and verification strategy.
```

审查 RTL：

```text
Use verilog-fpga-assistant to review this Verilog module for synthesis safety,
reset behavior, CDC risk, timing risk, and testbench gaps.
```

分析约束和时序报告：

```text
Use verilog-fpga-assistant to analyze these XDC constraints and Vivado timing reports.
Classify failing paths before proposing RTL or constraint changes.
```

## 运行输出契约

对于非平凡 FPGA 任务，该 skill 会引导 agent 报告：

- `Branch`：主任务分支和次级分支。
- `Hardware facts`：时钟、复位、接口、位宽、CDC、目标假设和会改变硬件行为的未知项。
- `Artifacts`：修改或建议的 RTL/testbench/XDC/report 工作，以及集成说明。
- `Evidence`：实际运行的检查、没有运行的检查和原因。
- `Residual risk`：未验证行为和下一步工程检查。

## 工作流

```mermaid
flowchart LR
  B[分类任务分支] --> F[收集硬件事实]
  F --> P[规划硬件意图]
  P --> R[加载相关 reference]
  R --> A[实现、审查或调试]
  A --> V[用可用检查验证]
  V --> H[交付证据和风险]
```

## 仓库内容

```text
.
|-- README.md
|-- README.zh-CN.md
|-- LICENSE
|-- NOTICE
|-- ATTRIBUTIONS.md
|-- LEGAL_REVIEW.md
`-- skill/
    `-- verilog-fpga-assistant/
        |-- SKILL.md
        |-- agents/
        |   `-- openai.yaml
        `-- references/
            |-- rtl-style-guidelines.md
            |-- vivado-rtl-guidelines.md
            |-- vivado-xdc-guidelines.md
            |-- timing-closure.md
            |-- rtl-patterns.md
            |-- testbench-patterns.md
            `-- vivado-mcp-workflow.md
```

## 校验状态

当前版本已按 Codex skill 包进行检查：

```text
quick_validate.py: passed
agents/openai.yaml: parsed successfully
```

开发过程中也用 Vivado 2024.2 对一个小型 PWM 样例做过 smoke test：

```text
XSim behavioral simulation: PASS
Vivado synthesis: completed with 0 errors and 0 critical warnings
Implementation / bitstream: not run
```

板级就绪仍然需要真实板卡约束、pin 位置、I/O standard、configuration voltage、必要的 external I/O timing，以及 post-implementation timing/DRC/methodology 证据。

## 设计边界

- 这个 skill 不能替代仿真、综合、实现、时序收敛、CDC review、DRC、methodology review 或板级 signoff。
- Timing exception 必须对应真实硬件语义，不能用来隐藏 failing path。
- 工具证据类结论应来自实际 log 或 report；没有运行的检查必须保持 unverified。
- Vivado 精确行为、XDC 语义、时序分析和器件细节应以厂商文档为准。

## 合规说明

本项目为独立撰写，不隶属于 AMD/Xilinx、lowRISC 或任何第三方 Skill 项目，也未获得其背书或赞助。产品名和项目名仅用于兼容性、归因和技术语境说明。

详见 [ATTRIBUTIONS.md](ATTRIBUTIONS.md)、[NOTICE](NOTICE) 和 [LEGAL_REVIEW.md](LEGAL_REVIEW.md)。

## 许可证

Apache License 2.0。详见 [LICENSE](LICENSE)。
