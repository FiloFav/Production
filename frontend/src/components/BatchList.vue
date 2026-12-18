<script setup>
import { ref, computed, onMounted } from 'vue'
import { getAll } from '../api.js'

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
    <h1>Batches</h1>
    <p v-if="loading">Loading...</p>
    <p v-else-if="error">{{ error }}. <a href="/api-auth/login/?next=/">Log in</a></p>
    <div v-else>
        <table>
            <tr><th>Machine</th><th>Part</th><th>Quantity</th><th>Start Date</th><th>End Date</th></tr>
            <tr v-for="batch in batches" :key="batch.id">
                <td>{{ serialNumber(batch.machine) }}</td>
                <td>{{ parCode(batch.part) }}</td>
                <td>{{ batch.quantity }}</td>
                <td>{{ batch.start_date }}</td>
                <td>{{ batch.end_date || 'In progress' }}</td>
            </tr>
        </table>
    </div>
</template>


