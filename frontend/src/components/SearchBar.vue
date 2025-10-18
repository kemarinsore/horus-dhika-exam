<script setup>
import { ref } from 'vue';

const emit = defineEmits(['search']);
const searchTerm = ref('');

const handleSearch = () => {
  emit('search', searchTerm.value);
};
</script>

<template>
  <div class="search-container">
    <input
      type="text"
      v-model="searchTerm"
      placeholder="Cari berdasarkan nama atau username..."
      @input="handleSearch"
    />
  </div>
</template>

<style scoped>
.search-container {
  margin-bottom: 1.5rem;
}
input {
  width: 100%;
  max-width: 400px;
  padding: 0.75rem;
  border: 1px solid #ccc;
  border-radius: 4px;
}
</style>