<script setup>
import { ref, computed } from 'vue';
import SearchBar from '../components/SearchBar.vue';
import UserTable from '../components/UserTable.vue';

const router = useRouter();

// Data bohongan (mock data) untuk ditampilkan
const allUsers = ref([
  { id: 1, username: 'andi_dev', nama: 'Andi Wijaya', email: 'andi@email.com' },
  { id: 2, username: 'budi_s', nama: 'Budi Santoso', email: 'budi@email.com' },
  { id: 3, username: 'citra_p', nama: 'Citra Permata', email: 'citra@email.com' },
]);

const searchQuery = ref('');

// Fungsi untuk memfilter pengguna berdasarkan pencarian
const filteredUsers = computed(() => {
  if (!searchQuery.value) {
    return allUsers.value;
  }
  const query = searchQuery.value.toLowerCase();
  return allUsers.value.filter(user =>
    user.nama.toLowerCase().includes(query) ||
    user.username.toLowerCase().includes(query)
  );
});

const handleSearch = (query) => {
  searchQuery.value = query;
};

const handleUpdateUser = (user) => {
  router.push(`/update/${user.id}`);
  // Nanti kita akan arahkan ke halaman UpdateUser
  // router.push(`/update/${user.id}`);
};

const handleDeleteUser = (userId) => {
  console.log(`Menghapus user dengan ID: ${userId}`);
  // Logika untuk menghapus user dari array allUsers
  allUsers.value = allUsers.value.filter(user => user.id !== userId);
  alert(`User dengan ID ${userId} berhasil dihapus (simulasi).`);
};
</script>

<template>
  <div class="dashboard-container">
    <h1>DASHBOARD PENGGUNA</h1>
    <SearchBar @search="handleSearch" />
    <UserTable
      :users="filteredUsers"
      @update="handleUpdateUser"
      @delete="handleDeleteUser"
    />
  </div>
</template>

<style scoped>
.dashboard-container {
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}
h1 {
  text-align: center;
  margin-bottom: 2rem;
}
</style>