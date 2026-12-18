<script setup>
    import { ref } from 'vue'
    import MachineList from './components/MachineList.vue'
    import DepartmentList from './components/DepartmentList.vue'
    import PartList from './components/PartList.vue'
    import BatchList from './components/BatchList.vue'

    const currentView = ref('machines')
</script>

<template>
  <button @click="currentView = 'machines'">Machines</button>
  <button @click="currentView = 'departments'">Departments</button>
  <button @click="currentView = 'parts'">Parts</button>
  <button @click="currentView = 'batches'">Batches</button>

  <MachineList v-if="currentView === 'machines'" />
  <DepartmentList v-else-if="currentView === 'departments'" />
  <PartList v-else-if="currentView === 'parts'" />
  <BatchList v-else-if="currentView === 'batches'" />
</template>

<style>
th,
td {
  border: 1px solid #ccc;
  padding: 4px 8px;
}
</style>