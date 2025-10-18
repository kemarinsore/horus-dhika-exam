import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import Dashboard from '../views/Dashboard.vue' 
import UpdateUser from '../views/UpdateUser.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/login'
    },
    {
      path: '/login',
      name: 'login',
      component: Login
    },
    {
      path: '/register',
      name: 'register',
      component: Register
    },
    { // <-- Tambahkan blok rute baru ini
      path: '/dashboard',
      name: 'dashboard',
      component: Dashboard
    },
    { // <-- Tambahkan blok rute baru ini
      path: '/update/:id', // :id berarti ini adalah parameter dinamis
      name: 'update-user',
      component: UpdateUser
    }
  ]
})

export default router