<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();

const form = ref({
  nama: '',
  email: '',
  username: '',
  password: ''
});

const handleRegister = () => {
  // Untuk sekarang, kita hanya tampilkan data di console
  console.log('Data untuk registrasi:', form.value);
  alert('Registrasi berhasil (simulasi)! Anda akan diarahkan ke halaman Login.');
  // Arahkan pengguna ke halaman login setelah registrasi
  router.push('/login');
};
</script>

<template>
  <div class="container">
    <div class="box">
      <h1>REGISTRASI AKUN</h1>
      <form @submit.prevent="handleRegister">
        <div class="input-group">
          <label for="nama">Nama Lengkap</label>
          <input type="text" id="nama" v-model="form.nama" required placeholder="Masukkan nama lengkap" />
        </div>
        <div class="input-group">
          <label for="email">Email</label>
          <input type="email" id="email" v-model="form.email" required placeholder="Masukkan email" />
        </div>
        <div class="input-group">
          <label for="username">Username</label>
          <input type="text" id="username" v-model="form.username" required placeholder="Masukkan username" />
        </div>
        <div class="input-group">
          <label for="password">Password</label>
          <input type="password" id="password" v-model="form.password" required placeholder="Masukkan password" />
        </div>
        <button type="submit">Registrasi</button>
      </form>
    </div>
  </div>
</template>

<style scoped>
/* (Gaya CSS ada di bawah, setelah halaman Login) */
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
  box-sizing: border-box; /* Penting agar padding tidak merusak layout */
}
button {
  width: 100%;
  padding: 0.75rem;
  border: none;
  border-radius: 4px;
  background-color: #28a745;
  color: white;
  font-size: 1rem;
  font-weight: bold;
  cursor: pointer;
  transition: background-color 0.3s;
}
button:hover {
  background-color: #218838;
}
</style>