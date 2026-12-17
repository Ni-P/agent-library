# Trace an initial read

```vue
<script setup lang="ts">
const route = useRoute()
const id = computed(() => route.params.id)
const { data, status, error, refresh } = await useFetch('/api/item', {
  query: { id }
})
</script>
```

Count server calls separately from browser traffic. Compare a synthetic server receipt with the hydrated value. On navigation check the actual returned item, not just the address bar. Test a rapid parameter change and stale response.

Use a direct $fetch for a user-initiated mutation when appropriate. Keep the mutation out of setup, disable duplicate submissions and refresh affected reads after success. An async-data key cannot enforce authorization.
