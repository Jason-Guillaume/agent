<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted } from 'vue'
import { useNav } from '@slidev/client'

const { currentPage, total, next } = useNav()

// Hide progress bar on Cover (P01) and full-screen Live Demo embed (P13)
const visible = computed(() => currentPage.value > 1 && currentPage.value !== 13)
const progress = computed(() => {
  if (!total.value || total.value <= 1) return 0
  return Math.min(100, Math.max(0, ((currentPage.value - 1) / (total.value - 1)) * 100))
})

const IGNORE_SELECTOR = [
  'button',
  'a',
  'input',
  'textarea',
  'select',
  'iframe',
  '[role="button"]',
  '.embed-slide',
  '#slidev-goto-dialog',
  '.slidev-nav-controls',
  '.slidev-context-menu',
  '.slidev-controls',
  '.fixed',
].join(',')

function onSlideClick(e: MouseEvent) {
  // Only handle primary left-click
  if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return

  // Skip overview / presenter / export views
  const path = window.location.pathname
  if (path.includes('/overview') || path.includes('/presenter') || path.includes('/export')) return

  // Skip when user is selecting text
  if (window.getSelection()?.toString()) return

  const target = e.target as HTMLElement | null
  if (!target) return

  // Only advance when clicking inside a slide layout
  if (!target.closest('.slidev-layout')) return

  // Skip interactive elements & embedded Live Demo slide
  if (target.closest(IGNORE_SELECTOR)) return

  next()
}

onMounted(() => {
  document.addEventListener('click', onSlideClick, false)
})

onBeforeUnmount(() => {
  document.removeEventListener('click', onSlideClick, false)
})
</script>

<template>
  <div
    v-if="visible"
    class="fixed bottom-0 left-0 right-0 h-[3px] bg-slate-200/40 pointer-events-none z-50"
    aria-hidden="true"
  >
    <div
      class="h-full transition-all duration-400 ease-out"
      style="background: linear-gradient(90deg, #2563EB 0%, #DC2626 55%, #16A34A 100%);"
      :style="{ width: `${progress}%` }"
    />
  </div>
</template>
