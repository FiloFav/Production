<script setup>
import { ref, computed, onMounted } from 'vue'
import { getAll } from '../api.js'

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
    <h1>Departments</h1>
     <p v-if="loading">Loading...</p>
     <p v-else-if="error">{{ error }}. <a href="/api-auth/login/?next=/">Log in</a></p>
     <div v-else>
          <table>
                <tr><th>Name</th></tr>
                <tr v-for="department in departments" :key="department.id">
                 <td>{{ department.name }}</td>
                </tr>
          </table>
     </div>
</template>