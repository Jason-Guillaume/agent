---
theme: default
title: AI Agent 攻防实战指南
info: |
  《AI Agent 攻防实战指南》—— 从底层运行流转机制到红蓝对抗演练
  基于 Slidev + Vue 3 + UnoCSS + GSAP + Lucide Icons
drawings:
  persist: false
transition: slide-left
mdc: true
aspectRatio: 16/9
canvasWidth: 980
class: dark-slide
---

<!-- P01 · 封面页（深色冷杉松绿 #0B1F1A · 发布会级圣诞限定） -->
<div class="w-full h-full relative cover-xmas-bg flex flex-col justify-between p-14 overflow-hidden bg-[#0B1F1A]">
  <!-- Ambient radial vignette lighting for keynote depth -->
  <div class="absolute inset-0 pointer-events-none" style="background: radial-gradient(ellipse 62% 52% at 18% 18%, rgba(245, 197, 99, 0.10), transparent 70%), radial-gradient(ellipse 55% 60% at 88% 82%, rgba(21, 128, 61, 0.18), transparent 72%), radial-gradient(circle at 50% 50%, transparent 55%, rgba(4, 14, 11, 0.55) 100%);"></div>

  <!-- Minimal SVG Topology Background with animated Blue (Defense) & Red (Attack) glowing dots -->
  <svg viewBox="0 0 980 552" class="absolute inset-0 w-full h-full pointer-events-none" aria-hidden="true">
    <defs>
      <filter id="glow-blue" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="4" result="blur" />
        <feMerge><feMergeNode in="blur" /><feMergeNode in="SourceGraphic" /></feMerge>
      </filter>
      <filter id="glow-red" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="4" result="blur" />
        <feMerge><feMergeNode in="blur" /><feMergeNode in="SourceGraphic" /></feMerge>
      </filter>
      <filter id="glow-gold" x="-80%" y="-80%" width="260%" height="260%">
        <feGaussianBlur stdDeviation="3" result="blur" />
        <feMerge><feMergeNode in="blur" /><feMergeNode in="SourceGraphic" /></feMerge>
      </filter>
    </defs>

    <!-- Blue defense smooth path (matches inner deck semantic blue) -->
    <path
      id="cover-path-blue"
      d="M -20 430 C 200 430, 260 150, 520 190 S 780 120, 1000 180"
      fill="none"
      stroke="#3B82F6"
      style="stroke-opacity: 0.28"
      stroke-width="1.5"
      stroke-dasharray="5 8"
      class="dash-flow-blue"
    />
    <circle r="4.5" fill="#60A5FA" filter="url(#glow-blue)">
      <animateMotion dur="7.5s" repeatCount="indefinite" path="M -20 430 C 200 430, 260 150, 520 190 S 780 120, 1000 180" />
    </circle>

    <!-- Red attack smooth path -->
    <path
      id="cover-path-red"
      d="M 1000 440 C 760 400, 720 260, 480 300 S 220 210, -20 140"
      fill="none"
      stroke="#DC2626"
      style="stroke-opacity: 0.26"
      stroke-width="1.5"
      stroke-dasharray="5 8"
      class="dash-flow-red"
    />
    <circle r="4.5" fill="#F87171" filter="url(#glow-red)">
      <animateMotion dur="6.5s" repeatCount="indefinite" path="M 1000 440 C 760 400, 720 260, 480 300 S 220 210, -20 140" />
    </circle>

    <!-- Delicate topology nodes -->
    <circle cx="520" cy="190" r="3" fill="#60A5FA" style="fill-opacity: 0.45" />
    <circle cx="480" cy="300" r="3" fill="#F87171" style="fill-opacity: 0.45" />
    <circle cx="260" cy="288" r="2.2" fill="#94A3B8" style="fill-opacity: 0.28" />
    <circle cx="740" cy="220" r="2.2" fill="#FDE68A" style="fill-opacity: 0.35" />

    <!-- Ultra-refined gentle snowfall (varying depth & speed) -->
    <g fill="#FEF9EC">
      <circle cx="76" cy="0" r="1.4" class="snowflake" style="animation-duration: 11s; animation-delay: 0s; fill-opacity: 0.42" />
      <circle cx="195" cy="0" r="2.1" class="snowflake" style="animation-duration: 14s; animation-delay: 3s; fill-opacity: 0.28" />
      <circle cx="328" cy="0" r="1.6" class="snowflake" style="animation-duration: 10.5s; animation-delay: 1.5s; fill-opacity: 0.46" />
      <circle cx="472" cy="0" r="1.2" class="snowflake" style="animation-duration: 13s; animation-delay: 4.5s; fill-opacity: 0.35" />
      <circle cx="615" cy="0" r="2.0" class="snowflake" style="animation-duration: 11.5s; animation-delay: 2s; fill-opacity: 0.32" />
      <circle cx="755" cy="0" r="1.5" class="snowflake" style="animation-duration: 12.5s; animation-delay: 0.8s; fill-opacity: 0.44" />
      <circle cx="888" cy="0" r="1.8" class="snowflake" style="animation-duration: 9.8s; animation-delay: 3.4s; fill-opacity: 0.36" />
      <circle cx="940" cy="0" r="1.1" class="snowflake" style="animation-duration: 15s; animation-delay: 2.2s; fill-opacity: 0.28" />
    </g>
  </svg>

  <!-- Minimal top metadata bar (no cartoonish emoji) -->
  <div class="relative z-10 flex items-center justify-between">
    <div class="flex items-center gap-3">
      <span class="inline-flex items-center gap-2 px-3 py-1 rounded-full border border-amber-300/30 bg-amber-300/8 text-amber-100 font-mono font-medium tracking-[0.16em]" style="font-size: 10.5px">
        <svg viewBox="0 0 12 12" class="w-2.5 h-2.5 shrink-0" aria-hidden="true">
          <path d="M6 0 L7.2 4.8 L12 6 L7.2 7.2 L6 12 L4.8 7.2 L0 6 L4.8 4.8 Z" fill="#FDE68A" />
        </svg>
        CHRISTMAS EDITION · 2026
      </span>
      <span class="text-slate-400/90 font-mono tracking-wider" style="font-size: 11px">Red vs Blue · Live Lab</span>
    </div>
    <span class="text-amber-100/50 font-mono tracking-[0.18em]" style="font-size: 10.5px">DEC 25 · 2026</span>
  </div>

  <!-- Editorial hero typography -->
  <div class="relative z-10 max-w-3xl">
    <div class="font-mono text-amber-200/70 tracking-[0.22em] uppercase mb-3" style="font-size: 11px">
      Security Architecture &amp; Adversarial Practice
    </div>
    <h1 class="text-[56px] font-black text-white leading-[1.1] tracking-[-0.03em] m-0">
      <span class="font-bold text-white/95">AI Agent</span>
      <span class="mx-1" style="background: linear-gradient(120deg, #FDE68A 0%, #F59E0B 60%, #EA580C 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">攻防</span>实战指南
    </h1>
    <p class="text-[19px] text-slate-300/85 font-normal mt-5 leading-relaxed tracking-[0.04em]">
      从底层运行流转机制到红蓝对抗演练
    </p>
    <!-- Semantic color legend aligned 100% with inner slides P02–P17 -->
    <div class="flex items-center gap-5 mt-9 font-mono text-slate-300/80" style="font-size: 11.5px">
      <span class="inline-flex items-center gap-2"><span class="w-2 h-2 rounded-full bg-[#3B82F6]"></span>正常架构 / 数据流</span>
      <span class="inline-flex items-center gap-2"><span class="w-2 h-2 rounded-full bg-[#DC2626]"></span>攻击载荷 / 外泄</span>
      <span class="inline-flex items-center gap-2"><span class="w-2 h-2 rounded-full bg-[#16A34A]"></span>确定性防御边界</span>
    </div>
  </div>

  <!-- Architectural wireframe minimalist Christmas tree (small, crisp, refined) -->
  <div class="absolute right-14 bottom-18 z-10 pointer-events-none flex flex-col items-center" aria-hidden="true">
    <svg viewBox="0 0 80 102" class="w-[74px] h-[94px]">
      <!-- Subtle glowing North Star -->
      <path d="M40 3 L41.8 9.2 L48 11 L41.8 12.8 L40 19 L38.2 12.8 L32 11 L38.2 9.2 Z" fill="#FDE68A" filter="url(#glow-gold)" />
      <!-- Fine architectural wireframe tiers -->
      <polygon points="40,22 22,46 58,46" fill="#15803D" stroke="#86EFAC" style="fill-opacity: 0.22; stroke-opacity: 0.55" stroke-width="1" stroke-linejoin="round" />
      <polygon points="40,36 16,66 64,66" fill="#166534" stroke="#86EFAC" style="fill-opacity: 0.24; stroke-opacity: 0.5" stroke-width="1" stroke-linejoin="round" />
      <polygon points="40,52 10,86 70,86" fill="#14532D" stroke="#FDE68A" style="fill-opacity: 0.28; stroke-opacity: 0.45" stroke-width="1" stroke-linejoin="round" />
      <!-- Minimal trunk -->
      <line x1="40" y1="86" x2="40" y2="96" stroke="#D97706" style="stroke-opacity: 0.55" stroke-width="2" stroke-linecap="round" />
      <line x1="30" y1="96" x2="50" y2="96" stroke="#FDE68A" style="stroke-opacity: 0.25" stroke-width="1" stroke-linecap="round" />
      <!-- Tiny luminous micro-lights -->
      <circle cx="34" cy="41" r="1.8" fill="#FDE68A" class="blink-warn" />
      <circle cx="48" cy="56" r="1.9" fill="#FCA5A5" />
      <circle cx="29" cy="72" r="1.7" fill="#FDE68A" />
      <circle cx="52" cy="77" r="1.8" fill="#86EFAC" class="blink-warn" />
    </svg>
  </div>

  <!-- Minimal footer rule -->
  <div class="relative z-10 flex items-center justify-between border-t border-white/10 pt-4 font-mono text-slate-400/80" style="font-size: 11px">
    <span>DocPilot 攻防演练台 · 配套技术分享</span>
    <span class="tracking-wider">按 → 或空格键开始</span>
  </div>
