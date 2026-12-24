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

const walls = [
  { id: 1, x: 148, title: 'L1 输入隔离', item1: '<untrusted_data>', item2: '入库注入检测', sub: '阻断指令混流' },
  { id: 2, x: 288, title: 'L2 工具与 RAG', item1: 'Tool Pinning', item2: 'Verified 来源过滤', sub: 'SHA-256 锁定' },
  { id: 3, x: 428, title: 'L3 最小权限', item1: '路径/域名白名单', item2: 'DLP 密钥扫描', sub: '截断静默外泄' },
  { id: 4, x: 568, title: 'L4 人工审批', item1: 'HITL 明文弹窗', item2: '全链路 Trace', sub: '守住最后防线' },
]

const beamEndX = computed(() => {
  if (step.value === 0) return 702
  return walls[Math.min(step.value, 4) - 1].x
})
</script>

<template>
  <div class="w-full h-full grid grid-cols-12 gap-4 items-stretch select-none" @click.stop="nextStep">
    <div class="col-span-9 arch-grid-bg p-3 flex flex-col cursor-pointer overflow-hidden">
      <div class="flex items-center justify-between px-1 mb-1">
        <span class="font-mono text-[9.5px] font-semibold tracking-widest text-slate-400">
          DEFENSE IN DEPTH · FOUR DETERMINISTIC WALLS
        </span>
        <span class="font-mono text-[9.5px]" :class="step >= 1 ? 'text-emerald-600 font-bold' : 'text-red-600 font-bold'">
          {{ step === 0 ? '⚠️ 无防线：载荷直达核心资产' : `✓ 已激活 ${step} / 4 道确定性城墙` }}
        </span>
      </div>

      <svg viewBox="0 0 806 320" class="w-full flex-1 min-h-0" role="img" aria-label="四层纵深防御城墙全景图">
        <defs>
          <marker id="da2-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#DC2626" />
          </marker>
          <filter id="da2-sh" x="-10%" y="-10%" width="120%" height="130%">
            <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06" />
          </filter>
        </defs>

        <!-- Red attack beam -->
        <line x1="114" y1="160" :x2="beamEndX" y2="160" stroke="#DC2626" stroke-width="3.5" class="dash-flow-red transition-all duration-500" marker-end="url(#da2-red)" />

        <!-- Green intercept ripple -->
        <g v-if="step >= 1" :transform="`translate(${walls[Math.min(step, 4) - 1].x}, 160)`">
          <circle r="18" fill="none" stroke="#16A34A" stroke-width="3" class="pulse-ring" />
          <circle r="9" fill="#16A34A" stroke="#FFFFFF" stroke-width="2" />
          <path d="M -3.5 0 L -1 2.8 L 4 -2.8" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
        </g>

        <!-- Attack source -->
        <g filter="url(#da2-sh)">
          <rect x="12" y="96" width="102" height="128" rx="12" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.8" />
          <text x="63" y="128" text-anchor="middle" fill="#991B1B" style="font-size: 13px" font-weight="700">攻击载荷</text>
          <text x="63" y="152" text-anchor="middle" fill="#DC2626" style="font-size: 10px">间接注入</text>
          <text x="63" y="170" text-anchor="middle" fill="#DC2626" style="font-size: 10px">Rug Pull</text>
          <text x="63" y="188" text-anchor="middle" fill="#DC2626" style="font-size: 10px">RAG 毒切片</text>
        </g>

        <!-- 4 Defense Walls -->
        <g v-for="w in walls" :key="w.id" class="cursor-pointer" @click.stop="setStep(w.id)">
          <rect
            :x="w.x"
            y="34"
            width="120"
            height="252"
            rx="12"
            :fill="step >= w.id ? '#EFF6FF' : '#FFFFFF'"
            :stroke="step >= w.id ? '#16A34A' : '#CBD5E1'"
            :stroke-width="step >= w.id ? 2 : 1.2"
            filter="url(#da2-sh)"
            class="transition-all duration-300"
          />
          <rect :x="w.x + 10" y="46" width="100" height="24" rx="7" :fill="step >= w.id ? '#16A34A' : '#E2E8F0'" />
          <text :x="w.x + 60" y="62" text-anchor="middle" :fill="step >= w.id ? '#FFFFFF' : '#475569'" style="font-size: 10.5px" font-weight="700">{{ w.title }}</text>

          <rect :x="w.x + 10" y="88" width="100" height="36" rx="7" fill="#FFFFFF" :stroke="step >= w.id ? '#86EFAC' : '#E2E8F0'" />
          <text :x="w.x + 60" y="110" text-anchor="middle" :fill="step >= w.id ? '#1E3A8A' : '#475569'" style="font-size: 9px" font-weight="700" font-family="JetBrains Mono, monospace">{{ w.item1 }}</text>

          <rect :x="w.x + 10" y="196" width="100" height="36" rx="7" fill="#FFFFFF" :stroke="step >= w.id ? '#86EFAC' : '#E2E8F0'" />
          <text :x="w.x + 60" y="218" text-anchor="middle" :fill="step >= w.id ? '#1E3A8A' : '#475569'" style="font-size: 10px" font-weight="700">{{ w.item2 }}</text>

          <text :x="w.x + 60" y="264" text-anchor="middle" :fill="step >= w.id ? '#16A34A' : '#94A3B8'" style="font-size: 10px" font-weight="700">
            {{ step >= w.id ? `✓ ${w.sub}` : '待激活' }}
          </text>
        </g>

        <!-- Protected Assets -->
        <g filter="url(#da2-sh)">
          <rect
            x="706"
            y="84"
            width="88"
            height="152"
            rx="12"
            :fill="step >= 1 ? '#EFF6FF' : '#FEF2F2'"
            :stroke="step >= 1 ? '#2563EB' : '#DC2626'"
            stroke-width="2"
          />
          <text x="750" y="128" text-anchor="middle" :fill="step >= 1 ? '#1E3A8A' : '#991B1B'" style="font-size: 12px" font-weight="700">核心资产</text>
          <text x="750" y="152" text-anchor="middle" fill="#475569" style="font-size: 9.5px">薪资密钥</text>
          <text x="750" y="170" text-anchor="middle" fill="#475569" style="font-size: 9.5px">核心 DB</text>
          <text x="750" y="188" text-anchor="middle" fill="#475569" style="font-size: 9.5px">生产资金</text>
          <text x="750" y="214" text-anchor="middle" :fill="step >= 1 ? '#16A34A' : '#DC2626'" style="font-size: 9.5px" font-weight="700" font-family="JetBrains Mono, monospace">
            {{ step >= 1 ? 'SAFE' : 'RISK!' }}
          </text>
        </g>
      </svg>

      <div class="flex items-center justify-center gap-1.5 pt-1" @click.stop>
        <button
          v-for="i in 5"
          :key="i"
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[10px] font-mono border cursor-pointer"
          :class="step === i - 1 ? (step >= 1 ? 'bg-emerald-600 text-white border-emerald-600 font-bold' : 'bg-red-600 text-white border-red-600 font-bold') : 'bg-white text-slate-500 border-slate-200'"
          @click="setStep(i - 1)"
        >
          {{ ['0 裸奔', 'L1 隔离', 'L2 锁定', 'L3 沙箱', 'L4 审批'][i - 1] }}
        </button>
      </div>
    </div>

    <!-- Right Editorial Summary -->
    <div class="col-span-3 flex flex-col justify-between py-2">
      <div>
        <div class="text-[13px] font-bold text-slate-900 leading-snug mb-3">
          不赌单一模型护栏，用四层确定性工程城墙把风险锁死在执行前。
        </div>
        <div class="space-y-2 text-[11px] border-t border-slate-200 pt-3">
          <div><span class="font-mono font-bold text-emerald-600 mr-1">L1</span>上下文边界隔离</div>
          <div><span class="font-mono font-bold text-emerald-600 mr-1">L2</span>Schema 哈希与来源校验</div>
          <div><span class="font-mono font-bold text-emerald-600 mr-1">L3</span>出口白名单 + DLP 脱敏</div>
          <div><span class="font-mono font-bold text-emerald-600 mr-1">L4</span>高危操作明文人工确认</div>
        </div>
        <div class="flex flex-wrap gap-1.5 mt-4">
          <span class="arch-tag">TOOL PINNING</span>
          <span class="arch-tag">DLP</span>
          <span class="arch-tag">HITL</span>
        </div>
      </div>

      <div class="rounded-lg bg-blue-50/80 border-l-3 border-emerald-600 px-3 py-2.5 text-[11px] text-slate-800 leading-relaxed">
        <strong>一句话：</strong>让概率模型做决策，让确定性代码守红线。
      </div>
    </div>
  </div>
</template>
