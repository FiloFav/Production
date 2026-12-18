<script setup>
defineProps(['title', 'loading', 'error'])
</script>

<template>
    <h1>{{ title }}</h1>
    <p v-if="loading">Loading...</p>
    <p v-else-if="error">{{ error }}. <a href="/api-auth/login/?next=/">Log in</a></p>
    <div v-else>
        <slot name="controls" />
        <table>
            <tr>
                <slot name="head" />
            </tr>
            <slot />
        </table>
    </div>
</template>