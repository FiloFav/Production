<script setup>
import { ref, computed, onMounted } from 'vue'
import { getAll } from '../api.js'
import PageLayout from './PageLayout.vue'


const batches = ref([])
const machines = ref([])
const parts = ref([])
const loading = ref(true)
const error = ref('')

function serialNumber(machine_id) {
  return machines.value.find((m) => m.id === machine_id)?.serial_number || 'Unknown'
}

function parCode(id) {
  return parts.value.find((p) => p.id === id)?.code || 'Unknown'
}

onMounted(() => {
  Promise.all([getAll('/batch/'), getAll('/machine/'), getAll('/part/')])
    .then((data) => {
      batches.value = data[0]
      machines.value = data[1]
      parts.value = data[2]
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
  <PageLayout title="Batches" :loading="loading" :error="error">
    <template #head>
      <th>Machine</th>
      <th>Part</th>
      <th>Quantity</th>
      <th>Start Date</th>
      <th>End Date</th>
    </template>

    <tr v-for="batch in batches" :key="batch.id">
      <td>{{ serialNumber(batch.machine) }}</td>
      <td>{{ parCode(batch.part) }}</td>
      <td>{{ batch.quantity_produced }}</td>
      <td>{{ batch.start }}</td>
      <td>{{ batch.end || 'In progress' }}</td>
    </tr>
  </PageLayout>
</template>
