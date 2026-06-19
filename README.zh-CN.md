<p align="right">
  <a href="README.md">English</a> | <strong>简体中文</strong>
</p>

<div align="center">

# Verilog FPGA Assistant

**面向 Vivado 工作流的 Verilog/SystemVerilog FPGA 设计、验证、约束与时序分析 Skill。**

![Skill](https://img.shields.io/badge/Skill-Verilog%20FPGA%20Assistant-2563eb)
![RTL](https://img.shields.io/badge/RTL-Verilog%20%2F%20SystemVerilog-0f766e)
![Vivado](https://img.shields.io/badge/Vivado-Oriented-8b5cf6)
![License](https://img.shields.io/badge/License-Apache--2.0-111827)

</div>

## 项目简介

Verilog FPGA Assistant 是一个本地 Skill，用于辅助 AI Agent 完成 FPGA 工程中的 RTL 编写、审查、仿真验证、XDC 约束、Vivado 报告分析和时序问题定位。

它的重点不是“生成一段能看起来像 Verilog 的代码”，而是让 Agent 按硬件工程流程工作：先澄清时钟、复位、接口、位宽、CDC 和目标器件，再编写或修改 RTL，随后给出验证依据、约束理由、工具检查结果和剩余风险。

## 核心能力

| 方向 | Skill 关注点 |
| --- | --- |
| 需求澄清 | 时钟、复位、接口、位宽、吞吐、延迟、目标板卡/器件、CDC 假设 |
| RTL 编写/审查 | 可综合写法、显式位宽、复位行为、FSM/数据通路清晰度、综合安全性 |
| Testbench | 自检测试、超时保护、复位测试、边界条件、scoreboard、PASS/FAIL 标准 |
| XDC 约束 | 主时钟、派生时钟、IO 约束、CDC 意图、合理的 timing exception |
| Vivado/XSim 报告 | 仿真日志、综合消息、DRC、Methodology、Utilization、CDC、Timing Summary |
| 时序闭环 | 先分类路径原因，再决定 RTL、XDC 或实现策略修复 |

## 安装

克隆仓库：

```powershell
git clone https://github.com/makabaka165/verilog-fpga-assistant.git
cd verilog-fpga-assistant
```

把可安装的 skill 文件夹复制到本地 Codex skills 目录：

```powershell
Copy-Item -Recurse skill/verilog-fpga-assistant "$env:USERPROFILE\.codex\skills\verilog-fpga-assistant"
```

可安装目录结构：

```text
skill/verilog-fpga-assistant/
  SKILL.md
  agents/openai.yaml
  references/
```

## 使用方式

审查 RTL：

```text
Use the verilog-fpga-assistant skill to review this Verilog module for synthesis safety, reset behavior, CDC risk, and testbench gaps.
```

实现 FPGA 模块：

```text
Use verilog-fpga-assistant to implement this FPGA block.
Before writing RTL, list clocks, resets, interfaces, parameters, latency assumptions, CDC handling, and verification strategy.
```

分析约束和时序报告：

```text
Use verilog-fpga-assistant to analyze these XDC constraints and Vivado timing reports.
Classify timing paths before proposing RTL or constraint changes.
```

## 工作流

```mermaid
flowchart LR
  R[需求澄清] --> A[架构/硬件计划]
  A --> RTL[RTL 编写或审查]
  RTL --> V[自检验证]
  V --> C[XDC 与 CDC 审查]
  C --> X[Vivado/XSim 证据]
  X --> T[时序路径分类]
  T --> H[工程交付摘要]
```

对于非平凡 FPGA 任务，Skill 会引导 Agent 输出：

- RTL 修改前的硬件计划；
- 与项目语言和风格一致的可综合 RTL；
- 自检 testbench 思路和 PASS/FAIL 标准；
- 带硬件理由的 XDC 约束解释；
- 可用时对 Vivado/XSim 报告进行解释；
- 修改前的时序根因分类；
- 未运行检查、剩余风险和后续验证建议。

## 仓库结构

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

## 设计边界

- 这个 Skill 不能替代仿真、综合、实现、时序收敛、CDC 检查、DRC、Methodology 检查或板级 signoff。
- timing exception 必须对应真实硬件语义，不能用来掩盖真实时序问题。
- 板级可用性仍然需要真实 pin 约束、IOSTANDARD、电压兼容性、配置设置和外部 IO timing。
- Vivado 的精确行为、XDC 语义、器件细节应以对应厂商文档为准。

## 校验状态

可安装 skill 文件夹已通过标准 skill 校验：

```text
Skill is valid!
```

## 合规说明

本项目为独立撰写，不隶属于 AMD/Xilinx、lowRISC 或任何第三方 Skill 项目，也未获得其背书或赞助。产品名和项目名仅用于兼容性、归因和技术语境说明。

详见 [ATTRIBUTIONS.md](ATTRIBUTIONS.md)、[NOTICE](NOTICE) 和 [LEGAL_REVIEW.md](LEGAL_REVIEW.md)。

## 许可证

Apache License 2.0。详见 [LICENSE](LICENSE)。

