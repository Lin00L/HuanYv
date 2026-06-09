<template>
  <div class="forgot-container">
    <div class="forgot-password-container">
      <!-- 左侧背景区 -->
      <div class="forgot-left">
        <div class="illustration">
          <div class="box">
            <img src="../assets/logo.png" alt="幻娱聚能站" style="height: 400px;width: 400px; opacity: 0.8;border-radius: 10px">
          </div>
        </div>
      </div>
      
      <!-- 右侧表单区 -->
      <div class="forgot-right">
        <h1>幻娱聚能站 - 忘记密码</h1>
        <p>在接收并输入正确的验证码后，我们将重置你的密码为123456</p>
        
        <form @submit.prevent="handleForgot" class="forgot-form">
          <div class="form-group">
            <label for="phone">手机号码</label>
            <input 
              id="phone" 
              type="text" 
              v-model="form.phone" 
              placeholder="请输入手机号码" 
              class="custom-input" />
          </div>
          
          <div class="form-group">
            <label for="captcha">验证码</label>
            <div class="captcha-container">
              <input 
                id="captcha" 
                type="text" 
                v-model="form.captcha" 
                placeholder="请输入验证码" 
                class="custom-input captcha-input" />
              <button 
                type="button" 
                @click="SendCaptcha" 
                class="captcha-btn">
                发送重置验证码
              </button>
            </div>
          </div>
          
          <div class="btn-container">
            <button 
              type="submit" 
              class="submit-btn">
              重置密码
            </button>
          </div>
        </form>
        
        <p class="go-back" @click="goBack">返回登录页</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios'; 
import { ElMessage } from 'element-plus'; 

const router = useRouter();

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

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/', 
  endpoints: {
    czmm: '/api/czmm', 
    captcha: '/api/cap'
  }
}

const form = reactive({
  phone: '',
  captcha: ''
});

const SendCaptcha = () => {
  const validatePhone = rules.phone[1].pattern.test(form.phone);
  if (!form.phone) {
    ElMessage.error(rules.phone[0].message);
    return;
  }
  if (!validatePhone) {
    ElMessage.error(rules.phone[1].message);
    return;
  }
  
  // 发送验证码请求
  axios.get(`${API_CONFIG.baseURL}${API_CONFIG.endpoints.captcha}`, {
    params: { phone: form.phone }
  })
  .then(response => {
    if (response.data.success) {
      ElMessage.success('验证码已发送，请注意查收');
    } else {
      ElMessage.error(response.data.message || '发送验证码失败');
    }
  });
};

const goBack = () => {
  router.push('/login'); 
}

const handleForgot = () => {
  const validatePhone = rules.phone[1].pattern.test(form.phone);
  const validateCaptcha = rules.captcha[1].pattern.test(form.captcha);
  
  if (!form.phone) {
    ElMessage.error(rules.phone[0].message);
    return;
  }
  if (!validatePhone) {
    ElMessage.error(rules.phone[1].message);
    return;
  }
  if (!form.captcha) {
    ElMessage.error(rules.captcha[0].message);
    return;
  }
  if (!validateCaptcha) {
    ElMessage.error(rules.captcha[1].message);
    return;
  }

  // 发送重置密码请求
  axios.post(`${API_CONFIG.baseURL}${API_CONFIG.endpoints.czmm}`, form)
   .then(response => {
      if (response.data.success) {
        ElMessage.success(response.data.message ||'验证码校验成功！密码已经重置成功...');
        setTimeout(() => {
          router.push('/login'); 
        }, 2000);
      } else {
        ElMessage.error(response.data.message || '验证码校验失败，请重试');
      }
    });
};

</script>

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

.forgot-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(to right, #2b5eea, #ffffff);
}

.forgot-password-container {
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

.forgot-left {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(120deg, #e0c3fc 0%, #8ec5fc 100%);
  border-radius: 24px 0 0 24px;
  overflow: hidden;
  position: relative;
}

.forgot-left::before {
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

.forgot-right {
  flex: 1;
  padding: 60px 50px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.forgot-right h1 {
  margin-bottom: 25px;
  font-size: 36px;
  font-weight: 700;
  color: var(--text-primary);
  text-align: center;
  position: relative;
}

.forgot-right h1::after {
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

.forgot-right p {
  font-size: 18px;
  color: var(--text-secondary);
  text-align: center;
  margin-bottom: 40px;
  line-height: 1.6;
}

.forgot-form {
  width: 100%;
  max-width: 450px;
  margin: 0 auto;
}

.form-group {
  margin-bottom: 28px;
  position: relative;
}

.forgot-form label {
  font-size: 18px;
  display: block;
  margin-bottom: 8px;
  color: var(--text-primary);
  font-weight: 500;
}

.forgot-form input {
  font-size: 16px;
  width: 100%;
  height: 52px;
  padding: 0 20px;
  border: 1px solid var(--border-light);
  border-radius: 14px;
  background: #F7FAFC;
  transition: var(--transition);
  box-sizing: border-box;
}

.forgot-form input:focus {
  outline: none;
  border-color: #A0BFFA;
  box-shadow: 0 0 0 4px rgba(79, 128, 255, 0.15);
  background: white;
}

.forgot-form input:hover {
  border-color: #CBD5E0;
}

.forgot-form input::placeholder {
  color: #A0AEC0;
}

/* Input icons */
.phone-field::before, 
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

.phone-field::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%234F80FF'%3E%3Cpath d='M12 12a5 5 0 1 1 0-10 5 5 0 0 1 0 10zm0-7a2 2 0 1 0 0 4 2 2 0 0 0 0-4z'/%3E%3Cpath d='M21 20a5 5 0 0 0-5-5H8a5 5 0 0 0-5 5h18zm-2 0H5a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3z'/%3E%3C/svg%3E");
}

.captcha-container {
  display: flex;
  gap: 12px;
}

.captcha-input {
  flex: 1;
}

.captcha-btn {
  flex-shrink: 0;
  width: 180px;
  height: 52px;
  background: linear-gradient(120deg, #4772e5 0%, #84bcfc 100%);
  color: white;
  border: none;
  border-radius: 14px;
  font-size: 16px;
  cursor: pointer;
  transition: var(--transition);
}

.captcha-btn:hover {
  background: #578fd5;
}

.btn-container {
  margin-top: 30px;
  display: flex;
  justify-content: center;
}

.submit-btn {
  font-size: 18px;
  width: 100%;
  max-width: 240px;
  padding: 14px;
  color: white;
  border: none;
  cursor: pointer;
  border-radius: 30px;
  background: linear-gradient(120deg, #d0a1ff 0%, #84bcfc 100%);
  transition: var(--transition);
}

.submit-btn:hover {
  background: linear-gradient(120deg, #c190f0 0%, #70a3e6 100%);
  transform: translateY(-2px);
  box-shadow: 0 6px 10px rgba(0, 0, 0, 0.1);
}

.go-back {
  margin-top: 30px;
  text-align: center;
  color: var(--accent);
  font-size: 16px;
  cursor: pointer;
  transition: var(--transition);
}

.go-back:hover {
  color: #4F80FF;
  text-decoration: underline;
}
</style>