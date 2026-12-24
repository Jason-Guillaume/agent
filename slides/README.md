# 《AI Agent 攻防实战指南》动态 PPT（Slidev）

基于 **Slidev + Vue 3 + UnoCSS + GSAP + Lucide Icons** 构建的 **17 页**技术分享演示工程（面向测试工程师视角，强调运行流转、技术选型、攻防演练与防御验收），内置：
- **14 个自定义 Vue 组件**（含 11 个可点击/键盘分步推进的交互架构图、路线图、统计卡片与 DocPilot 实时嵌入容器）
- **发布会级圣诞限定封面（仅 `P01`）**：冷杉松绿夜空 + 建筑感线框圣诞树 + 柔和飘雪动效；`P02`–`P17` 统一 DocPilot 极简科技配色
- **1 页 DocPilot 攻防演练台实时内嵌页（`P13`）**（`http://127.0.0.1:8000`，含离线备用视图一键切换）
- **全局极细 3px 蓝 → 红 → 绿放映进度条**（封面与 Live Demo 页自动隐藏）

## 快速启动

```bash
# 1. 进入 slides 目录
cd slides

# 2. 安装依赖并启动本地演示服务
npm install && npm run dev
```

- **幻灯片主视图**：`http://localhost:3030/`
- **演讲者模式（含提词备注、下一页预览与计时器）**：`http://localhost:3030/presenter/`
- **全页总览视图**：`http://localhost:3030/overview/`

## 联动启动 DocPilot 演练台（P13 实时 Demo）

在另一个终端回到项目根目录启动后端：

```bash
cd ..
python3 app.py
```

启动后服务运行在 `http://127.0.0.1:8000`。若现场未启动后端，可直接点击 `P13` 右上角的 **「离线备用视图切换」** 按钮查看三场景演练剧本图。

## 导出 PDF 与构建静态站点

```bash
# 导出 PDF（需本机安装 playwright / chromium）
npm run export

# 构建静态部署包（输出至 dist/）
npm run build
```

## 目录结构

```text
slides/
├── slides.md                                  # 17 页主幻灯片文档 + 演讲备注
├── style.css                                  # 统一视觉变量、安全高度与动效样式
├── uno.config.ts                              # UnoCSS 主题配置
├── global-bottom.vue                          # 全局底部 3px 放映进度条
├── package.json                               # 依赖与脚本
└── components/
    ├── AgendaRoadmap.vue                      # P02 分享路线图（可点击跳转章节）
    ├── DemoEmbed.vue                          # P13 DocPilot 实时嵌入容器
    ├── InsightStats.vue                       # P14 蓝队核心洞察数字动效卡
    └── diagrams/
        ├── AgentAnatomyDiagram.vue            # P03 AI Agent 核心解剖图
        ├── AgentFlowTheory.vue                # P04 核心流转与 4 大技术点（测试视角）
        ├── ReactLoopDiagram.vue               # P05 ReAct 核心流转机制图
        ├── AgentEcosystemMap.vue              # P06 24 种 Agent 架构范式全景
        ├── DocPilotProfile.vue                # P07 当前演示智能体 DocPilot 深度解剖
        ├── AttackSurfaceDiagram.vue           # P09 四大核心攻击面拓扑图
        ├── IndirectInjectionFlow.vue          # P10 间接提示词注入劫持流
        ├── McpPoisoningDiagram.vue            # P11 MCP 工具投毒与 Rug Pull
        ├── RagPoisoningDiagram.vue            # P12 RAG 知识库持久化投毒
        ├── DefenseArchitectureDiagram.vue     # P15 四层纵深防御城墙全景图
        └── DefenseChecklistQA.vue             # P16 防御技术选型与测试验收要点
```
