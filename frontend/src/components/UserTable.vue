<script setup>
defineProps({
  users: Array
});

const emit = defineEmits(['update', 'delete']);

const handleUpdate = (user) => {
  emit('update', user);
};

const handleDelete = (userId) => {
  if (confirm('Apakah Anda yakin ingin menghapus user ini?')) {
    emit('delete', userId);
  }
};
</script>

<template>
  <div class="table-wrapper">
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Username</th>
          <th>Nama Lengkap</th>
          <th>Email</th>
          <th>Aksi</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="user in users" :key="user.id">
          <td>{{ user.id }}</td>
          <td>{{ user.username }}</td>
          <td>{{ user.nama }}</td>
          <td>{{ user.email }}</td>
          <td>
            <button class="action-btn update" @click="handleUpdate(user)">U</button>
            <button class="action-btn delete" @click="handleDelete(user.id)">H</button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<style scoped>
.table-wrapper {
  overflow-x: auto;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 1rem;
}
th, td {
  border: 1px solid #ddd;
  padding: 0.75rem;
  text-align: left;
}
th {
  background-color: #f2f2f2;
  font-weight: bold;
}
tr:nth-child(even) {
  background-color: #f9f9f9;
}
.action-btn {
  margin-right: 5px;
  padding: 5px 10px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  color: white;
}
.update {
  background-color: #ffc107; /* Kuning */
}
.delete {
  background-color: #dc3545; /* Merah */
}
</style>