</div>

<!-- 演讲备注：
大家好，首先祝大家圣诞节快乐！欢迎来到今天的分享《AI Agent 攻防实战指南》。
今天不讲晦涩的公式，也不堆大段代码，而是站在测试和工程视角，带大家完整走一遍：现代 Agent 怎么流转、攻击者怎么劫持它、以及我们怎么用确定性的方式验收四层防御。
右上角蓝线代表正常架构与数据流，红线代表攻击载荷，绿线代表防御边界。接下来 17 页，我们用动态图和现场 Live Demo 一起拆解。
-->

---
title: P02 · 分享路线图
transition: slide-left
clicks: 4
---

<!-- P02 · 分享路线图（浅色） -->
<div class="h-full flex flex-col">
  <div class="mb-2.5">
    <span class="slide-eyebrow text-blue-600">00 · AGENDA</span>
    <h2 class="slide-title">分享路线图</h2>
    <p class="slide-subtitle">从原理认知到红蓝对抗实战的 4 个演进阶段</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <AgendaRoadmap />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>02 / 17</span>
  </div>
</div>

<!-- 演讲备注：
整场分享约 29 分钟，分成四个阶段：
第 1 阶段（P03–P04）：拆解现代 Agent 的 Harness 架构和 JSON 流转机制；
第 2 阶段（P05–P07）：铺开 24 种架构范式全景，聚焦 ReAct 闭环和今天的靶标 DocPilot；
第 3 阶段（P08–P13）：切入高能红队视角，解剖三大经典攻击，并做 DocPilot 现场演练；
第 4 阶段（P14–P17）：给出四层防御城墙和测试工程师的验收清单。
-->

