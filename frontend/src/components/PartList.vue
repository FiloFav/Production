<script setup>
import { ref, computed, onMounted } from 'vue'
import { getAll } from '../api.js'
import PageLayout from './PageLayout.vue'


const parts = ref([])
const loading = ref(true)
const error = ref('')

onMounted(() => {
  getAll('/part/')
    .then((data) => {
      parts.value = data
    })
    .catch((e) => {
      error.value = e.message
    })
    .finally(() => {
      loading.value = false
    })
})
</script>

<template>
  <PageLayout title="Parts" :loading="loading" :error="error">
    <template #head>
      <th>Code</th>
      <th>Description</th>
      <th>Weight (g)</th>
    </template>
    <tr v-for="part in parts" :key="part.id">
      <td>{{ part.code }}</td>
      <td>{{ part.description }}</td>
      <td>{{ part.weight }}</td>
    </tr>
  </PageLayout>
</template>