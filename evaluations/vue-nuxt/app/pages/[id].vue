<script setup>
const route = useRoute()
const id = computed(() => route.params.id)
const { data } = await useFetch('/api/item', { query: { id } })
const config = useRuntimeConfig()
const count = ref(0)
const visible = ref(true)
const ready = ref(false)
onMounted(() => { ready.value = true })
useSeoMeta({ title: () => 'Item ' + id.value, description: () => 'Details for ' + id.value })
</script>
<template>
  <main :data-ready="ready">
    <h1>Item {{ data?.id }}</h1>
    <p id="receipt">{{ data?.receipt }}</p>
    <p>{{ config.public.fixtureLabel }}</p>
    <Counter v-if="visible" :count="count" @increment="count += $event" />
    <output>{{ count }}</output>
    <button id="toggle" @click="visible = !visible">Toggle</button>
    <NuxtLink to="/second" no-prefetch>Next item</NuxtLink>
  </main>
</template>