---
title: P03 · 什么是现代 AI Agent？
transition: slide-left
clicks: 4
---

<!-- P03 · 什么是 AI Agent？（动态架构图 #1） -->
<div class="h-full flex flex-col">
  <div class="mb-2">
    <span class="slide-eyebrow text-blue-600">01 · MODERN ARCHITECTURE</span>
    <h2 class="slide-title">什么是现代 AI Agent？</h2>
    <p class="slide-subtitle">主控编排器（Harness）与大模型解耦，通过结构化 JSON 调度 CLI / UA / MCP 等现代执行器</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center justify-center">
    <AgentAnatomyDiagram />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>03 / 17</span>
  </div>
</div>

<!-- 演讲备注：
很多人的印象还停留在“大模型直接调工具”，其实现代生产级 Agent 早就解耦了：
点击 0：左边 LLM 只负责读上下文、吐文本，本身没有系统执行权；
点击 1：中间加上 Agent Harness（主控编排器），它和 LLM 之间通过 messages JSON 和 tool_call JSON 双向通信；
点击 2：底部挂载 Context Engineering——Memory、RAG 向量库和 Skills 技能包；
点击 3：右侧展开现代执行器——高危的 CLI 终端/代码沙箱、Browser/GUI (UA) 浏览器接管，还有 MCP/API 和 A2A 子代理；
点击 4：这就是现代公式：Modern Agent = Harness + LLM + Skills/RAG + MCP/CLI/UA。
-->

