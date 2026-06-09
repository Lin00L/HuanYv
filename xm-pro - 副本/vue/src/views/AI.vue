<template>
  <div class="ai-main-container">
    <div class="ai-center-wrapper">
      <div class="ai-assistant-container">
        <header class="app-header">
          <div class="header-content">
            <h1>AI 助手</h1>
            <div class="ai-info">
              <span class="ai-icon">🤖</span>
              <span class="ai-name">小娱助手</span>
            </div>
          </div>
        </header>

        <main class="chat-container">
          <div class="message-list" ref="messageList">
            <div
                v-for="(message, index) in messages"
                :key="index"
                :class="['message', message.role]"
            >
              <div class="message-avatar">
                <span v-if="message.role === 'user'">👤</span>
                <span v-else>🤖</span>
              </div>
              <div class="message-content">
                <div class="message-text" v-html="message.content"></div>
                <div class="message-time">{{ formatTime(message.timestamp) }}</div>
              </div>
            </div>
            <div v-if="loading" class="message ai">
              <div class="message-avatar">🤖</div>
              <div class="message-content">
                <div class="message-text typing">
                  <span class="dot"></span>
                  <span class="dot"></span>
                  <span class="dot"></span>
                </div>
              </div>
            </div>
          </div>

          <div class="input-area">
            <div class="input-container">
              <textarea
                  v-model="userInput"
                  @keydown.enter.exact.prevent="sendMessage"
                  @keyup.enter.shift.exact.prevent="insertNewLine"
                  placeholder="输入您的问题..."
                  rows="1"
                  ref="textarea"
                  @input="adjustTextareaHeight"
              ></textarea>
              <button @click="sendMessage" :disabled="!userInput.trim() || loading">
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="white" width="24" height="24">
                  <path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/>
                </svg>
              </button>
            </div>
          </div>
        </main>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue';
import axios from 'axios';

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/',
  endpoints: {
    ai: '/api/ai',
    aifx: '/api/aifx'
  }
}

const messages = ref([]);
const userInput = ref('');
const loading = ref(false);
const textarea = ref(null);
const messageList = ref(null);

onMounted(async () => {
  messages.value.push({
    role: 'ai',
    content: '你好！我是AI助手，有什么可以帮您的吗？',
    timestamp: new Date()
  });
  
  loading.value = true;
  scrollToBottom();
  
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.aifx}`,
      { phone: localStorage.getItem('phone') }
    );
    
    messages.value.push({
      role: 'ai',
      content: response.data,
      timestamp: new Date()
    });
  } catch (error) {
    console.error('获取欢迎信息失败:', error);
    messages.value.push({
      role: 'ai',
      content: '很高兴为您服务！',
      timestamp: new Date()
    });
  } finally {
    loading.value = false;
    scrollToBottom();
    
    if (textarea.value) {
      textarea.value.focus();
    }
  }
});

const formatTime = (date) => {
  return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
};

const insertNewLine = () => {
  userInput.value += '\n';
  adjustTextareaHeight();
};

const adjustTextareaHeight = () => {
  const textareaEl = textarea.value;
  textareaEl.style.height = 'auto';
  textareaEl.style.height = `${Math.min(textareaEl.scrollHeight, 150)}px`;
};

const scrollToBottom = () => {
  nextTick(() => {
    if (messageList.value) {
      messageList.value.scrollTo({
        top: messageList.value.scrollHeight,
        behavior: 'smooth'
      });
    }
  });
};

const AIResponse = async (message) => {
  loading.value = true;
  scrollToBottom();
  
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.ai}`,
      { keyword: message }
    );

    const safeContent = response.data;
    
    messages.value.push({
      role: 'ai',
      content: safeContent,
      timestamp: new Date()
    });
  } catch (error) {
    console.error('API请求错误:', error);
    messages.value.push({
      role: 'ai',
      content: '抱歉，暂时无法处理您的请求，请稍后再试。',
      timestamp: new Date()
    });
  } finally {
    loading.value = false;
    scrollToBottom();
  }
};

const sendMessage = () => {
  if (!userInput.value.trim() || loading.value) return;

  const safeInput = userInput.value;
  
  messages.value.push({
    role: 'user',
    content: safeInput,
    timestamp: new Date()
  });

  const originalMessage = userInput.value.trim();
  userInput.value = '';
  adjustTextareaHeight();
  scrollToBottom();
  AIResponse(originalMessage);
};
</script>

