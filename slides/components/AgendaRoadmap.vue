<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { Cpu, Layers, Crosshair, ShieldCheck, ArrowRight } from 'lucide-vue-next'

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
function jumpTo(slideNo: number) {
  $nav.value?.go(slideNo)
}

const stages = [
  {
    no: '01',
    title: '底层原理',
    en: 'FOUNDATION',
    desc: 'Agent 如何编写、工具如何调用、ReAct 循环为何埋下安全伏笔。',
    pages: 'P03 – P04',
    targetSlide: 3,
    time: '5 min',
    tags: ['Harness', 'JSON 流转'],
    icon: Cpu,
    accentBar: 'bg-blue-600',
    badgeClass: 'bg-blue-600 text-white',
    iconBg: 'bg-blue-50 text-blue-600 border-blue-100',
    borderActive: 'border-blue-300 shadow-md',
    textAccent: 'text-blue-600',
    chipClass: 'bg-blue-50 text-blue-700 border-blue-200',
    dotColor: '#2563EB',
  },
  {
    no: '02',
    title: '生态全景',
    en: 'LANDSCAPE',
    desc: '先铺开 24 种架构范式全景，再聚焦 ReAct 闭环与演示靶标 DocPilot。',
    pages: 'P05 – P07',
    targetSlide: 5,
    time: '4 min',
    tags: ['24 种范式', 'ReAct / DP'],
    icon: Layers,
    accentBar: 'bg-slate-900',
    badgeClass: 'bg-slate-900 text-white',
    iconBg: 'bg-slate-100 text-slate-800 border-slate-200',
    borderActive: 'border-slate-400 shadow-md',
    textAccent: 'text-slate-700',
    chipClass: 'bg-slate-100 text-slate-700 border-slate-200',
    dotColor: '#0F172A',
  },
  {
    no: '03',
    title: '红队解剖与实战',
    en: 'OFFENSIVE',
    desc: '间接注入、MCP 工具投毒、RAG 污染深度剖析 + DocPilot 现场 Demo。',
    pages: 'P08 – P13',
    targetSlide: 8,
    time: '12 min',
    tags: ['3 大攻击', 'Live Demo'],
    icon: Crosshair,
    accentBar: 'bg-red-600',
    badgeClass: 'bg-red-600 text-white',
    iconBg: 'bg-red-50 text-red-600 border-red-100',
    borderActive: 'border-red-300 shadow-md',
    textAccent: 'text-red-600',
    chipClass: 'bg-red-50 text-red-700 border-red-200',
    dotColor: '#DC2626',
  },
  {
    no: '04',
    title: '蓝队防御',
    en: 'DEFENSIVE',
    desc: '四层确定性防御理论、核心技术点与测试工程师验收清单。',
    pages: 'P14 – P17',
    targetSlide: 14,
    time: '8 min',
    tags: ['四层防线', 'QA 验收'],
    icon: ShieldCheck,
    accentBar: 'bg-emerald-600',
    badgeClass: 'bg-emerald-600 text-white',
    iconBg: 'bg-emerald-50 text-emerald-600 border-emerald-100',
    borderActive: 'border-emerald-300 shadow-md',
    textAccent: 'text-emerald-600',
    chipClass: 'bg-emerald-50 text-emerald-700 border-emerald-200',
    dotColor: '#16A34A',
  },
]
</script>