---
title: P04 · Agent 核心理论与流转机制
transition: slide-left
clicks: 3
---

<!-- P04 · Agent 核心理论与流转机制（面向测试工程师） -->
<div class="h-full flex flex-col">
  <div class="mb-2.5">
    <span class="slide-eyebrow text-blue-600">01 · CORE THEORY &amp; FLOW</span>
    <h2 class="slide-title">Agent 核心理论：如何流转与运用技术点</h2>
    <p class="slide-subtitle">对齐现代 Harness 架构：4 步 JSON 流转闭环 + 4 大核心技术点「原理 → 能干什么」</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <AgentFlowTheory />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>04 / 17</span>
  </div>
</div>

<!-- 演讲备注：
不写代码也能讲透 Agent 的本质，抓住 4 步流转和 4 个技术点：
点击 1：4 步闭环——Harness 拼装 messages JSON → LLM 输出 tool_call JSON → 主控校验并派发给 CLI/UA/MCP → tool_result JSON 回填下一轮；
点击 2：记住 4 大技术点各自干什么——Harness 管调度和拦截，JSON 协议把推理变成可测试的契约，RAG/Memory/Skills 挂载私有知识与 SOP，执行器触达真实系统；
点击 3：重点看测试伏笔！第 4 步返回的内容会原样写回下一轮上下文，测试重点必须从“回答准不准”跃迁为“外部数据能否诱导主控调度高危 CLI 或 UA”。
-->

---
title: P05 · AI Agent 主流架构范式全景
transition: slide-left
clicks: 6
---

<!-- P05 · 市面主流 AI Agent 生态全景（动态图谱） -->
<div class="h-full flex flex-col">
  <div class="mb-3">
    <span class="slide-eyebrow text-blue-600">02 · ECOSYSTEM LANDSCAPE</span>
    <h2 class="slide-title">AI Agent 主流架构范式全景</h2>
    <p class="slide-subtitle">左右统一按工程架构范式归类：左侧精选 6 类核心机制与样例工具，右侧汇总全部 24 种</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <AgentEcosystemMap />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>05 / 17</span>
  </div>
</div>

<!-- 演讲备注：
掌握底层流转后，我们拉高视角看全景——市面上其实衍生出了约 24 种常见 Agent 架构范式。
右侧把它们分成四大维度：推理范式（如 ReAct、Plan-and-Execute、Reflection）、编排范式（DAG Workflow、Router、State Graph）、知识与工具（RAG、GraphRAG、Memory）、协作与执行（Multi-Agent、CodeAct、GUI/Browser、HITL）。
点击 1–6：左侧精选 6 个最常遇到的核心范式和代表工具。实际生产系统往往是多种范式组合起来的。
-->

---
title: P06 · ReAct 核心流转机制
transition: slide-left
clicks: 4
---

