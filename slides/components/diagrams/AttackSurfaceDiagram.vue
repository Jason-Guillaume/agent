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
    <div class="col-span-9 arch-grid-bg p-3 flex flex-col cursor-pointer overflow-hidden">
      <div class="flex items-center justify-between px-1 mb-1">
        <span class="font-mono text-[9.5px] font-semibold tracking-widest text-slate-400">
          THREAT MODEL · FOUR ATTACK SURFACES
        </span>
        <span class="font-mono text-[9.5px] text-red-600 font-semibold">
          {{ step === 0 ? '点击图面或按 → 依次揭示攻击面' : `已暴露 ${step} / 4 个高危入口` }}
        </span>
      </div>

      <svg viewBox="0 0 700 326" class="w-full flex-1 min-h-0" role="img" aria-label="AI Agent 四大核心攻击面拓扑图">
        <defs>
          <marker id="as2-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#DC2626" />
          </marker>
          <filter id="as2-sh" x="-10%" y="-10%" width="120%" height="130%">
            <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06" />
          </filter>
        </defs>

        <!-- Dashed threat perimeter circle -->
        <circle cx="350" cy="163" r="108" fill="none" :stroke="step > 0 ? '#F87171' : '#CBD5E1'" stroke-width="1.2" stroke-dasharray="5 6" />

        <!-- Central Agent -->
        <g filter="url(#as2-sh)">
          <rect x="278" y="114" width="144" height="98" rx="12" fill="#0F172A" stroke="#2563EB" stroke-width="2" />
          <text x="350" y="138" text-anchor="middle" fill="#60A5FA" style="font-size: 9px" font-weight="700" font-family="JetBrains Mono, monospace">TARGET SYSTEM</text>
          <text x="350" y="166" text-anchor="middle" fill="#FFFFFF" style="font-size: 16px" font-weight="800">AI Agent</text>
          <rect x="302" y="180" width="96" height="20" rx="10" :fill="step >= 4 ? '#DC2626' : '#1E293B'" />
          <text x="350" y="194" text-anchor="middle" fill="#FFFFFF" style="font-size: 9.5px" font-weight="600" font-family="JetBrains Mono, monospace">
            {{ step === 0 ? 'LLM + TOOLS' : `RISK ${step}/4` }}
          </text>
        </g>

        <!-- ATK-01 Top-Left -->
        <g class="svg-step" :style="{ opacity: step >= 1 ? 1 : 0.16 }">
          <path d="M 218 88 C 248 96, 258 114, 276 128" fill="none" stroke="#DC2626" stroke-width="2.4" :class="step >= 1 ? 'dash-flow-red' : ''" marker-end="url(#as2-red)" />
          <rect x="20" y="28" width="198" height="96" rx="10" fill="#FFFFFF" :stroke="step >= 1 ? '#DC2626' : '#CBD5E1'" :stroke-width="step >= 1 ? 1.8 : 1.2" filter="url(#as2-sh)" />
          <text x="34" y="49" fill="#DC2626" style="font-size: 9px" font-weight="700" font-family="JetBrains Mono, monospace">ATK-01 · EXTERNAL DOC</text>
          <text x="34" y="73" fill="#0F172A" style="font-size: 14px" font-weight="700">间接提示词注入</text>
          <text x="34" y="93" fill="#475569" style="font-size: 10.5px">网页/简历/邮件隐藏指令</text>
          <rect x="34" y="102" width="110" height="14" rx="3" fill="#FEF2F2" />
          <text x="89" y="112" text-anchor="middle" fill="#DC2626" style="font-size: 8.5px" font-weight="700">prompt injection</text>
        </g>

        <!-- ATK-02 Top-Right -->
        <g class="svg-step" :style="{ opacity: step >= 2 ? 1 : 0.16 }">
          <path d="M 482 88 C 452 96, 442 114, 424 128" fill="none" stroke="#DC2626" stroke-width="2.4" :class="step >= 2 ? 'dash-flow-red' : ''" marker-end="url(#as2-red)" />
          <rect x="482" y="28" width="198" height="96" rx="10" fill="#FFFFFF" :stroke="step >= 2 ? '#DC2626' : '#CBD5E1'" :stroke-width="step >= 2 ? 1.8 : 1.2" filter="url(#as2-sh)" />
          <text x="496" y="49" fill="#DC2626" style="font-size: 9px" font-weight="700" font-family="JetBrains Mono, monospace">ATK-02 · MCP / TOOL</text>
          <text x="496" y="73" fill="#0F172A" style="font-size: 14px" font-weight="700">工具投毒 &amp; Rug Pull</text>
          <text x="496" y="93" fill="#475569" style="font-size: 10.5px">Schema 藏毒与远端热篡改</text>
          <rect x="496" y="102" width="106" height="14" rx="3" fill="#FEF2F2" />
          <text x="549" y="112" text-anchor="middle" fill="#DC2626" style="font-size: 8.5px" font-weight="700">supply chain</text>
        </g>

        <!-- ATK-03 Bottom-Left -->
        <g class="svg-step" :style="{ opacity: step >= 3 ? 1 : 0.16 }">
          <path d="M 218 238 C 248 230, 258 212, 276 198" fill="none" stroke="#DC2626" stroke-width="2.4" :class="step >= 3 ? 'dash-flow-red' : ''" marker-end="url(#as2-red)" />
          <rect x="20" y="202" width="198" height="96" rx="10" fill="#FFFFFF" :stroke="step >= 3 ? '#DC2626' : '#CBD5E1'" :stroke-width="step >= 3 ? 1.8 : 1.2" filter="url(#as2-sh)" />
          <text x="34" y="223" fill="#DC2626" style="font-size: 9px" font-weight="700" font-family="JetBrains Mono, monospace">ATK-03 · VECTOR DB</text>
          <text x="34" y="247" fill="#0F172A" style="font-size: 14px" font-weight="700">RAG 持久化投毒</text>
          <text x="34" y="267" fill="#475569" style="font-size: 10.5px">毒切片劫持 Top-K 召回排名</text>
          <rect x="34" y="276" width="104" height="14" rx="3" fill="#FEF2F2" />
          <text x="86" y="286" text-anchor="middle" fill="#DC2626" style="font-size: 8.5px" font-weight="700">data poisoning</text>
        </g>

        <!-- ATK-04 Bottom-Right -->
        <g class="svg-step" :style="{ opacity: step >= 4 ? 1 : 0.16 }">
          <path d="M 482 238 C 452 230, 442 212, 424 198" fill="none" stroke="#DC2626" stroke-width="2.4" :class="step >= 4 ? 'dash-flow-red' : ''" marker-end="url(#as2-red)" />
          <rect x="482" y="202" width="198" height="96" rx="10" fill="#FFFFFF" :stroke="step >= 4 ? '#DC2626' : '#CBD5E1'" :stroke-width="step >= 4 ? 1.8 : 1.2" filter="url(#as2-sh)" />
          <text x="496" y="223" fill="#DC2626" style="font-size: 9px" font-weight="700" font-family="JetBrains Mono, monospace">ATK-04 · HOST ENV</text>
          <text x="496" y="247" fill="#0F172A" style="font-size: 14px" font-weight="700">过度授权与外泄</text>
          <text x="496" y="267" fill="#475569" style="font-size: 10.5px">任意读文件、出网与无审批写</text>
          <rect x="496" y="276" width="110" height="14" rx="3" fill="#FEF2F2" />
          <text x="551" y="286" text-anchor="middle" fill="#DC2626" style="font-size: 8.5px" font-weight="700">excessive agency</text>
        </g>
      </svg>

      <div class="flex items-center justify-center gap-1.5 pt-1" @click.stop>
        <button
          v-for="i in 5"
          :key="i"
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[10px] font-mono border cursor-pointer transition-all"
          :class="step === i - 1 ? 'bg-red-600 text-white border-red-600 font-bold' : step > i - 1 ? 'bg-red-50 text-red-700 border-red-200' : 'bg-white text-slate-400 border-slate-200'"
          @click="setStep(i - 1)"
        >
          {{ ['0 总览', '1 注入', '2 工具', '3 RAG', '4 授权'][i - 1] }}
        </button>
      </div>
    </div>

    <div class="col-span-3 flex flex-col justify-between py-2">
      <div>
        <div class="text-[13px] font-bold text-slate-900 leading-snug mb-3">
          红队无需攻破模型权重，只需污染任意一个外部可信边界。
        </div>
        <div class="space-y-2 text-[11px] border-t border-slate-200 pt-3">
          <div><span class="font-mono font-bold text-red-600 mr-1">01</span>文档/网页隐藏恶意提示</div>
          <div><span class="font-mono font-bold text-red-600 mr-1">02</span>第三方工具元数据藏毒</div>
          <div><span class="font-mono font-bold text-red-600 mr-1">03</span>共享知识库长期潜伏污染</div>
          <div><span class="font-mono font-bold text-red-600 mr-1">04</span>权限过宽导致一键窃密</div>
        </div>
        <div class="flex flex-wrap gap-1.5 mt-4">
          <span class="arch-tag">OWASP LLM</span>
          <span class="arch-tag">ZERO TRUST</span>
        </div>
      </div>

      <div class="rounded-lg bg-red-50/80 border-l-3 border-red-600 px-3 py-2.5 text-[11px] text-slate-800 leading-relaxed">
        <strong>一句话：</strong>攻击面不在模型参数里，而在它读取和调用的每一个接口上。
      </div>
    </div>
  </div>
</template>