<style scoped>
/* 全局居中容器 */
.ai-main-container {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  height: 100%;
  padding: 20px;
  background: linear-gradient(135deg, #f0f5ff, #f8faff);
}

.ai-center-wrapper {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  max-width: 1800px;
}

/* AI助手容器 */
.ai-assistant-container {
  width: 100%;
  max-width: 1600px;
  height: 90vh;
  min-height: 700px;
  display: flex;
  flex-direction: column;
  background-color: white;
  box-shadow: 0 15px 40px rgba(91, 132, 243, 0.25);
  border-radius: 20px;
  overflow: hidden;
  margin: 0 auto;
}

/* 头部样式 */
.app-header {
  background: linear-gradient(to right, #5b84f3, #7b52f0);
  color: white;
  padding: 20px;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 20px;
}

.app-header h1 {
  font-size: 28px;
  font-weight: 600;
  letter-spacing: 0.5px;
}

.ai-info {
  display: flex;
  align-items: center;
  gap: 10px;
  background: rgba(255, 255, 255, 0.15);
  padding: 8px 15px;
  border-radius: 30px;
  backdrop-filter: blur(5px);
}

.ai-icon {
  font-size: 24px;
}

.ai-name {
  font-size: 20px;
  font-weight: 500;
}

/* 聊天容器 */
.chat-container {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: linear-gradient(to bottom, #f8faff, #f0f5ff);
}

.message-list {
  flex: 1;
  padding: 25px 30px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 消息样式 */
.message {
  display: flex;
  max-width: 85%;
  animation: fadeIn 0.3s ease-out;
}

.message.user {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.message-avatar {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: #7b52f0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 22px;
  flex-shrink: 0;
  margin: 0 15px;
}

.message.user .message-avatar {
  background: #5b84f3;
}

.message-content {
  max-width: calc(100% - 80px);
}

.message-text {
  padding: 16px 20px;
  border-radius: 16px;
  line-height: 1.7;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  font-size: 18px;
  max-width: 100%;
  word-break: break-word;
  transition: transform 0.2s ease;
}

.user .message-text {
  background: linear-gradient(to right, #5b84f3, #6a5bff);
  color: white;
  border-bottom-right-radius: 4px;
}

.ai .message-text {
  background: linear-gradient(to right, #f1f5ff, #ffffff);
  color: #2c3e50;
  border-bottom-left-radius: 4px;
  box-shadow: 0 2px 8px rgba(91, 132, 243, 0.1);
}

.message-time {
  font-size: 14px;
  color: #718096;
  margin-top: 8px;
  padding: 0 10px;
  text-align: right;
}

.user .message-time {
  text-align: right;
}

.ai .message-time {
  text-align: left;
}

/* 输入区域 */
.input-area {
  padding: 20px 30px;
  background-color: white;
  border-top: 1px solid #e2e8f0;
}

.input-container {
  display: flex;
  gap: 15px;
  align-items: flex-end;
  max-width: 1400px;
  margin: 0 auto;
}

.input-area textarea {
  flex: 1;
  border: 1px solid #e2e8f0;
  border-radius: 24px;
  padding: 16px 24px;
  resize: none;
  outline: none;
  font-size: 16px;
  line-height: 1.5;
  transition: all 0.3s;
  max-height: 150px;
  background: #f8fafc;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.05);
}

.input-area textarea:focus {
  border-color: #5b84f3;
  box-shadow: 0 0 0 3px rgba(91, 132, 243, 0.15);
}

.input-area button {
  width: 55px;
  height: 55px;
  border-radius: 50%;
  background: linear-gradient(to right, #5b84f3, #6a5bff);
  color: white;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s;
  box-shadow: 0 4px 10px rgba(91, 132, 243, 0.3);
}

.input-area button:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(91, 132, 243, 0.4);
}

.input-area button:disabled {
  background: #cbd5e0;
  cursor: not-allowed;
  box-shadow: none;
}

/* 打字动画 */
.typing {
  display: flex;
  align-items: center;
  padding: 12px 16px;
}

.dot {
  width: 10px;
  height: 10px;
  background-color: #5b84f3;
  border-radius: 50%;
  margin: 0 4px;
  animation: bounce 1.4s infinite ease-in-out;
}

.dot:nth-child(1) { animation-delay: -0.32s; }
.dot:nth-child(2) { animation-delay: -0.16s; }

/* 动画 */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes bounce {
  0%, 80%, 100% { transform: translateY(0); }
  40% { transform: translateY(-10px); }
}

/* 响应式设计 */
@media (max-width: 992px) {
  .ai-assistant-container {
    height: 85vh;
  }
  
  .message {
    max-width: 90%;
  }
  
  .message-avatar {
    width: 42px;
    height: 42px;
    font-size: 20px;
    margin: 0 12px;
  }
  
  .message-text {
    font-size: 17px;
    padding: 14px 18px;
  }
}

@media (max-width: 768px) {
  .ai-main-container {
    padding: 10px;
  }
  
  .ai-assistant-container {
    height: 100vh;
    border-radius: 0;
    margin: 0;
  }
  
  .app-header {
    padding: 15px;
  }
  
  .app-header h1 {
    font-size: 24px;
  }
  
  .ai-name {
    font-size: 16px;
  }
  
  .message-list {
    padding: 20px 15px;
    gap: 15px;
  }
  
  .message-avatar {
    width: 38px;
    height: 38px;
    font-size: 18px;
    margin: 0 10px;
  }
  
  .message-text {
    font-size: 16px;
    padding: 12px 16px;
  }
  
  .input-area {
    padding: 15px;
  }
  
  .input-area textarea {
    padding: 12px 18px;
    font-size: 15px;
  }
  
  .input-area button {
    width: 48px;
    height: 48px;
  }
  
  .input-container {
    gap: 10px;
  }
}
</style>