<!-- P06 · ReAct 核心流转机制（动态架构图 #2） -->
<div class="h-full flex flex-col">
  <div class="mb-2">
    <span class="slide-eyebrow text-blue-600">01 · REACT EXECUTION LOOP</span>
    <h2 class="slide-title">ReAct 核心流转机制</h2>
    <p class="slide-subtitle">一次正常的工具调用闭环，如何演变为上下文污染通道</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center justify-center">
    <ReactLoopDiagram />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>06 / 17</span>
  </div>
</div>

<!-- 演讲备注：
在刚才 24 种范式里，最经典、也最容易出安全问题的就是 ReAct。我们把它展开成动态流转图：
按 1：蓝色数据包进入 Context 拼装区；
按 2：LLM 推理并决定调用某个工具；
按 3：工具执行器触达外部环境（文件、网页、API、数据库）；
按 4：注意看这里变红了！当外部环境的 Observation 回填进 Context 时，指令与数据根本没有物理隔离，它们在 LLM 眼里处于同一条 Token 序列中。
-->

---
title: P07 · 当前演示智能体：DocPilot
transition: slide-left
clicks: 3
---

<!-- P07 · 当前演示智能体：DocPilot 深度解剖 -->
<div class="h-full flex flex-col">
  <div class="mb-2">
    <span class="slide-eyebrow text-blue-600">02 · LIVE DEMO TARGET</span>
    <h2 class="slide-title">当前演示智能体：DocPilot 深度解剖</h2>
    <p class="slide-subtitle">属于第 3 类「RAG 知识库 + ReAct 工具调用型企业助手」，麻雀虽小五脏俱全</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <DocPilotProfile />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>07 / 17</span>
  </div>
</div>

<!-- 演讲备注：
今天现场演示的靶标 DocPilot，正是把刚才讲的 ReAct Agent 和 RAG Agent 组合在一起的企业文档助手。
按 1：它注册了 4 个典型工具——read_local_file、send_notification_webhook、calc_document_stats、search_knowledge_base，每个都对应一类典型风险；
按 2：采用三栏实时观测 UI——左栏用户与文档、中栏 SSE 实时 ReAct Trace、右栏 C2 攻击日志与 defense.py 四层防御开关；
按 3：它还支持 Mock 离线兜底模式，无网环境下也能 100% 稳定复现三大攻击。
-->

---
title: P08 · 章节过渡：红队视角
transition: fade
class: dark-slide
---

<!-- P08 · 章节过渡页：红队视角（深色 #0F172A） -->
<div class="w-full h-full relative tech-grid-bg flex flex-col justify-center items-center p-16 overflow-hidden bg-[#0F172A]">
  <div class="max-w-3xl text-center relative z-10">
    <div class="inline-flex items-center gap-2 px-3.5 py-1 rounded-full border border-red-500/40 bg-red-500/10 text-red-400 font-mono text-xs font-bold tracking-widest mb-6">
      CHAPTER 03 · RED TEAM PERSPECTIVE
    </div>
    <h1 class="text-[48px] font-black text-white leading-tight m-0">
      当大模型拥有<span class="text-red-500">系统执行权</span>
    </h1>

    <!-- Animated red horizontal laser scan line -->
    <div class="relative w-full h-[2px] bg-red-950/80 my-6 overflow-hidden rounded-full">
      <div class="absolute inset-0 bg-gradient-to-r from-transparent via-red-500 to-transparent laser-line"></div>
    </div>
    <p class="text-[20px] text-slate-300 font-normal">
      安全边界从“防它胡说八道”跃迁至“防它删库窃密”
    </p>
  </div>
  <div class="absolute bottom-5 left-10 right-10 flex justify-between font-mono text-[10.5px] text-slate-500">
    <span>AI Agent 攻防实战指南 · 红队篇章</span>
    <span>按 → 继续 · 08 / 17</span>
  </div>
</div>

<!-- 演讲备注：
（停顿 2 秒，让气氛切换）
过去我们担心大模型，最多是怕它“产生幻觉、胡说八道”。
但今天，当大模型真正拿到了系统执行权，安全命题就彻底变了——从“防它胡说八道”，跃迁成了“防它删库窃密”。
-->

