<template>
  <div class="todo-app">
    <h1>我的精美任务清单</h1>
    
    <div class="input-section">
      <el-input 
        v-model="newTask" 
        placeholder="请输入新任务，按回车添加" 
        size="large"
        clearable
        @keyup.enter="addTask"
      >
        <template #append>
          <el-button type="primary" @click="addTask">添加</el-button>
        </template>
      </el-input>
    </div>

    <ul class="task-list">
      <TaskItem
        v-for="(task, index) in tasks"
        :key="task.id"
        :task="task"
        :index="index"
        @delete-task="deleteTask"
      />
    </ul>

    <el-empty v-if="tasks.length === 0" description="当前没有任务，快去添加吧！" />
  </div>
</template>

<script>
import TaskItem from './components/TaskItem.vue';
import axios from 'axios'; // 👈 【修复1】：给外卖小哥发通行证
import { ElMessage } from 'element-plus'; // 👈 【修复2】：引入正确的弹窗组件

export default {
  name: 'App',
  components: {
    TaskItem
  },
  data() {
    return {
      newTask: '',
      tasks: [] // 把假数据清空，咱们以后只看真数据！
    }
  },
  // 👈 【重磅升级】：网页一打开，就自动去找 Python 要数据！
  mounted() {
    this.fetchTasks();
  },
  methods: {
    // 新增：从数据库获取任务的函数
    async fetchTasks() {
      try {
        const response = await axios.get('http://127.0.0.1:5000/get_tasks');
        this.tasks = response.data; // 把数据库里的任务放到网页上
      } catch (error) {
        console.error("获取任务失败：", error);
      }
    },
    
    async addTask() {
      console.log("准备添加任务：", this.newTask); // 警报器

      if (this.newTask.trim() === '') {
        ElMessage.warning('任务内容不能为空哦！'); // 修复后的弹窗
        return;
      }
      
      const newTaskObj = {
        id: Date.now(),
        name: this.newTask
      };

      try {
        // 👈 【修复3】：直接使用 axios.post，不加 this
        const response = await axios.post('http://127.0.0.1:5000/add_task', newTaskObj);
        
        if (response.data.status === 'success') {
          this.tasks.push(newTaskObj); 
          this.newTask = '';
          ElMessage.success('已永久存入数据库！'); // 修复后的成功弹窗
        }
      } catch (error) {
        console.error("后端报错详情：", error);
        ElMessage.error('连接服务器失败，请检查后端是否跑起来了！');
      }
    },
    
    async deleteTask(index) {
      // 1. 先抓出你要删除的那个任务到底是谁（我们需要它的 id）
      const taskToDelete = this.tasks[index]; 

      try {
        // 2. 派外卖小哥去给 5000 端口送信，要求删除对应 id 的任务
        const response = await axios.delete(`http://127.0.0.1:5000/delete_task/${taskToDelete.id}`);
        
        // 3. 只有当后厨回信说“删掉啦”，前端才把画面上的这一行撤掉
        if (response.data.status === 'success') {
          this.tasks.splice(index, 1);
          ElMessage.success('斩草除根！数据库里的记录已销毁！');
        }
      } catch (error) {
        console.error("删除报错：", error);
        ElMessage.error('删除指令发送失败，看看后端重启了吗？');
      }
    }
  }
}
</script>

<style>
.todo-app {
  max-width: 600px;
  margin: 50px auto;
  font-family: Arial, sans-serif;
}
h1 {
  text-align: center;
  color: #409EFF; 
  margin-bottom: 30px;
}
.input-section {
  margin-bottom: 20px;
}
.task-list {
  list-style-type: none;
  padding: 0;
}
</style>