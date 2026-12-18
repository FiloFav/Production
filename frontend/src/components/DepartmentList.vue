<script setup>
import { ref, computed, onMounted } from 'vue'
import { getAll } from '../api.js'
import PageLayout from './PageLayout.vue'


const departments = ref([])
const loading = ref(true)
const error = ref('')

onMounted(() => {
  getAll('/department/')
    .then((data) => {
      departments.value = data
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
  <PageLayout title="Departments" :loading="loading" :error="error">
    <template #head>
      <th>Name</th>
    </template>

    <tr v-for="department in departments" :key="department.id">
      <td>{{ department.name }}</td>
    </tr>
  </PageLayout>"
</template>