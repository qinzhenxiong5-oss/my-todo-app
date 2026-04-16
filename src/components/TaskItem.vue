<template>
  <li class="task-item">
    <el-tag size="large" type="info" class="task-text">{{ task.name }}</el-tag>
    
    <el-button type="danger" size="small" @click="handleDelete" plain>删除</el-button>
  </li>
</template>

<script>
export default {
  name: 'TaskItem',
  props: {
    task: Object,
    index: Number
  },
  methods: {
    handleDelete() {
      this.$emit('delete-task', this.index);
    }
  }
}
</script>

<style scoped>
.task-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 15px;
  background-color: #fff;
  border-radius: 8px; /* 加点圆角 */
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1); /* 加点好看的阴影 */
  margin-bottom: 15px;
  transition: all 0.3s;
}
.task-item:hover {
  transform: translateY(-2px); /* 鼠标放上去稍微上浮的特效 */
  box-shadow: 0 4px 16px 0 rgba(0, 0, 0, 0.15);
}
.task-text {
  flex: 1; /* 让标签占满剩余空间 */
  margin-right: 15px;
  text-align: left;
}
</style>