<template>
  <div class="w-full h-full flex flex-col justify-between arch-grid-bg p-5 select-none cursor-pointer" @click.stop="nextStep">
    <!-- Top micro-header -->
    <div class="flex items-center justify-between px-1">
      <span class="font-mono font-semibold tracking-widest text-slate-400" style="font-size: 9.5px">
        TALK ROADMAP · 4 PHASES · ~29 MIN
      </span>
      <span class="font-mono text-slate-400" style="font-size: 9.5px">
        点击卡片可直接跳至对应章节 · 按 → 逐项点亮
      </span>
    </div>

    <!-- Perfectly aligned horizontal timeline track (zero dangling right tail) -->
    <div class="relative my-auto py-2">
      <!-- Track spanning strictly from center of col 1 to center of col 4 -->
      <div
        class="hidden sm:block absolute top-[22px] h-[2px] rounded-full bg-slate-200 z-0"
        style="left: 12.5%; right: 12.5%;"
      >
        <div
          class="h-full rounded-full transition-all duration-500 ease-out"
          style="background: linear-gradient(90deg, #2563EB 0%, #0F172A 33%, #DC2626 66%, #16A34A 100%);"
          :style="{ width: step <= 1 ? '0%' : `${Math.min(100, ((step - 1) / 3) * 100)}%` }"
        />
      </div>

      <!-- 4 Stage Columns -->
      <div class="grid grid-cols-4 gap-4 relative z-10">
        <div
          v-for="(s, idx) in stages"
          :key="s.no"
          class="flex flex-col items-center transition-all duration-400"
          :class="step >= idx + 1 ? 'opacity-100 translate-y-0' : 'opacity-35 translate-y-2'"
          @click.stop="jumpTo(s.targetSlide)"
        >
          <!-- Compact centered milestone node on the track -->
          <div
            class="w-9 h-9 rounded-full flex items-center justify-center font-mono font-black shadow-sm border-2 border-white mb-3.5 transition-transform duration-300"
            :class="[s.badgeClass, step === idx + 1 ? 'scale-110 ring-4 ring-slate-200/80' : '']"
            style="font-size: 12px"
          >
            {{ s.no }}
          </div>

          <!-- Integrated Card with top accent bar -->
          <div
            class="w-full bg-white rounded-xl border overflow-hidden flex flex-col justify-between transition-all duration-300 hover:-translate-y-1 hover:shadow-lg"
            :class="step >= idx + 1 ? s.borderActive : 'border-slate-200'"
            style="height: 222px;"
          >
            <!-- Top color accent bar -->
            <div class="h-1 w-full shrink-0" :class="s.accentBar" />

            <div class="p-4 flex-1 flex flex-col justify-between">
              <div>
                <div class="flex items-center justify-between mb-2.5">
                  <div class="w-8 h-8 rounded-lg border flex items-center justify-center shrink-0" :class="s.iconBg">
                    <component :is="s.icon" class="w-4 h-4" />
                  </div>
                  <span class="font-mono font-semibold text-slate-400" style="font-size: 9.5px">
                    {{ s.time }}
                  </span>
                </div>

                <div class="font-mono font-bold tracking-wider mb-0.5" :class="s.textAccent" style="font-size: 9px">
                  {{ s.en }}
                </div>
                <div class="text-[15.5px] font-bold text-slate-900 mb-2 leading-snug">
                  {{ s.title }}
                </div>
                <p class="text-[11.5px] text-slate-600 leading-relaxed m-0">
                  {{ s.desc }}
                </p>
              </div>

              <div>
                <div class="flex flex-wrap gap-1 mb-2.5">
                  <span
                    v-for="tag in s.tags"
                    :key="tag"
                    class="px-1.5 py-0.5 rounded border font-mono font-semibold"
                    :class="s.chipClass"
                    style="font-size: 9px"
                  >
                    {{ tag }}
                  </span>
                </div>
                <div class="pt-2 border-t border-slate-100 flex items-center justify-between font-mono font-semibold" :class="s.textAccent" style="font-size: 10.5px">
                  <span>{{ s.pages }}</span>
                  <ArrowRight class="w-3.5 h-3.5 opacity-70" />
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Bottom rhythm takeaway bar + clickable step pills -->
    <div class="flex items-center justify-between pt-2 border-t border-slate-200/80 px-1" @click.stop>
      <div class="flex items-center gap-2 text-slate-600" style="font-size: 11px">
        <span class="px-2 py-0.5 rounded bg-slate-900 text-white font-mono font-bold" style="font-size: 9.5px">主线</span>
        <span>看懂机制 → 认清风险 → 现场攻破 → 工程闭环</span>
      </div>
      <div class="flex items-center gap-1.5">
        <button
          v-for="i in 5"
          :key="i"
          type="button"
          class="px-2 py-0.5 rounded-full font-mono border cursor-pointer transition-all"
          style="font-size: 9.5px"
          :class="step === i - 1 ? 'bg-slate-900 text-white border-slate-900 font-bold' : step > i - 1 ? 'bg-slate-100 text-slate-700 border-slate-300' : 'bg-white text-slate-400 border-slate-200'"
          @click="setStep(i - 1)"
        >
          {{ i === 1 ? '0 总览' : `0${i - 1}` }}
        </button>
      </div>
    </div>
  </div>
</template>
