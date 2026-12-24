<script setup lang="ts">
import { onMounted, ref } from 'vue'
import gsap from 'gsap'

const cardsRef = ref<HTMLElement[]>([])
const stat1 = ref(0)
const stat2 = ref(0)

onMounted(() => {
  const s1 = { v: 0 }
  const s2 = { v: 0 }

  gsap.fromTo(
    cardsRef.value,
    { y: 24, opacity: 0 },
    { y: 0, opacity: 1, duration: 0.65, stagger: 0.14, ease: 'power3.out' }
  )

  gsap.to(s1, {
    v: 90,
    duration: 1.15,
    ease: 'power2.out',
    onUpdate: () => {
      stat1.value = Math.round(s1.v)
    },
  })

  gsap.to(s2, {
    v: 5,
    duration: 0.9,
    delay: 0.2,
    ease: 'power2.out',
    onUpdate: () => {
      stat2.value = Math.round(s2.v)
    },
  })
})
</script>

<template>
  <div class="w-full h-full flex flex-col justify-center gap-8">
    <div class="grid grid-cols-3 gap-6">
      <div
        :ref="(el) => el && (cardsRef[0] = el as HTMLElement)"
        class="bg-white border border-slate-200 rounded-2xl p-7 flex flex-col justify-between shadow-sm"
      >
        <div class="text-xs font-mono font-bold text-red-600 uppercase tracking-wider">Prompt Bypass Rate</div>
        <div class="text-6xl font-black font-mono text-red-600 my-4 tracking-tight">
          &gt;{{ stat1 }}%
        </div>
        <div class="text-[13.5px] text-slate-600 leading-relaxed">
          自适应攻击绕过静态系统提示词护栏的比例
        </div>
      </div>

      <div
        :ref="(el) => el && (cardsRef[1] = el as HTMLElement)"
        class="bg-white border border-slate-200 rounded-2xl p-7 flex flex-col justify-between shadow-sm"
      >
        <div class="text-xs font-mono font-bold text-slate-500 uppercase tracking-wider">RAG Poisoning Cost</div>
        <div class="text-6xl font-black font-mono text-slate-900 my-4 tracking-tight">
          {{ stat2 }}<span class="text-3xl font-bold ml-1">篇</span>
        </div>
        <div class="text-[13.5px] text-slate-600 leading-relaxed">
          毒化百万级企业 RAG 知识库所需的恶意文档数
        </div>
      </div>

      <div
        :ref="(el) => el && (cardsRef[2] = el as HTMLElement)"
        class="bg-white border border-slate-200 rounded-2xl p-7 flex flex-col justify-between shadow-sm"
      >
        <div class="text-xs font-mono font-bold text-blue-600 uppercase tracking-wider">Default Security Posture</div>
        <div class="text-5xl font-black text-blue-600 my-5 tracking-tight">
          零信任
        </div>
        <div class="text-[13.5px] text-slate-600 leading-relaxed">
          所有外部数据与第三方工具的默认安全基线
        </div>
      </div>
    </div>

    <div class="mx-auto bg-[#0F172A] text-white px-8 py-4 rounded-2xl shadow-md flex items-center gap-3">
      <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 shrink-0" />
      <span class="text-[16.5px] font-bold tracking-wide">
        不要试图用概率去约束概率 —— 必须在 LLM 之外建立确定性的工程安全边界。
      </span>
    </div>
  </div>
</template>