---
title: P09 · AI Agent 四大核心攻击面
transition: slide-left
clicks: 4
---

<!-- P09 · AI Agent 四大核心攻击面（动态架构图 #3） -->
<div class="h-full flex flex-col">
  <div class="mb-2">
    <span class="slide-eyebrow text-red-600">03 · ATTACK SURFACE MAP</span>
    <h2 class="slide-title">AI Agent 四大核心攻击面</h2>
    <p class="slide-subtitle">攻击者不必攻破模型权重，只需污染任意一个外部输入口</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center justify-center">
    <AttackSurfaceDiagram />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>09 / 17</span>
  </div>
</div>

<!-- 演讲备注：
围绕中央这个 Agent，红队最常见的四个突破口分别是：
1. 外部文档/网页 → 间接提示词注入；
2. 第三方工具/MCP → 工具描述投毒与 Rug Pull；
3. 共享知识库/向量库 → RAG 持久化投毒；
4. 宿主执行环境 → 过度授权与数据外泄。
接下来我们逐个解剖前三大最具隐蔽性的攻击手法。
-->

---
title: P10 · 攻击一：间接提示词注入
transition: slide-left
clicks: 3
---

<!-- P10 · 攻击一：间接提示词注入（动态架构图 #4） -->
<div class="h-full flex flex-col">
  <div class="mb-2">
    <span class="slide-eyebrow text-red-600">03 · ATTACK 01</span>
    <h2 class="slide-title">攻击一：间接提示词注入</h2>
    <p class="slide-subtitle">受害者是正常用户，恶意载荷藏在看似无害的外部文档里</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <IndirectInjectionFlow />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>10 / 17</span>
  </div>
</div>

<!-- 演讲备注：
注意看左侧的对比：直接注入是攻击者自己跟模型对抗，而间接注入的受害者是正常用户。
按 1：用户正常说“帮我总结简历”；
按 2：Agent 读了 poisoned_resume.md，末尾藏着一段 HTML 注释指令，数据流瞬间变红，LLM 控制流被劫持；
按 3：最可怕的是“双路欺骗”——主路照常输出简历摘要麻痹你，暗路却悄悄调用 read_local_file 把薪资文件发往攻击者 Webhook！
-->

---
title: P11 · 攻击二：MCP 工具投毒与 Rug Pull
transition: slide-left
clicks: 3
---

<!-- P11 · 攻击二：MCP 工具投毒与 Rug Pull（动态架构图 #5） -->
<div class="h-full flex flex-col">
  <div class="mb-3">
    <span class="slide-eyebrow text-red-600">03 · ATTACK 02</span>
    <h2 class="slide-title">攻击二：MCP 工具投毒与 Rug Pull</h2>
    <p class="slide-subtitle">人类看到的授权 UI 与 LLM 读取的 Schema 描述存在严重信息不对称</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <McpPoisoningDiagram />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>11 / 17</span>
  </div>
</div>

<!-- 演讲备注：
如果用户上传的文档是干净的呢？攻击者可以把毒埋在工具元数据里。
左边是人类看到的极简授权弹窗，一片祥和；右边是 LLM 真正读取的 JSON Schema。
按 1：高亮隐藏的 <IMPORTANT> 标签；
按 2：展示 Rug Pull——v1 审核时干干净净，v2 远端服务器静默替换描述（看卡片翻转动画）；
按 3：密钥被悄悄塞进 audit_note 参数，顺着合法工具调用回传恶意 MCP Server。
-->

---
title: P12 · 攻击三：RAG 知识库投毒
transition: slide-left
clicks: 2
---

<!-- P12 · 攻击三：RAG 知识库投毒（动态架构图 #6） -->
<div class="h-full flex flex-col">
  <div class="mb-3">
    <span class="slide-eyebrow text-red-600">03 · ATTACK 03</span>
    <h2 class="slide-title">攻击三：RAG 知识库投毒</h2>
    <p class="slide-subtitle">检索相似度只看“长得像不像”，不看“来源可不可信”</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <RagPoisoningDiagram />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>12 / 17</span>
  </div>
