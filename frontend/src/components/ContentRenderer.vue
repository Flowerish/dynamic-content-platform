<template>
  <div class="content-renderer">
    <div class="content-header">
      <h1 class="content-title">{{ title }}</h1>
      <div class="content-meta">
        <span class="version-badge">版本 {{ version }}</span>
        <span v-if="metadata.author" class="author">
          作者: {{ metadata.author }}
        </span>
        <span v-if="metadata.category" class="category">
          分类: {{ metadata.category }}
        </span>
      </div>
    </div>
    
    <div class="content-body" v-html="formattedContent"></div>
    
    <div class="content-actions">
      <button @click="toggleEdit" class="btn-edit">
        {{ isEditing ? '取消编辑' : '编辑内容' }}
      </button>
    </div>
    
    <div v-if="isEditing" class="edit-panel">
      <div class="edit-field">
        <label>标题：</label>
        <input v-model="editData.title" type="text" class="edit-input" />
      </div>
      
      <div class="edit-field">
        <label>内容：</label>
        <textarea v-model="editData.content" class="edit-textarea" rows="10"></textarea>
      </div>
      
      <div class="edit-field">
        <label>作者：</label>
        <input v-model="editData.metadata.author" type="text" class="edit-input" />
      </div>
      
      <div class="edit-field">
        <label>分类：</label>
        <input v-model="editData.metadata.category" type="text" class="edit-input" />
      </div>
      
      <div class="edit-actions">
        <button @click="saveChanges" class="btn-save">保存更改</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'

const props = defineProps({
  title: {
    type: String,
    required: true
  },
  content: {
    type: String,
    required: true
  },
  metadata: {
    type: Object,
    default: () => ({})
  },
  version: {
    type: Number,
    default: 1
  }
})

const emit = defineEmits(['update'])

const isEditing = ref(false)
const editData = ref({
  title: '',
  content: '',
  metadata: {}
})

const formattedContent = computed(() => {
  return props.content
})

const toggleEdit = () => {
  if (!isEditing.value) {
    // 进入编辑模式，复制当前数据
    editData.value = {
      title: props.title,
      content: props.content,
      metadata: { ...props.metadata }
    }
  }
  isEditing.value = !isEditing.value
}

const saveChanges = () => {
  emit('update', editData.value)
  isEditing.value = false
}

// 监听 props 变化，重置编辑数据
watch(() => [props.title, props.content, props.metadata], () => {
  if (!isEditing.value) {
    editData.value = {
      title: props.title,
      content: props.content,
      metadata: { ...props.metadata }
    }
  }
}, { immediate: true })
</script>

<style scoped>
.content-renderer {
  background: white;
  border-radius: 20px;
  overflow: hidden;
}

.content-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 2rem;
}

.content-title {
  font-size: 2.5rem;
  margin-bottom: 1rem;
}

.content-meta {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
  font-size: 0.9rem;
}

.version-badge {
  background: rgba(255, 255, 255, 0.2);
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
}

.author, .category {
  opacity: 0.9;
}

.content-body {
  padding: 2rem;
  line-height: 1.8;
  color: #333;
}

.content-body h1 {
  font-size: 2rem;
  margin-bottom: 1rem;
  color: #333;
}

.content-body p {
  margin-bottom: 1rem;
}

.content-body ul {
  margin-left: 2rem;
  margin-bottom: 1rem;
}

.content-body li {
  margin-bottom: 0.5rem;
}

.content-actions {
  padding: 1rem 2rem;
  border-top: 1px solid #eee;
}

.btn-edit {
  background: transparent;
  color: #667eea;
  border: 2px solid #667eea;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-edit:hover {
  background: #667eea;
  color: white;
}

.edit-panel {
  background: #f8f9fa;
  padding: 2rem;
  border-top: 2px solid #667eea;
}

.edit-field {
  margin-bottom: 1.5rem;
}

.edit-field label {
  display: block;
  font-weight: 600;
  margin-bottom: 0.5rem;
  color: #333;
}

.edit-input, .edit-textarea {
  width: 100%;
  padding: 0.75rem;
  border: 2px solid #ddd;
  border-radius: 8px;
  font-size: 1rem;
  transition: border-color 0.3s ease;
}

.edit-input:focus, .edit-textarea:focus {
  outline: none;
  border-color: #667eea;
}

.edit-textarea {
  font-family: inherit;
  resize: vertical;
}

.edit-actions {
  text-align: center;
}

.btn-save {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 1rem 2rem;
  border-radius: 8px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.3s ease;
}

.btn-save:hover {
  transform: translateY(-2px);
}
</style>
