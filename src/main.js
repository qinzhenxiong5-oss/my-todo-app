import { createApp } from 'vue'
import App from './App.vue'

// 1. 引入 Element Plus 的核心组件
import ElementPlus from 'element-plus'
// 2. 引入 Element Plus 的样式文件（非常重要，没它没样式）
import 'element-plus/dist/index.css'
import axios from 'axios' // 引入 axios
const app = createApp(App)
app.config.globalProperties.axios = axios
// 3. 告诉 Vue，我要全局使用 Element Plus
app.use(ElementPlus)

app.mount('#app')