<template>
  <div class="container">
    <div class="register-container">
      <!-- 左侧背景区 -->
      <div class="register-left">
        <div class="illustration">
          <div class="box">
            <img src="../assets/logo.png" alt="幻娱聚能站" style="height: 400px;width: 400px; opacity: 0.8;border-radius: 10px">
          </div>
        </div>
      </div>
      
      <!-- 右侧表单区 -->
      <div class="register-right">
        <h1>幻娱聚能站 - 注册</h1>
        
        <form ref="registerForm" :model="form" class="register-form">
          <div class="form-group username-field">
            <label for="phone">手机号码</label>
            <input 
              id="phone"
              v-model="form.phone" 
              placeholder="请输入手机号码" 
              maxlength="11" 
              clearable 
              class="custom-input">
          </div>
          
          <div class="form-group password-field">
            <label for="password">密码</label>
            <input 
              id="password"
              v-model="form.password" 
              placeholder="请输入密码" 
              type="password" 
              clearable 
              class="custom-input">
          </div>
          
          <div class="form-group confirm-field">
            <label for="confirmPwd">确认密码</label>
            <input 
              id="confirmPwd"
              v-model="form.confirmPwd" 
              placeholder="请再次输入密码" 
              type="password" 
              clearable 
              class="custom-input">
          </div>
          
          <div class="form-group captcha-field">
            <label for="captcha">验证码</label>
            <div class="captcha-container">
              <input 
                id="captcha"
                v-model="form.captcha" 
                placeholder="请输入验证码" 
                clearable 
                class="custom-input captcha-input">
              
              <button 
                type="button" 
                @click="getCaptcha" 
                :disabled="countDown > 0" 
                class="captcha-btn">
                {{ countDown > 0 ? `${countDown}s后重试` : '获取验证码' }}
              </button>
            </div>
          </div>
          
          <div class="btn-container">
            <button 
              type="button" 
              @click="handleRegister" 
              class="register-btn">
              点击注册
            </button>
          </div>
        </form>
        
        <div class="login-link-container">
          <div class="login-link">
            <span>已有账号?</span>
            <a href="/login" class="login-text">立即登录</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import { ElMessage } from 'element-plus';
import axios from 'axios';

const form = reactive({
  phone: '',
  password: '',
  confirmPwd: '',
  captcha: ''
});

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/',
  endpoints: {
    register: '/api/register',
    captcha: '/api/cap'
  }
};

const rules = {
  phone: [
    {
      required: true,
      message: '请输入手机号码',
      trigger: 'blur'
    },
    {
      pattern: /^1[3-9]\d{9}$/,
      message: '请输入正确的11位手机号码',
      trigger: 'blur'
    }
  ],
  password: [
    {
      required: true,
      message: '请输入密码',
      trigger: 'blur'
    },
    {
      min: 6,
      max: 20,
      message: '密码长度在 6 到 20 个字符',
      trigger: 'blur'
    }
  ],
  captcha: [
    {
      required: true,
      message: '请输入验证码',
      trigger: 'blur'
    },
    {
      pattern: /^\d{4}$/,
      message: '请输入正确的4位验证码',
      trigger: 'blur'
    }
  ]
};

const countDown = ref(0);
let serverCaptcha = '';

const getCaptcha = async () => {
  if (!rules.phone[1].pattern.test(form.phone)) {
    ElMessage.warning(rules.phone[1].message);
    return;
  }

  try {
    const response = await axios.get(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.captcha}`,
      { params: { phone: form.phone } }
    );
    
    if (response.data.success) {
      ElMessage.success(response.data.message || '验证码已发送，请注意查收');
      countDown.value = 60;
      const timer = setInterval(() => {
        countDown.value--;
        if (countDown.value <= 0) {
          clearInterval(timer);
        }
      }, 1000);
    } else {
      ElMessage.error(response.data.message || '验证码发送失败');
    }
  } catch (error) {
    console.error('获取验证码失败:', error);
    ElMessage.error('网络错误，请稍后重试');
  }
};

const handleRegister = async () => {
  let te = 0;
  if (!rules.phone[1].pattern.test(form.phone) || form.phone === "") {
    ElMessage.error(rules.phone[1].message);
    te = 1;
  } else if (
    rules.password[1].min > form.password.length || 
    rules.password[1].max < form.password.length || 
    form.password === ""
  ) {
    ElMessage.error(rules.password[1].message);
    te = 1;
  } else if (form.password !== form.confirmPwd) {
    ElMessage.error('两次输入的密码不一致');
    te = 1;
  } else if (!rules.captcha[1].pattern.test(form.captcha) || form.captcha === "") {
    ElMessage.error(rules.captcha[1].message);
    te = 1;
  }
  
  if (te === 1) return;
    
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.register}`, 
      {
        phone: form.phone,
        password: form.password,
        captcha: form.captcha
      }
    );
    
    if (response.data.success) {
      ElMessage.success(response.data.message || '注册成功！即将跳转到登录页...');
      setTimeout(() => {
        window.location.href = '/login';
      }, 2000);
    } else {
      ElMessage.error(response.data.message || '注册失败，请重试');
    }
  } catch (error) {
    console.error('注册请求失败:', error);
    ElMessage.error('网络错误，请稍后重试');
  }
};
</script>

<style>
.el-message {
  font-size: 16px;
  padding: 12px 20px;
  width: auto;
}
</style>

