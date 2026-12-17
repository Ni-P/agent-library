<script setup>
defineProps({ count: { type: Number, required: true } })
const emit = defineEmits(['increment'])
function increment() { emit('increment', 1) }
function onStep() {
  window.dispatchEvent(new Event('fixture-observed'))
  increment()
}
onMounted(() => window.addEventListener('fixture-step', onStep))
onUnmounted(() => window.removeEventListener('fixture-step', onStep))
</script>
<template><button id="plus" @click="increment">Count {{ count }}</button></template>
