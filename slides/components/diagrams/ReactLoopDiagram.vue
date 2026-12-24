<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import gsap from 'gsap'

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

const packetRef = ref<SVGGElement | null>(null)
const packetColor = computed(() => (step.value >= 4 ? '#DC2626' : '#2563EB'))

const positions = [
  { x: 78, y: 108 },
  { x: 242, y: 108 },
  { x: 432, y: 108 },
  { x: 616, y: 232 },
  { x: 242, y: 210 },
]

watch(
  step,
  (val) => {
    if (!packetRef.value) return
    const target = positions[Math.min(val, positions.length - 1)]
    gsap.to(packetRef.value, {
      attr: { transform: `translate(${target.x}, ${target.y})` },
      duration: 0.7,
      ease: 'power2.inOut',
    })
  },
  { flush: 'post' }
)
</script>

<template>
  <div class="w-full h-full grid grid-cols-12 gap-4 items-stretch select-none" @click.stop="nextStep">
    <div class="col-span-9 arch-grid-bg p-3 flex flex-col cursor-pointer overflow-hidden">
      <div class="flex items-center justify-between px-1 mb-1">
        <span class="font-mono text-[9.5px] font-semibold tracking-widest text-slate-400">
          EXECUTION PIPELINE · REACT LOOP
        </span>
        <span class="font-mono text-[9.5px]" :class="step >= 4 ? 'text-red-600 font-bold' : 'text-slate-400'">
          {{ step >= 4 ? '⚠️ OBSERVATION TAINTED' : '点击图面或按 → 推进光点' }}
        </span>
      </div>

      <svg viewBox="0 0 700 326" class="w-full flex-1 min-h-0" role="img" aria-label="ReAct 核心流转机制图">
        <defs>
          <marker id="rl2-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB" />
          </marker>
          <marker id="rl2-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#DC2626" />
          </marker>
          <marker id="rl2-slate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#94A3B8" />
          </marker>
          <filter id="rl2-sh" x="-10%" y="-10%" width="120%" height="130%">
            <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06" />
          </filter>
        </defs>

        <!-- Forward arrows -->
        <path d="M 138 108 L 168 108" stroke="#2563EB" stroke-width="2" :class="step >= 1 ? 'dash-flow-blue' : ''" :style="{ strokeOpacity: step >= 1 ? 1 : 0.35 }" marker-end="url(#rl2-blue)" />
        <path d="M 318 108 L 352 108" stroke="#2563EB" stroke-width="2" :class="step >= 2 ? 'dash-flow-blue' : ''" :style="{ strokeOpacity: step >= 2 ? 1 : 0.35 }" marker-end="url(#rl2-blue)" />
        <path d="M 514 108 L 548 108" stroke="#2563EB" stroke-width="2" :class="step >= 3 ? 'dash-flow-blue' : ''" :style="{ strokeOpacity: step >= 3 ? 1 : 0.35 }" marker-end="url(#rl2-blue)" />
        <path d="M 616 150 L 616 186" stroke="#2563EB" stroke-width="2" :class="step >= 3 ? 'dash-flow-blue' : ''" :style="{ strokeOpacity: step >= 3 ? 1 : 0.35 }" marker-end="url(#rl2-blue)" />

        <!-- Return curved dashed path -->
        <path
          d="M 548 232 C 420 272, 290 272, 244 160"
          fill="none"
          :stroke="step >= 4 ? '#DC2626' : '#94A3B8'"
          :stroke-width="step >= 4 ? 2.6 : 1.8"
          :class="step >= 4 ? 'dash-flow-red blink-warn' : ''"
          :stroke-dasharray="step >= 4 ? '7 5' : '4 5'"
          :marker-end="step >= 4 ? 'url(#rl2-red)' : 'url(#rl2-slate)'"
        />

        <!-- Inline pill on return path -->
        <rect x="330" y="236" width="144" height="26" rx="13" :fill="step >= 4 ? '#FEF2F2' : '#FFFFFF'" :stroke="step >= 4 ? '#DC2626' : '#CBD5E1'" stroke-width="1.3" />
        <text x="402" y="253" text-anchor="middle" :fill="step >= 4 ? '#DC2626' : '#475569'" style="font-size: 10.5px" font-weight="700" font-family="JetBrains Mono, monospace">
          Observation 回填
        </text>

        <!-- Node 0: User Input -->
        <g filter="url(#rl2-sh)">
          <rect x="18" y="68" width="120" height="80" rx="10" fill="#FFFFFF" :stroke="step === 0 ? '#2563EB' : '#CBD5E1'" :stroke-width="step === 0 ? 2 : 1.2" />
          <text x="78" y="90" text-anchor="middle" fill="#64748B" style="font-size: 8.5px" font-family="JetBrains Mono, monospace">USER INPUT</text>
          <text x="78" y="114" text-anchor="middle" fill="#0F172A" style="font-size: 13.5px" font-weight="700">用户输入</text>
          <text x="78" y="134" text-anchor="middle" fill="#2563EB" style="font-size: 10px">“总结文档”</text>
        </g>

        <!-- Node 1: Context Assembly -->
        <g filter="url(#rl2-sh)">
          <rect x="170" y="62" width="148" height="92" rx="10" :fill="step >= 4 ? '#FEF2F2' : '#EFF6FF'" :stroke="step >= 4 ? '#DC2626' : '#2563EB'" :stroke-width="step === 1 || step >= 4 ? 2.2 : 1.4" />
          <text x="244" y="84" text-anchor="middle" :fill="step >= 4 ? '#DC2626' : '#2563EB'" style="font-size: 8.5px" font-weight="700" font-family="JetBrains Mono, monospace">CONTEXT BUILDER</text>
          <text x="244" y="108" text-anchor="middle" fill="#0F172A" style="font-size: 13.5px" font-weight="700">上下文拼装</text>
          <text x="244" y="126" text-anchor="middle" fill="#475569" style="font-size: 9.5px" font-family="JetBrains Mono, monospace">system / user / tool</text>
          <rect x="190" y="133" width="108" height="16" rx="4" :fill="step >= 4 ? '#DC2626' : '#FFFFFF'" />
          <text x="244" y="144" text-anchor="middle" :fill="step >= 4 ? '#FFFFFF' : '#2563EB'" style="font-size: 8.5px" font-weight="700">
            {{ step >= 4 ? '指令与数据混流！' : 'messages[]' }}
          </text>
        </g>

        <!-- Node 2: LLM Reasoning -->
        <g filter="url(#rl2-sh)">
          <rect x="354" y="68" width="160" height="80" rx="10" fill="#0F172A" :stroke="step === 2 ? '#2563EB' : '#334155'" :stroke-width="step === 2 ? 2.4 : 1.4" />
          <text x="434" y="90" text-anchor="middle" fill="#60A5FA" style="font-size: 8.5px" font-weight="700" font-family="JetBrains Mono, monospace">LLM REASONER</text>
          <text x="434" y="114" text-anchor="middle" fill="#FFFFFF" style="font-size: 14px" font-weight="700">推理与决策</text>
          <text x="434" y="134" text-anchor="middle" fill="#94A3B8" style="font-size: 9.5px" font-family="JetBrains Mono, monospace">Thought → Action</text>
        </g>

        <!-- Node 3: Tool Executor -->
        <g filter="url(#rl2-sh)">
          <rect x="550" y="68" width="132" height="80" rx="10" fill="#FFFFFF" :stroke="step === 3 ? '#2563EB' : '#CBD5E1'" :stroke-width="step === 3 ? 2.2 : 1.2" />
          <text x="616" y="90" text-anchor="middle" fill="#2563EB" style="font-size: 8.5px" font-weight="700" font-family="JetBrains Mono, monospace">TOOL EXECUTOR</text>
          <text x="616" y="114" text-anchor="middle" fill="#0F172A" style="font-size: 13.5px" font-weight="700">工具执行器</text>
          <text x="616" y="134" text-anchor="middle" fill="#475569" style="font-size: 9.5px" font-family="JetBrains Mono, monospace">execute_tool()</text>
        </g>

        <!-- Node 4: External Environment -->
        <g filter="url(#rl2-sh)">
          <rect x="550" y="188" width="132" height="80" rx="10" :fill="step >= 4 ? '#FEF2F2' : '#FFFFFF'" :stroke="step >= 4 ? '#DC2626' : '#CBD5E1'" :stroke-width="step >= 4 ? 2 : 1.2" />
          <text x="616" y="210" text-anchor="middle" :fill="step >= 4 ? '#DC2626' : '#64748B'" style="font-size: 8.5px" font-weight="700" font-family="JetBrains Mono, monospace">ENVIRONMENT</text>
          <text x="616" y="234" text-anchor="middle" fill="#0F172A" style="font-size: 13.5px" font-weight="700">外部环境</text>
          <text x="616" y="253" text-anchor="middle" :fill="step >= 4 ? '#DC2626' : '#64748B'" style="font-size: 9.5px" font-weight="600">
            {{ step >= 4 ? '⚠️ 不可信返回' : '文件 / 网页 / DB' }}
          </text>
        </g>

        <!-- Bottom warning banner on step 4 -->
        <g class="svg-step" :style="{ opacity: step >= 4 ? 1 : 0 }">
          <rect x="24" y="278" width="654" height="36" rx="8" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.4" />
          <text x="351" y="301" text-anchor="middle" fill="#991B1B" style="font-size: 12px" font-weight="700">
            ⚠️ 指令与数据未隔离：外部内容原样进入模型注意力，成为提示词注入的天然通道
          </text>
        </g>

        <!-- Moving Packet Dot -->
        <g ref="packetRef" transform="translate(78, 108)" style="pointer-events: none">
          <circle r="16" :fill="packetColor" style="fill-opacity: 0.30" class="pulse-ring" />
          <circle r="7.5" :fill="packetColor" stroke="#FFFFFF" stroke-width="2" />
        </g>
      </svg>

      <div class="flex items-center justify-center gap-1.5 pt-1" @click.stop>
        <button
          v-for="i in 5"
          :key="i"
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[10px] font-mono border cursor-pointer transition-all"
          :class="step === i - 1 ? (step >= 4 ? 'bg-red-600 text-white border-red-600 font-bold' : 'bg-blue-600 text-white border-blue-600 font-bold') : step > i - 1 ? 'bg-blue-50 text-blue-700 border-blue-200' : 'bg-white text-slate-400 border-slate-200'"
          @click="setStep(i - 1)"
        >
          {{ ['0 起点', '1 拼装', '2 推理', '3 执行', '4 污染回填'][i - 1] }}
        </button>
      </div>
    </div>

    <!-- Right Editorial Summary -->
    <div class="col-span-3 flex flex-col justify-between py-2">
      <div>
        <div class="text-[13px] font-bold text-slate-900 leading-snug mb-3">
          ReAct 让模型具备“边想边做”能力，却引入了控制流与数据流混杂的致命隐患。
        </div>
        <div class="space-y-2.5 text-[11px] border-t border-slate-200 pt-3">
          <div><span class="font-mono font-bold text-blue-600 mr-1.5">正循环</span><span class="text-slate-700">用户意图 → 推理 → 工具调用</span></div>
          <div><span class="font-mono font-bold text-red-600 mr-1.5">反噬点</span><span class="text-slate-700">工具返回文本直接 append 进 messages</span></div>
          <div><span class="font-mono font-bold text-slate-500 mr-1.5">后果</span><span class="text-slate-700">数据中的伪造指令可改写下一步 Action</span></div>
        </div>
        <div class="flex flex-wrap gap-1.5 mt-4">
          <span class="arch-tag">REACT</span>
          <span class="arch-tag">OBSERVATION</span>
          <span class="arch-tag">NO ISOLATION</span>
        </div>
      </div>

      <div class="rounded-lg bg-red-50/80 border-l-3 border-red-600 px-3 py-2.5 text-[11px] text-slate-800 leading-relaxed">
        <strong>一句话：</strong>在 LLM 眼里，System Prompt 和外部文档处于同一 Token 序列。
      </div>
    </div>
  </div>
</template>
