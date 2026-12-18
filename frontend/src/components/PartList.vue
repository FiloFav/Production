<script setup>
import { ref, computed, onMounted } from 'vue'
import { getAll } from '../api.js'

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
    <h1>Parts</h1>
    <p v-if="loading">Loading...</p>
    <p v-else-if="error">{{ error }}. <a href="/api-auth/login/?next=/">Log in</a></p>
    <div v-else>
        <table>
            <tr><th>Code</th><th>Description</th><th>Weight (g)</th></tr>
            <tr v-for="part in parts" :key="part.id">
                <td>{{ part.code }}</td>
                <td>{{ part.description }}</td>
                <td>{{ part.weight }}</td>
            </tr>
        </table>
    </div>
</template>