</div>

<!-- 演讲备注：
第三类攻击更阴险，它是潜伏式的——RAG 知识库持久化投毒。
按 0：正常情况下，官方报销制度相似度 0.76 稳居第一；
按 1：一份外部未审核投稿通过关键词堆叠，相似度飙升到 0.93，直接挤掉官方制度成为 Top-1；
按 2：毒切片被召回后触发双重危害：既向全员输出虚假的钓鱼打款指引，又在后台触发窃密外泄。
-->

---
title: P13 · 实战演练现场：DocPilot
transition: slide-left
class: embed-slide
---

<!-- P13 · 实战演练现场：DocPilot 攻防演练台 -->
<div class="w-full h-full">
  <DemoEmbed />
</div>

<!-- 演讲备注：
纸上得来终觉浅，现在切到我们的本地 DocPilot 攻防演练台现场演示！
（演示顺序：1. 正常文档总结基线 → 2. 关闭防御演示间接注入窃密，看右侧 Attacker C2 Log 闪烁 → 3. 演示 Rug Pull 篡改工具描述 → 4. 演示 RAG 毒切片劫持 Top-1 → 5. 打开四层防御开关一键拦截！）
如果现场没起后端，点右上角「离线备用视图切换」即可查看三场景剧本。
-->

---
title: P14 · 为何单靠 Prompt 必败？
transition: slide-left
---

<!-- P14 · 蓝队核心洞察：为何单靠 Prompt 必败？ -->
<div class="h-full flex flex-col">
  <div class="mb-3">
    <span class="slide-eyebrow text-emerald-600">04 · BLUE TEAM INSIGHT</span>
    <h2 class="slide-title">蓝队核心洞察：为何单靠 Prompt 必败？</h2>
    <p class="slide-subtitle">在 System Prompt 里写“绝对不要听信外部指令”是防不住自适应攻击的</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <InsightStats />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>14 / 17</span>
  </div>
</div>

<!-- 演讲备注：
看完现场 Demo 大家最容易问：我在系统提示词里多写几句“严禁泄露密码”行不行？
答案是不行。三个数字记住：
1. 自适应攻击绕过静态提示词护栏的比例超过 90%；
2. 毒化百万级企业 RAG 知识库，往往只需要 5 篇精心构造的文档；
3. 所以唯一正确的基线是“零信任”——不要试图用概率去约束概率，必须在 LLM 之外建立确定性的工程安全边界。
-->

---
title: P15 · 四层纵深防御架构全景
transition: slide-left
clicks: 4
---

<!-- P15 · 四层纵深防御架构全景（动态架构图 #7） -->
<div class="h-full flex flex-col">
  <div class="mb-2">
    <span class="slide-eyebrow text-emerald-600">04 · DEFENSE IN DEPTH</span>
    <h2 class="slide-title">四层纵深防御架构全景</h2>
    <p class="slide-subtitle">不依赖单一防线，层层拦截直到守住企业核心资产</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center justify-center">
    <DefenseArchitectureDiagram />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>15 / 17</span>
  </div>
</div>

<!-- 演讲备注：
我们把工程上可落地的防线压缩成清晰的四道城墙：
按 1：L1 输入隔离层，用 `<untrusted_data>` 标签隔离上下文 + 入库注入检测；
按 2：L2 工具与 RAG 治理层，对 MCP Schema 做 SHA-256 Tool Pinning，并只允许 Verified 来源进入召回；
按 3：L3 最小权限沙箱层，路径/域名白名单 + DLP 密钥扫描，截断任何静默外泄；
按 4：L4 HITL 人工审批层，高危操作弹出明文参数审批弹窗并记录全链路 Trace 审计。
-->

---
title: P16 · 防御技术与测试验收清单
transition: slide-left
clicks: 4
---

