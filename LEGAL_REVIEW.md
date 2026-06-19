# verilog-fpga-assistant 清理版合规审查

审查日期：2026-06-19

审查对象：`github-open-source/verilog-fpga-assistant`

## 结论

当前版本可以作为低风险开源 skill 仓库发布。

主要原因：

- 原始安装版没有被修改。
- skill 放在仓库内 `skill/verilog-fpga-assistant/`，只有用户复制到本地 skills 目录后才会被 Codex 识别。
- 已补充 Apache-2.0 `LICENSE`、`NOTICE`、`ATTRIBUTIONS.md` 和发布草案 README。
- 已删除 `GateFlow-style flows`、`Other public Verilog/SystemVerilog skills` 等无法清楚归因的来源表述。
- 已将 `lowrisc-style-adapted.md` 替换为中性的 `rtl-style-guidelines.md`，并在 `ATTRIBUTIONS.md` 中说明 lowRISC 仅作为风格启发。
- AMD/Xilinx 文档仅作为核验工具行为的参考方向，不复制正文、表格、图片、截图或章节结构。
- skill 主入口和 references 均使用独立撰写的工程流程表述。

该判断是工程合规风险评估，不构成法律意见。

## 来源与版权处理

### AMD/Xilinx Vivado 文档

风险等级：低到中等。

处理结果：

- 保留 Vivado/XDC/timing 等术语，因为这些是工具链和工程语境必需。
- 保留官方文档族名称作为参考方向。
- 不复制 UG901、UG903、UG906、UG949 或 AMD docs 的正文、表格、图片、章节结构。
- 添加非官方声明和商标说明。
- 不包含 vendor primitive 的官方示例复制；如未来需要 primitive 示例，应重新编写最小原创示例并链接官方说明。

剩余风险：

- 如果未来继续扩写 Vivado 细节，需要坚持“自己总结 + 链接官方文档”的方式。

### lowRISC Style Guides

风险等级：低。

处理结果：

- 删除带有直接改编暗示的文件名 `lowrisc-style-adapted.md`。
- 新增原创表述的 `rtl-style-guidelines.md`。
- 在 `ATTRIBUTIONS.md` 和 `NOTICE` 中保留 lowRISC 来源、许可证链接和使用说明。

剩余风险：

- 如果未来引入 lowRISC 原文，需要按 CC BY 4.0 要求保留明确 attribution、许可证链接和修改说明。

### GateFlow / 其他公开 Skill

风险等级：低。

处理结果：

- 删除无法确认具体来源和许可证的 `GateFlow-style flows` 表述。
- 删除笼统的 `Other public Verilog/SystemVerilog skills` 表述。
- 在 `ATTRIBUTIONS.md` 和 `NOTICE` 中声明没有故意包含第三方 skill 文本。

剩余风险：

- 如果后续从具体开源 skill 移植结构或文字，需要单独补许可证和来源说明。

### 示例 RTL 代码

风险等级：低。

处理结果：

- 常见 RTL 片段已作为项目内原创示例重写。
- 示例只表达通用硬件模式，不依赖第三方专有实现。

剩余风险：

- 复杂 IP 模块或 vendor primitive 示例不应直接从官方文档复制。

## 发布前建议

正式 GitHub 发布前建议：

1. 保留 `LICENSE`、`NOTICE`、`ATTRIBUTIONS.md` 和非官方声明。
2. 再次确认发布说明不暗示 AMD/Xilinx、lowRISC 或第三方 skill 项目背书。
3. 再次搜索 `adapted`、`GateFlow`、`Other public`、`UG901`、`UG903`、`UG906`、`UG949`、`copied`、`official document`，确认只保留历史说明、合规边界或 attribution。
4. 如后续新增示例工程，避免提交 Vivado 生成物、bitstream、官方图片、官方表格或 vendor 文档摘录。