<style scoped>
:root {
  --primary-gradient: linear-gradient(135deg, #4F80FF 0%, #8B54FF 100%);
  --secondary-gradient: linear-gradient(135deg, #5d8cff 0%, #9d70ff 100%);
  --accent: #6A5BFF;
  --text-primary: #2D3748;
  --text-secondary: #718096;
  --border-light: #E2E8F0;
  --shadow-sm: 0 4px 6px rgba(0, 0, 0, 0.05);
  --shadow-md: 0 10px 15px rgba(0, 0, 0, 0.1);
  --transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(to right, #2b5eea, #ffffff);
}

.register-container {
  display: flex;
  width: 1200px;
  height: 700px;
  margin: 0 auto;
  background-color: white;
  border-radius: 24px;
  box-shadow: var(--shadow-md);
  overflow: hidden;
  transition: var(--transition);
}

.register-left {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(120deg, #e0c3fc 0%, #8ec5fc 100%);
  border-radius: 24px 0 0 24px;
  overflow: hidden;
  position: relative;
}

.register-left::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255,255,255,0.15) 0%, transparent 60%);
}

.illustration {
  position: relative;
  text-align: center;
  z-index: 1;
}

.box {
  transform: scale(0.95);
  transition: transform 0.3s ease;
  filter: drop-shadow(0 8px 12px rgba(0,0,0,0.1));
}

.box:hover {
  transform: scale(1);
}

.register-right {
  flex: 1;
  padding: 60px 50px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.register-right h1 {
  margin-bottom: 45px;
  font-size: 36px;
  font-weight: 700;
  color: var(--text-primary);
  text-align: center;
  position: relative;
}

.register-right h1::after {
  content: '';
  position: absolute;
  bottom: -12px;
  left: 50%;
  transform: translateX(-50%);
  width: 60px;
  height: 4px;
  background: var(--primary-gradient);
  border-radius: 2px;
}

.register-form {
  width: 100%;
  max-width: 450px;
  margin: 0 auto;
}

.form-group {
  margin-bottom: 28px;
  position: relative;
}

.register-form label {
  font-size: 18px;
  display: block;
  margin-bottom: 8px;
  color: var(--text-primary);
  font-weight: 500;
}

.register-form input {
  font-size: 16px;
  width: 100%;
  height: 52px;
  padding: 0 20px 0 48px;
  border: 1px solid var(--border-light);
  border-radius: 14px;
  background: #F7FAFC;
  transition: var(--transition);
  box-sizing: border-box;
}

.register-form input:focus {
  outline: none;
  border-color: #A0BFFA;
  box-shadow: 0 0 0 4px rgba(79, 128, 255, 0.15);
  background: white;
}

.register-form input:hover {
  border-color: #CBD5E0;
}

.register-form input::placeholder {
  color: #A0AEC0;
}

/* Input icons */
.username-field::before, 
.phone-field::before, 
.password-field::before, 
.confirm-field::before,
.captcha-field::before {
  content: '';
  position: absolute;
  width: 24px;
  height: 24px;
  left: 16px;
  top: 38px;
  background-repeat: no-repeat;
  background-position: center;
  background-size: contain;
  z-index: 2;
}

.username-field::before, .phone-field::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%234F80FF'%3E%3Cpath d='M12 12a5 5 0 1 1 0-10 5 5 0 0 1 0 10zm0-7a2 2 0 1 0 0 4 2 2 0 0 0 0-4z'/%3E%3Cpath d='M21 20a5 5 0 0 0-5-5H8a5 5 0 0 0-5 5h18zm-2 0H5a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3z'/%3E%3C/svg%3E");
}

.password-field::before, 
.confirm-field::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%234F80FF'%3E%3Cpath d='M7 10V8a5 5 0 1 1 10 0v2h1a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3v-7a3 3 0 0 1 3-3h1zm6 6a2 2 0 1 0 0-4 2 2 0 0 0 0 4zm-5-6h8V8a4 4 0 1 0-8 0v2z'/%3E%3C/svg%3E");
}

.captcha-field::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%234F80FF'%3E%3Cpath d='M6 4h12a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm0 2v3h12V6H6zm0 5v7h7v-2H8v-5H6zm10 0v2h2v5h-2v2h3a1 1 0 0 0 1-1V6a1 1 0 0 0-1-1h-3v3h1a1 1 0 0 1 0 2h-1z'/%3E%3C/svg%3E");
}

.captcha-container {
  display: flex;
  gap: 12px;
}

.captcha-input {
  flex: 1;
  padding-right: 10px;
}

.captcha-btn {
  margin-left: 20px;
  background: linear-gradient(120deg, #4772e5 0%, #84bcfc 100%);
  color: white;
  border: none;
  border-radius: 20px;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
  min-width: 120px;
}

.captcha-btn:disabled {
  background: #cccccc;
  cursor: not-allowed;
}

.captcha-btn:hover:not(:disabled) {
  background: #e2e8f0;
  color: var(--accent);
}


.btn-container {
  margin-top: 40px;
  text-align: center; /* 新增：确保按钮居中 */
}

.register-btn {
  width: 180px;
  height: 50px;
  font-size: 18px;
  border-radius: 30px;
  background: linear-gradient(120deg, #d0a1ff 0%, #84bcfc 100%);
  border: none;
  color: white;
  font-weight: 500;
  /* 以下为新增样式，确保按钮正确居中 */
  display: inline-block;
  margin: 0 auto;
  transition: background 0.3s ease;
}

.register-btn:hover {
  background: #578fd5;
}

/* 新增容器用于更好地控制登录链接的间距 */
.login-link-container {
  margin-top: 40px;
  text-align: center;
}

.login-link {
  font-size: 16px;
  color: var(--text-secondary);
  display: inline-block; /* 确保内联元素正确居中 */
}

.login-text {
  margin-left: 8px;
  color: var(--accent);
  text-decoration: none;
  font-weight: 500;
  transition: var(--transition);
  display: inline-block;
}

.login-text:hover {
  color: #4F80FF;
  text-decoration: underline;
}
</style>