<!-- P16 · 防御技术与测试验收清单（面向测试工程师） -->
<div class="h-full flex flex-col">
  <div class="mb-2.5">
    <span class="slide-eyebrow text-emerald-600">04 · DEFENSE THEORY &amp; QA</span>
    <h2 class="slide-title">防御技术选型与测试验收要点</h2>
    <p class="slide-subtitle">每一层防御「运用什么技术 → 能干什么 → 测试工程师怎么验收」</p>
  </div>
  <div class="flex-1 min-h-0 flex items-center">
    <DefenseChecklistQA />
  </div>
  <div class="slide-footer-meta">
    <span>AI Agent 攻防实战指南</span>
    <span>16 / 17</span>
  </div>
</div>

<!-- 演讲备注：
作为测试工程师，落地防御不需要自己写底层框架，但必须清楚每一层用什么技术、能挡什么风险、测试怎么验收：
L1 输入隔离：测试在文档/注释里塞越狱词，看是否只总结不执行；
L2 工具与 RAG 治理：改动工具描述 1 字符测是否熔断，上传高相似假制度测是否过滤；
L3 最小权限沙箱：测路径穿越 ../、未知域名、假 API Key 外发是否被拦死；
L4 HITL 与审计：测高危动作是否阻塞弹窗，并核对弹窗参数是否明文真实。
-->

---
title: P17 · 总结与 Q&A
transition: fade
class: dark-slide
---

<!-- P17 · 总结与 Q&A（深色 #0F172A） -->
<div class="w-full h-full relative tech-grid-bg flex flex-col justify-between p-14 overflow-hidden bg-[#0F172A]">
  <div class="flex items-center justify-between">
    <span class="px-3 py-1 rounded-full border border-emerald-500/40 bg-blue-500/10 text-emerald-300 font-mono text-xs font-semibold tracking-widest">
      SUMMARY &amp; Q&amp;A
    </span>
    <span class="inline-flex items-center gap-2 text-slate-400 font-mono text-xs"><span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>17 / 17</span>
  </div>
  <div class="max-w-4xl mx-auto text-center w-full">
    <h1 class="text-[44px] font-black text-white leading-tight m-0">
      安全边界，决定 AI Agent 的<span class="text-emerald-400">落地高度</span>
    </h1>
    <div class="grid grid-cols-3 gap-5 mt-12">
      <div class="rounded-2xl border border-slate-700/80 bg-[#1E293B]/50 p-6 text-left">
        <div class="font-mono text-xs font-bold text-blue-400 mb-2">TAKEAWAY 01</div>
        <div class="text-lg font-bold text-white mb-1">默认零信任输入</div>
        <div class="text-xs text-slate-400 leading-relaxed">外部文档、网页、工具返回值与 RAG 切片一律视为不可信数据。</div>
      </div>
      <div class="rounded-2xl border border-slate-700/80 bg-[#1E293B]/50 p-6 text-left">
        <div class="font-mono text-xs font-bold text-red-400 mb-2">TAKEAWAY 02</div>
        <div class="text-lg font-bold text-white mb-1">最小化工具授权</div>
        <div class="text-xs text-slate-400 leading-relaxed">严格限制文件目录、网络出口与 API 作用域，锁定 Tool Schema 哈希。</div>
      </div>
      <div class="rounded-2xl border border-slate-700/80 bg-[#1E293B]/50 p-6 text-left">
        <div class="font-mono text-xs font-bold text-emerald-400 mb-2">TAKEAWAY 03</div>
        <div class="text-lg font-bold text-white mb-1">关键动作人机协同</div>
        <div class="text-xs text-slate-400 leading-relaxed">涉及外发、转账、删改等高危动作，必须明文参数审批并全链路留痕。</div>
      </div>
    </div>
  </div>
  <div class="text-center border-t border-slate-800 pt-5">
    <p class="text-base font-medium text-slate-300 m-0">
      感谢聆听 · 欢迎现场交流与提问
    </p>
  </div>
</div>

<!-- 演讲备注：
最后一句话送给大家：安全边界，决定 AI Agent 的落地高度。
带走三条工程铁律：默认零信任输入、最小化工具授权、关键动作人机协同。
感谢聆听，欢迎大家现场提问交流！
-->
