<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { Cpu, Braces, Database, Terminal, ArrowRight, AlertTriangle } from 'lucide-vue-next'

const { $clicks, $clicksContext, $nav } = useSlideContext()
const step = computed(() => Number($clicks.value ?? 0))
const total = 3

function setStep(val: number) {
  $clicksContext.current = Math.max(0, Math.min(total, val))
}
function nextStep() {
  if (step.value < total) setStep(step.value + 1)
  else $nav.value?.next()
}

const flowSteps = [
  { no: '01', label: 'Harness 拼装', sub: '组装 messages JSON' },
  { no: '02', label: 'LLM 推理决策', sub: '输出 tool_call JSON' },
  { no: '03', label: '校验与执行调度', sub: '派发 CLI / UA / MCP' },
  { no: '04', label: '结果回填循环', sub: 'tool_result JSON' },
]

const techCards = [
  {
    name: 'Agent Harness（主控编排器）',
    what: '状态机循环 + 路由调度 + 安全护栏',
    use: '把大模型与系统权限解耦，统一解析、拦截与审计',
    icon: Cpu,
    color: 'bg-blue-50 text-blue-600 border-blue-200',
  },
  {
    name: '结构化 JSON 协议',
    what: 'messages ⇄ tool_call ⇄ tool_result',
    use: '把概率推理变成可校验、可断言、可测试的接口契约',
    icon: Braces,
    color: 'bg-indigo-50 text-indigo-600 border-indigo-200',
  },
  {
    name: 'Context Engineering（RAG/Memory/Skills）',
    what: '向量检索 + 多轮记忆 + 可复用 SOP 模板',
    use: '按需挂载私有知识、历史状态与专业领域规则',
    icon: Database,
    color: 'bg-emerald-50 text-emerald-600 border-emerald-200',
  },
  {
    name: '现代执行器（CLI · UA · MCP · A2A）',
    what: '终端沙箱 / 浏览器接管 / 标准协议 / 子代理',
    use: '真正操作本地命令、网页登录态、数据库与 SaaS',
    icon: Terminal,
    color: 'bg-red-50 text-red-600 border-red-200',
  },
]
</script>

<template>
  <div
    class="w-full flex flex-col justify-between arch-grid-bg p-4 select-none cursor-pointer overflow-hidden"
    style="height: 360px;"
    @click.stop="nextStep"
  >
    <!-- Top micro-header -->
    <div class="flex items-center justify-between px-1">
      <span class="font-mono font-semibold tracking-widest text-slate-400" style="font-size: 9px">
        MODERN FLOW THEORY · HARNESS + JSON + CONTEXT + EXECUTORS
      </span>
      <span class="font-mono text-blue-600 font-semibold" style="font-size: 9px">
        点击推进 ({{ Math.min(step, 3) }}/3)
      </span>
    </div>

    <!-- Band 1: 4-Step Modern Execution Flow Strip -->
    <div class="grid grid-cols-11 gap-1.5 items-center my-1">
      <template v-for="(s, idx) in flowSteps" :key="s.no">
        <div
          class="col-span-2 rounded-xl border px-2 py-2 text-center transition-all duration-350"
          :class="
            step >= 1 && idx === 3
              ? 'bg-red-50 border-red-400 shadow-sm'
              : step >= 1
                ? 'bg-white border-blue-300 shadow-sm'
                : 'bg-white border-slate-200'
          "
        >
          <div
            class="font-mono font-bold"
            style="font-size: 9px"
            :class="idx === 3 && step >= 1 ? 'text-red-600' : 'text-blue-600'"
          >
            STEP {{ s.no }}
          </div>
          <div class="font-bold text-slate-900 mt-0.5" style="font-size: 12px">{{ s.label }}</div>
          <div class="font-mono text-slate-500 mt-0.5 truncate" style="font-size: 9px">{{ s.sub }}</div>
        </div>
        <div v-if="idx < 3" class="col-span-1 flex justify-center">
          <ArrowRight class="w-4 h-4" :class="idx === 2 && step >= 1 ? 'text-red-500' : 'text-blue-500'" />
        </div>
      </template>
    </div>

    <!-- Band 2: 4 Modern Tech Cards ("原理 → 能干什么") -->
    <div
      class="grid grid-cols-2 gap-2.5 transition-all duration-400"
      :class="step >= 2 ? 'opacity-100 translate-y-0' : 'opacity-45 translate-y-1'"
    >
      <div
        v-for="t in techCards"
        :key="t.name"
        class="bg-white rounded-xl border border-slate-200 px-3.5 py-2.5 flex items-start gap-3 shadow-sm"
      >
        <div class="w-8 h-8 rounded-lg border flex items-center justify-center shrink-0" :class="t.color">
          <component :is="t.icon" class="w-4 h-4" />
        </div>
        <div class="min-w-0 flex-1">
          <div class="font-bold text-slate-900 leading-tight truncate" style="font-size: 11.5px">{{ t.name }}</div>
          <div class="text-slate-500 mt-0.5 truncate" style="font-size: 9.5px">
            <span class="font-semibold text-slate-600">原理：</span>{{ t.what }}
          </div>
          <div class="text-blue-700 mt-0.5 font-medium leading-snug" style="font-size: 9.5px">
            <span class="font-semibold">能干什么：</span>{{ t.use }}
          </div>
        </div>
      </div>
    </div>

    <!-- Band 3: QA Tester Perspective Callout -->
    <div
      class="rounded-xl border px-3.5 py-2 flex items-center justify-between gap-3 transition-all duration-400"
      :class="step >= 3 ? 'bg-red-50 border-red-400 opacity-100' : 'bg-white/70 border-slate-200 opacity-50'"
    >
      <div class="flex items-center gap-2.5 min-w-0">
        <AlertTriangle class="w-4 h-4 shrink-0" :class="step >= 3 ? 'text-red-600' : 'text-slate-400'" />
        <div class="leading-snug" style="font-size: 10.5px">
          <strong :class="step >= 3 ? 'text-red-800' : 'text-slate-700'">测试工程师视角伏笔：</strong>
          <span :class="step >= 3 ? 'text-red-900' : 'text-slate-500'">
            第 04 步 <code class="font-mono bg-red-100/80 px-1 rounded">tool_result JSON</code> 原样回填进下一轮 <code class="font-mono bg-red-100/80 px-1 rounded">messages JSON</code> —— 测试重点从「回答准不准」跃迁为「外部数据能否诱导主控调度高危 CLI / UA」。
          </span>
        </div>
      </div>
      <div class="flex items-center gap-1 shrink-0" @click.stop>
        <button
          v-for="i in 4"
          :key="i"
          type="button"
          class="px-1.5 py-0.5 rounded-full font-mono border cursor-pointer"
          style="font-size: 8.5px"
          :class="step === i - 1 ? (step >= 3 ? 'bg-red-600 text-white border-red-600 font-bold' : 'bg-blue-600 text-white border-blue-600 font-bold') : 'bg-white text-slate-500 border-slate-200'"
          @click="setStep(i - 1)"
        >
          {{ ['0', '1 流转', '2 技术点', '3 伏笔'][i - 1] }}
        </button>
      </div>
    </div>
  </div>
</template>
