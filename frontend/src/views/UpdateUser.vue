<script setup>
import { ref, onMounted } from 'vue';
import { useRouter, useRoute } from 'vue-router';

const router = useRouter();
const route = useRoute();

// Data bohongan semua user, untuk simulasi pencarian data
const allUsers = [
  { id: 1, username: 'andi_dev', nama: 'Andi Wijaya', email: 'andi@email.com' },
  { id: 2, username: 'budi_s', nama: 'Budi Santoso', email: 'budi@email.com' },
  { id: 3, username: 'citra_p', nama: 'Citra Permata', email: 'citra@email.com' },
];

const form = ref({
  nama: '',
  email: '',
  username: ''
});

onMounted(() => {
  const userId = parseInt(route.params.id); // Ambil ID dari URL
  const userToUpdate = allUsers.find(user => user.id === userId);

  if (userToUpdate) {
    // Isi form dengan data pengguna yang ditemukan
    form.value.nama = userToUpdate.nama;
    form.value.email = userToUpdate.email;
    form.value.username = userToUpdate.username;
  } else {
    alert('User tidak ditemukan!');
    router.push('/dashboard');
  }
});

const handleUpdate = () => {
  console.log('Data yang akan diupdate:', form.value);
  alert('Data user berhasil diperbarui (simulasi)!');
  router.push('/dashboard');
};

const goBack = () => {
  router.push('/dashboard');
};
</script>

<template>
  <div class="container">
    <div class="box">
      <h1>UPDATE USER</h1>
      <form @submit.prevent="handleUpdate">
        <div class="input-group">
          <label for="nama">Nama Lengkap</label>
          <input type="text" id="nama" v-model="form.nama" required />
        </div>
        <div class="input-group">
          <label for="email">Email</label>
          <input type="email" id="email" v-model="form.email" required />
        </div>
        <div class="input-group">
          <label for="username">Username</label>
          <input type="text" id="username" v-model="form.username" required />
        </div>
        <div class="button-group">
          <button class="update-btn" type="submit">Update</button>
          <button class="back-btn" type="button" @click="goBack">Kembali</button>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
/* Menggunakan gaya yang sama seperti halaman Login/Register */
.container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f0f2f5;
}
.box {
  background: white;
  padding: 2.5rem;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
  text-align: center;
}
h1 {
  margin-bottom: 1.5rem;
  font-size: 1.5rem;
  color: #333;
}
.input-group {
  margin-bottom: 1.25rem;
  text-align: left;
}
label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: #555;
}
input {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ccc;
  border-radius: 4px;
  box-sizing: border-box;
}
.button-group {
  display: flex;
  gap: 1rem;
  margin-top: 1.5rem;
}
button {
  flex: 1;
  padding: 0.75rem;
  border: none;
  border-radius: 4px;
  font-size: 1rem;
  font-weight: bold;
  cursor: pointer;
  transition: background-color: 0.3s;
}
.update-btn {
  background-color: #007bff;
  color: white;
}
.update-btn:hover {
  background-color: #0056b3;
}
.back-btn {
  background-color: #6c757d;
  color: white;
}
.back-btn:hover {
  background-color: #5a6268;
}
</style>