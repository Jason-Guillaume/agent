<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

const { $clicks, $clicksContext, $nav } = useSlideContext()
const step = computed(() => Number($clicks.value ?? 0))
const total = 4

function setStep(val: number) {
  $clicksContext.current = Math.max(0, Math.min(total, val))
}
function nextStep() {
  if (step.value < total) setStep(step.value + 1)
  else $nav.value?.next()
}
</script>

<template>
  <div class="w-full h-full grid grid-cols-12 gap-4 items-stretch select-none" @click.stop="nextStep">
    <!-- Main Blueprint Canvas -->
    <div class="col-span-9 arch-grid-bg relative p-3 flex flex-col cursor-pointer overflow-hidden">
      <div class="flex items-center justify-between px-1 mb-1">
        <span class="font-mono font-semibold tracking-widest text-slate-400" style="font-size: 9px">
          MODERN ARCHITECTURE · HARNESS + JSON PROTOCOL + EXECUTORS
        </span>
        <span
          class="font-mono px-2 py-0.5 rounded-full border transition-all duration-300"
          style="font-size: 9px"
          :class="step >= 4 ? 'bg-blue-600 text-white border-blue-600 font-bold' : 'bg-white text-slate-500 border-slate-200'"
        >
          {{ step >= 4 ? 'Modern Agent = Harness + LLM + Skills/RAG + MCP/CLI/UA' : '点击图面或按 → 推进' }}
        </span>
      </div>

      <svg viewBox="0 0 740 326" class="w-full flex-1 min-h-0" role="img" aria-label="现代 AI Agent 架构图">
        <defs>
          <marker id="aa3-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB" />
          </marker>
          <marker id="aa3-slate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569" />
          </marker>
          <marker id="aa3-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#16A34A" />
          </marker>
          <marker id="aa3-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#DC2626" />
          </marker>
          <filter id="aa3-sh" x="-10%" y="-10%" width="120%" height="130%">
            <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06" />
          </filter>
        </defs>

        <!-- Step 0: LLM Reasoning Engine (Left) -->
        <g filter="url(#aa3-sh)">
          <rect x="16" y="64" width="154" height="128" rx="12" fill="#0F172A" stroke="#2563EB" stroke-width="2" />
          <text x="93" y="88" text-anchor="middle" fill="#60A5FA" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 9px">LLM ENGINE</text>
          <text x="93" y="114" text-anchor="middle" fill="#FFFFFF" font-weight="800" style="font-size: 16px">推理大模型</text>
          <text x="93" y="134" text-anchor="middle" fill="#94A3B8" font-family="JetBrains Mono, monospace" style="font-size: 9.5px">stateless / token</text>
          <rect x="30" y="150" width="126" height="24" rx="6" fill="#1E293B" stroke="#3B82F6" style="stroke-opacity: 0.5" />
          <text x="93" y="166" text-anchor="middle" fill="#93C5FD" font-weight="600" style="font-size: 9.5px">
            {{ step === 0 ? '只读写文本 / 无执行权' : '仅输出结构化 JSON' }}
          </text>
        </g>

        <!-- Step 1: Bidirectional JSON Protocol Channel + Agent Harness (Center) -->
        <g class="svg-step" :style="{ opacity: step >= 1 ? 1 : 0.16 }">
          <!-- Top arrow: Orchestrator -> LLM (Context + Schema JSON) -->
          <path d="M 278 100 L 176 100" fill="none" stroke="#2563EB" stroke-width="1.9" :class="step >= 1 ? 'dash-flow-blue' : ''" marker-end="url(#aa3-blue)" />
          <rect x="180" y="75" width="94" height="19" rx="5" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1" />
          <text x="227" y="88" text-anchor="middle" fill="#1E40AF" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 8.5px">messages JSON</text>

          <!-- Bottom arrow: LLM -> Orchestrator (tool_call JSON) -->
          <path d="M 176 156 L 278 156" fill="none" stroke="#16A34A" stroke-width="1.9" :class="step >= 1 ? 'dash-flow-green' : ''" marker-end="url(#aa3-green)" />
          <rect x="180" y="162" width="94" height="19" rx="5" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1" />
          <text x="227" y="175" text-anchor="middle" fill="#166534" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 8.5px">tool_call JSON</text>

          <!-- JSON Mini Snippet Pill below channel -->
          <rect x="148" y="192" width="154" height="22" rx="6" fill="#0F172A" />
          <text x="225" y="206" text-anchor="middle" fill="#86EFAC" font-family="JetBrains Mono, monospace" style="font-size: 8px">{"tool":"cli","args":{...}}</text>

          <!-- Center: Agent Harness / Orchestrator -->
          <rect x="282" y="56" width="174" height="144" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="2" filter="url(#aa3-sh)" />
          <text x="369" y="80" text-anchor="middle" fill="#2563EB" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 9px">AGENT HARNESS</text>
          <text x="369" y="104" text-anchor="middle" fill="#0F172A" font-weight="800" style="font-size: 16px">主控编排器</text>
          <text x="369" y="122" text-anchor="middle" fill="#475569" font-family="JetBrains Mono, monospace" style="font-size: 9px">Loop · Router · Guardrail</text>

          <rect x="298" y="133" width="142" height="20" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
          <text x="369" y="146" text-anchor="middle" fill="#1E40AF" font-weight="600" style="font-size: 9px">解析校验 JSON · 状态管理</text>

          <rect x="298" y="159" width="142" height="20" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
          <text x="369" y="172" text-anchor="middle" fill="#1E40AF" font-weight="600" style="font-size: 9px">权限拦截 · 审批 · 回填</text>
        </g>

        <!-- Step 2: Context Engineering Layer (Memory / RAG / Skills) -->
        <g class="svg-step" :style="{ opacity: step >= 2 ? 1 : 0.16 }">
          <path d="M 369 202 L 369 232" fill="none" stroke="#16A34A" stroke-width="2" :class="step >= 2 ? 'dash-flow-green' : ''" marker-end="url(#aa3-green)" />
          <path d="M 340 232 L 340 202" fill="none" stroke="#16A34A" stroke-width="1.6" style="stroke-opacity: 0.65" />

          <rect x="196" y="236" width="332" height="74" rx="11" fill="#F0FDF4" stroke="#16A34A" stroke-width="1.6" filter="url(#aa3-sh)" />
          <text x="362" y="256" text-anchor="middle" fill="#15803D" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 9px">CONTEXT ENGINEERING · 知识与能力挂载</text>

          <g transform="translate(212, 266)">
            <rect width="94" height="32" rx="6" fill="#FFFFFF" stroke="#BBF7D0" />
            <text x="47" y="14" text-anchor="middle" fill="#166534" font-weight="700" style="font-size: 10px">Memory</text>
            <text x="47" y="26" text-anchor="middle" fill="#64748B" style="font-size: 8.5px">短期/长期记忆</text>
          </g>
          <g transform="translate(315, 266)">
            <rect width="94" height="32" rx="6" fill="#FFFFFF" stroke="#BBF7D0" />
            <text x="47" y="14" text-anchor="middle" fill="#166534" font-weight="700" style="font-size: 10px">RAG 向量库</text>
            <text x="47" y="26" text-anchor="middle" fill="#64748B" style="font-size: 8.5px">企业私有知识</text>
          </g>
          <g transform="translate(418, 266)">
            <rect width="94" height="32" rx="6" fill="#FFFFFF" stroke="#BBF7D0" />
            <text x="47" y="14" text-anchor="middle" fill="#166534" font-weight="700" style="font-size: 10px">Skills 技能包</text>
            <text x="47" y="26" text-anchor="middle" fill="#64748B" style="font-size: 8.5px">SOP / 规则模板</text>
          </g>
        </g>

        <!-- Step 3: Modern Executor Matrix (Right) -->
        <g class="svg-step" :style="{ opacity: step >= 3 ? 1 : 0.16 }">
          <!-- Connector lines from Harness to 4 modern executors -->
          <path d="M 456 96 C 492 96, 492 48, 526 48" fill="none" stroke="#DC2626" stroke-width="1.9" :class="step >= 3 ? 'dash-flow-red' : ''" marker-end="url(#aa3-red)" />
          <path d="M 456 116 C 492 116, 492 114, 526 114" fill="none" stroke="#DC2626" stroke-width="1.9" :class="step >= 3 ? 'dash-flow-red' : ''" marker-end="url(#aa3-red)" />
          <path d="M 456 140 C 492 140, 492 180, 526 180" fill="none" stroke="#2563EB" stroke-width="1.9" :class="step >= 3 ? 'dash-flow-blue' : ''" marker-end="url(#aa3-blue)" />
          <path d="M 456 160 C 492 160, 492 246, 526 246" fill="none" stroke="#2563EB" stroke-width="1.9" :class="step >= 3 ? 'dash-flow-blue' : ''" marker-end="url(#aa3-blue)" />

          <text x="626" y="14" text-anchor="middle" fill="#64748B" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 8.5px">EXECUTORS · 现代执行器</text>

          <!-- Executor 1: CLI / Sandbox -->
          <g transform="translate(530, 22)" filter="url(#aa3-sh)">
            <rect width="194" height="52" rx="9" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.4" />
            <text x="12" y="21" fill="#DC2626" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 8.5px">CLI / SANDBOX</text>
            <text x="182" y="21" text-anchor="end" fill="#B91C1C" font-weight="700" style="font-size: 8px">高危</text>
            <text x="12" y="40" fill="#0F172A" font-weight="700" style="font-size: 11.5px">终端命令 · 代码沙箱</text>
          </g>

          <!-- Executor 2: Browser / GUI (UA) -->
          <g transform="translate(530, 88)" filter="url(#aa3-sh)">
            <rect width="194" height="52" rx="9" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.4" />
            <text x="12" y="21" fill="#DC2626" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 8.5px">BROWSER / GUI (UA)</text>
            <text x="182" y="21" text-anchor="end" fill="#B91C1C" font-weight="700" style="font-size: 8px">高危</text>
            <text x="12" y="40" fill="#0F172A" font-weight="700" style="font-size: 11.5px">浏览器代理 · 键鼠接管</text>
          </g>

          <!-- Executor 3: MCP / API / Webhook -->
          <g transform="translate(530, 154)" filter="url(#aa3-sh)">
            <rect width="194" height="52" rx="9" fill="#FFFFFF" stroke="#2563EB" stroke-width="1.4" />
            <text x="12" y="21" fill="#2563EB" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 8.5px">MCP / API / WEBHOOK</text>
            <text x="12" y="40" fill="#0F172A" font-weight="700" style="font-size: 11.5px">标准协议 · 外部 SaaS</text>
          </g>

          <!-- Executor 4: FS / SQL / Sub-Agent (A2A) -->
          <g transform="translate(530, 220)" filter="url(#aa3-sh)">
            <rect width="194" height="52" rx="9" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3" />
            <text x="12" y="21" fill="#475569" font-weight="700" font-family="JetBrains Mono, monospace" style="font-size: 8.5px">FS / SQL / SUB-AGENT</text>
            <text x="12" y="40" fill="#0F172A" font-weight="700" style="font-size: 11.5px">文件 · 数据库 · A2A 子代理</text>
          </g>

          <!-- Return result caption -->
          <text x="626" y="294" text-anchor="middle" fill="#64748B" font-family="JetBrains Mono, monospace" style="font-size: 8.5px">↳ 执行结果打包为 tool_result JSON 回填</text>
        </g>
      </svg>

      <!-- Clickable Step Pills -->
      <div class="flex items-center justify-center gap-1.5 pt-1" @click.stop>
        <button
          v-for="i in 5"
          :key="i"
          type="button"
          class="px-2.5 py-0.5 rounded-full font-mono border cursor-pointer transition-all"
          style="font-size: 9.5px"
          :class="step === i - 1 ? 'bg-blue-600 text-white border-blue-600 font-bold' : step > i - 1 ? 'bg-blue-50 text-blue-700 border-blue-200' : 'bg-white text-slate-400 border-slate-200'"
          @click="setStep(i - 1)"
        >
          {{ ['0 LLM', '1 主控+JSON', '2 知识/技能', '3 现代执行器', '4 公式'][i - 1] }}
        </button>
      </div>
    </div>

    <!-- Right Editorial Summary Column -->
    <div class="col-span-3 flex flex-col justify-between py-2">
      <div>
        <div class="text-[13px] font-bold text-slate-900 leading-snug mb-3">
          现代 Agent 不再是“大模型直连工具”，而是由主控编排器调度。
        </div>
        <div class="space-y-2.5 text-[11px] border-t border-slate-200 pt-3">
          <div>
            <span class="font-mono font-bold text-blue-600 mr-1">JSON</span>
            <span class="text-slate-700">LLM 与主控通过结构化 JSON 双向解耦通信</span>
          </div>
          <div>
            <span class="font-mono font-bold text-emerald-600 mr-1">挂载</span>
            <span class="text-slate-700">Memory / RAG / Skills 动态注入上下文</span>
          </div>
          <div>
            <span class="font-mono font-bold text-red-600 mr-1">执行</span>
            <span class="text-slate-700">CLI、Browser/GUI (UA) 权限最高、风险最大</span>
          </div>
        </div>
        <div class="flex flex-wrap gap-1.5 mt-4">
          <span class="arch-tag">HARNESS</span>
          <span class="arch-tag">JSON RPC</span>
          <span class="arch-tag">CLI / UA</span>
          <span class="arch-tag">MCP / A2A</span>
        </div>
      </div>

      <div class="rounded-lg bg-blue-50/80 border-l-[3px] border-blue-600 px-3 py-2.5 text-[11px] text-slate-800 leading-relaxed">
        <strong>一句话：</strong>模型只管吐 JSON 决策，真正干活和守边界的是主控编排器与执行器。
      </div>
    </div>
  </div>
</template>
