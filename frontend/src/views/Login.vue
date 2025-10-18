<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();

const form = ref({
  username: '',
  password: ''
});

const handleLogin = () => {
  // Simulasi login berhasil
  console.log('Data untuk login:', form.value);
  alert('Login berhasil (simulasi)! Anda akan diarahkan ke Dashboard.');
  // Nanti kita arahkan ke dashboard
  // router.push('/dashboard');
};

const goToRegister = () => {
  router.push('/register');
};
</script>

<template>
  <div class="container">
    <div class="box">
      <h1>LOGIN</h1>
      <form @submit.prevent="handleLogin">
        <div class="input-group">
          <label for="username">Username</label>
          <input type="text" id="username" v-model="form.username" required placeholder="Masukkan username" />
        </div>
        <div class="input-group">
          <label for="password">Password</label>
          <input type="password" id="password" v-model="form.password" required placeholder="Masukkan password" />
        </div>
        <div class="button-group">
          <button class="login-btn" type="submit">Login</button>
          <button class="register-btn" type="button" @click="goToRegister">Registrasi</button>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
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
  transition: background-color 0.3s;
}
.login-btn {
  background-color: #007bff;
  color: white;
}
.login-btn:hover {
  background-color: #0056b3;
}
.register-btn {
  background-color: #6c757d;
  color: white;
}
.register-btn:hover {
  background-color: #5a6268;
}
</style>