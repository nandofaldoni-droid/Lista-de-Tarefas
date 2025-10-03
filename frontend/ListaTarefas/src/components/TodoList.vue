<template>
  <div class="todo-container">
    <h2>Lista de Tarefas</h2>

    <form @submit.prevent="addTodo">
      <input v-model="newTodo" placeholder="Nova tarefa" required />
      <button type="submit">Adicionar</button>
    </form>

    <ul>
      <li v-for="todo in todos" :key="todo._id">
        <input
          type="checkbox"
          :checked="todo.done"
          @change="toggleDone(todo)"
        />
        <span :style="{ textDecoration: todo.done ? 'line-through' : 'none' }">
          {{ todo.title }}
        </span>
        <button @click="deleteTodo(todo._id)">🗑️</button>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const baseURL = 'http://localhost:5000/todos'
const todos = ref([])
const newTodo = ref('')

const fetchTodos = async () => {
  const res = await axios.get(baseURL)
  todos.value = res.data
}

const addTodo = async () => {
  await axios.post(baseURL, {
    title: newTodo.value,
    done: false,
  })
  newTodo.value = ''
  fetchTodos()
}

const deleteTodo = async (id) => {
  await axios.delete(`${baseURL}/${id}`)
  fetchTodos()
}

const toggleDone = async (todo) => {
  await axios.put(`${baseURL}/${todo._id}`, {
    ...todo,
    done: !todo.done,
  })
  fetchTodos()
}

onMounted(fetchTodos)
</script>

<style scoped>
.todo-container {
  max-width: 500px;
  margin: auto;
  font-family: Arial;
}

form {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}

button {
  cursor: pointer;
}
</style>
