<template>
  <div class="container">
    <div class="login-container">
      <div class="register-left">
        <div class="illustration">
          <div class="box">
            <img src="../assets/logo.png" alt="" style="height: 400px;width: 400px; opacity: 0.8;border-radius: 10px">
          </div>
        </div>
      </div>
      <div class="login-right">
        <h1>幻娱聚能站</h1>
        <form class="login-form" :rules="rules" ref="formRef">
          <div class="form-group">
            <label for="phone">手机号码</label>
            <input
                type="phone"
                id="phone"
                v-model="form.phone"
                placeholder="请输入手机号码"
                maxlength="11"
                clearable
                class="custom-input"/>
          </div>
          <div class="form-group">
            <label for="password">密码</label>
            <input type="password" id="password" v-model="form.password" placeholder="请输入密码" clearable class="custom-input"/>
          </div>
          <div class="forget">
            <a href="/password" style="float: left;margin-left: 20px">忘记密码</a>
            <a href="/register" style="float: right;margin-right: 40px">立即注册</a>
          </div>
          <div class="btn-container">
            <button type="button" class="login-btn" @click="handleLogin">点击登录</button>
          </div>
        </form>
      </div>
    </div>
  </div>

</template>

<script setup>
import { reactive, ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { ElForm, ElMessage, ElInput } from "element-plus"; // 添加ElInput
import axios from 'axios';

const router = useRouter();
const formRef = ref(null);
const loading = ref(false);
const rememberPassword = ref(false);

const welcomeInfo = reactive({
  title: 'hhhh嘎嘎嘎',
  message: '欢更改'
});

onMounted(async () => {
  try {
    const response = await axios.get('http://localhost:5000/api/welcome');
    welcomeInfo.title = response.data.title;
    welcomeInfo.message = response.data.message;
  } catch (error) {
    console.error('API错误:', error);
  }
});

const form = reactive({
  phone: '',
  password: '',
});

const handleLogin = async () => {
  
    let te=0
    if (!rules.phone[1].pattern.test(form.phone) || form.phone=="") {
      ElMessage.error(rules.phone[1].message);
      te=1
    }
    else if ((rules.password[1].min>form.password.length || rules.password[1].max<form.password.length) || form.password==""){
      ElMessage.error(rules.password[1].message);
      te=1
    }
    if (te===1){
      return;
    }

  loading.value = true;

  try {
    const response = await axios.post('http://localhost:5000/api/login', {
      phone: form.phone,
      password: form.password
    });
    
    if (response.data.success) {
      ElMessage.success(response.data.message || '登录成功');
      
      const responsess = await axios.post('http://localhost:5000/api/loginstatus', {
      phone: form.phone
    })
      localStorage.setItem("id",responsess.data.id)
      localStorage.setItem("phone",form.phone)
      router.push('/home/first');
    } else {
      ElMessage.error(response.data.message || '登录失败，请检查账号密码');
    }
  } catch (error) {
    console.error('登录请求失败:', error);
    
    let errorMsg = '登录请求失败，请稍后重试';
    if (error.response) {
      if (error.response.status === 401) {
        errorMsg = response.data.message ||'用户名或密码错误';
      } else if (error.response.status >= 500) {
        errorMsg = response.data.message ||'服务器内部错误';
      }
    }
    
    ElMessage.error(errorMsg);
  } finally {
    loading.value = false;
  }
};

const rules = reactive({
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
  ]
})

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

.login-container {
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

.login-right {
  flex: 1;
  padding: 60px 50px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.login-right h1 {
  margin-bottom: 45px;
  font-size: 36px;
  font-weight: 700;
  color: var(--text-primary);
  text-align: center;
  position: relative;
}

.login-right h1::after {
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

.login-form {
  width: 100%;
  max-width: 450px;
  margin: 0 auto;
}

.form-group {
  margin-bottom: 28px;
  position: relative;
}

.login-form label {
  font-size: 18px;
  display: block;
  margin-bottom: 8px;
  color: var(--text-primary);
  font-weight: 500;
}

.login-form input {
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

.login-form input:focus {
  outline: none;
  border-color: #A0BFFA;
  box-shadow: 0 0 0 4px rgba(79, 128, 255, 0.15);
  background: white;
}

.login-form input:hover {
  border-color: #CBD5E0;
}

.custom-input {
  padding-left: 48px !important;
}

.custom-input::placeholder {
  color: #A0AEC0;
}

.form-group::before {
  content: '';
  position: absolute;
  width: 24px;
  height: 24px;
  left: 16px;
  top: 38px;
  background-repeat: no-repeat;
  background-position: center;
  background-size: contain;
}

.form-group:nth-child(1)::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%234F80FF'%3E%3Cpath d='M12 12a5 5 0 1 1 0-10 5 5 0 0 1 0 10zm0-7a2 2 0 1 0 0 4 2 2 0 0 0 0-4z'/%3E%3Cpath d='M21 20a5 5 0 0 0-5-5H8a5 5 0 0 0-5 5h18zm-2 0H5a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3z'/%3E%3C/svg%3E");
}

.form-group:nth-child(2)::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%234F80FF'%3E%3Cpath d='M7 10V8a5 5 0 1 1 10 0v2h1a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3v-7a3 3 0 0 1 3-3h1zm6 6a2 2 0 1 0 0-4 2 2 0 0 0 0 4zm-5-6h8V8a4 4 0 1 0-8 0v2z'/%3E%3C/svg%3E");
}

.forget {
  display: flex;
  justify-content: space-between;
  margin-top: 10px;
}

.forget a {
  text-decoration: none;
  font-size: 16px;
  color: var(--text-secondary);
  position: relative;
  transition: var(--transition);
  padding: 6px 0;
}

.forget a:hover {
  color: var(--accent);
}

.forget a::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 0;
  height: 2px;
  background: var(--accent);
  transition: var(--transition);
}

.forget a:hover::after {
  width: 100%;
}

.btn-container {
  display: flex;
  justify-content: center;
  margin-top: 50px;
}

.login-btn {
  font-size: 18px;
  width: 150px;
  padding: 12px;
  background: #007bff;
  color: #fff;
  border: none;
  cursor: pointer;
  border-radius: 30px;
  background: linear-gradient(120deg, #d0a1ff 0%, #84bcfc 100%);
  border: white;
  transition: background 0.3s ease;
}

.login-btn:hover {
  background: #578fd5;
}

</style>