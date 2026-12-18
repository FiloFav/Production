<script setup>
import { ref, computed, onMounted } from 'vue'
import { getAll } from '../api.js'
import PageLayout from './PageLayout.vue'


const machines = ref([])
const departments = ref([])
const onlyActive = ref(false)
const loading = ref(true)
const error = ref('')

const visibleMachines = computed(() =>
  onlyActive.value ? machines.value.filter((m) => m.active) : machines.value
)

function departmentName(department_id) {
  return departments.value.find((d) => d.id === department_id)?.name || 'Unknown'
}

onMounted(() => {
  Promise.all([getAll('/machine/'), getAll('/department/')])
    .then((data) => {
      machines.value = data[0]
      departments.value = data[1]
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
  <PageLayout title="Machines" :loading="loading" :error="error">
    <template #controls>
      <label>
        <input type="checkbox" v-model="onlyActive" />
        Active Only
      </label>
    </template>

    <template #head>
      <th>Serial Number</th>
      <th>Department</th>
      <th>Installation Date</th>
      <th>Status</th>
    </template>

    <tr v-for="machine in visibleMachines" :key="machine.id">
      <td>{{ machine.serial_number }}</td>
      <td>{{ departmentName(machine.department) }}</td>
      <td>{{ machine.installation_date }}</td>
      <td>{{ machine.active ? 'Active' : 'Stopped' }}</td>
    </tr>

  </PageLayout>

</template>