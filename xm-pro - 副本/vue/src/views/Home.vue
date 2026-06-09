<template>
  <div>
    <!-- 导航栏部分 -->
    <div class="nav-container">
      <!-- 头部区域 -->
      <div class="nav-header">
        <div class="brand-container">
          <img src="../assets/logo.png" alt="幻娱聚能站" class="brand-logo">
          <a href="/home/first" class="brand-name">幻娱聚能站</a>
        </div>
        
        <div class="user-container">
          <img src="../assets/img1.png" alt="用户头像" class="user-avatar">
          <span class="username">小娱</span>
        </div>
      </div>

      <!-- 导航菜单 -->
      <div class="nav-menu-container">
        <el-menu
          :default-active="activeIndex"
          class="nav-menu"
          mode="horizontal"
          @select="handleSelect"
        >
          <!-- 导航项 - 移除了 <a> 标签以避免双重导航 -->
          <el-menu-item 
            index="/home/first" 
            class="nav-item"
          >
            <el-icon><HomeFilled /></el-icon>
            <span>系统主页</span>
          </el-menu-item>

          <el-menu-item 
            index="/home/ai" 
            class="nav-item"
          >
            <el-icon><Avatar /></el-icon>
            <span>AI在线</span>
          </el-menu-item>

          <el-menu-item 
            index="/home/novel" 
            class="nav-item"
          >
            <el-icon><Reading /></el-icon>
            <span>小说资源</span>
          </el-menu-item>

          <el-menu-item 
            index="/home/comic" 
            class="nav-item"
          >
            <el-icon><StarFilled /></el-icon>
            <span>漫画资源</span>
          </el-menu-item>

          <el-menu-item 
            index="/home/music" 
            class="nav-item"
          >
            <el-icon><Headset /></el-icon>
            <span>音乐资源</span>
          </el-menu-item>

          <el-menu-item 
            index="/home/movie" 
            class="nav-item"
          >
            <el-icon><VideoPlay /></el-icon>
            <span>影视资源</span>
          </el-menu-item>

          <el-menu-item 
            index="/home/user" 
            class="nav-item"
          >
            <el-icon><User /></el-icon>
            <span>个人信息</span>
          </el-menu-item>

          <!-- 退出登录 -->
          <el-popover 
            placement="top" 
            :width="250"
            v-model:visible="visible"
          >
            <p class="logout-confirm-text">确定要退出登录吗？</p>
            <div class="logout-confirm-buttons">
              <el-button size="small" @click="visible = false">取消</el-button>
              <el-button size="small" type="primary" @click="exit()">确认</el-button>
            </div>
            <template #reference>
              <el-menu-item 
                class="nav-item logout-item"
              >
                <el-icon><SwitchButton /></el-icon>
                <span>退出登录</span>
              </el-menu-item>
            </template>
          </el-popover>
        </el-menu>
      </div>
    </div>

    <!-- 路由视图 -->
    <router-view></router-view>
  </div>
</template>

<script lang="ts" setup>
import { ref, computed, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { 
  HomeFilled, SwitchButton, User, Reading, 
  StarFilled, Headset, VideoPlay, Avatar 
} from '@element-plus/icons-vue'
import { reactive, onMounted } from "vue";
import axios from 'axios';

const visible = ref(false)
const router = useRouter()
const route = useRoute()

// 使用计算属性从当前路由路径动态获取激活菜单
const activeIndex = computed(() => route.path)

const exit = () => {
  visible.value = false
  localStorage.removeItem("phone")
  localStorage.removeItem("id")
  router.push('/login');
}

const Info = reactive({
  phone: null
});

onMounted(async () => {
  if (!localStorage.getItem("id")) {
    router.push('/login');
    return;
  }
  
  try {
    const response = await axios.post('http://localhost:5000/api/loginstatuscx', {
      phone: localStorage.getItem("phone"),
      id: localStorage.getItem("id")
    });
    
    if (response.data.success === 1) {
      Info.phone = localStorage.getItem("phone")
    } else {
      exit()
    }
  } catch (error) {
    console.error('验证登录状态失败:', error);
    exit();
  }
});

const handleSelect = (key: string) => {
  if (key === '/login') {
    localStorage.removeItem('token')
    router.push(key)
  } else if (key.startsWith('/')) {
    router.push(key)
  }
}
</script>

<!-- 样式部分保持不变 -->

<style scoped>
/* 导航容器 */
.nav-container {
  height: 220px; /* 增加整体高度 */
  background: transparent;
}

/* 头部区域 */
.nav-header {
  height: 120px; /* 调整头部区域高度 */
  background: linear-gradient(to right, #4772e5, #7b4ae2);
  border-radius: 20px 20px 0 0;
  display: flex;
  align-items: center;
  padding: 0 30px;
  box-shadow: 0 4px 15px rgba(71, 114, 229, 0.3);
}

/* 品牌区域 */
.brand-container {
  display: flex;
  align-items: center;
  gap: 15px;
}

.brand-logo {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid white;
}

.brand-name {
  font-size: 36px;
  font-weight: bold;
  color: white;
  text-decoration: none;
  transition: all 0.3s ease;
}

.brand-name:hover {
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.7);
}

/* 用户区域 */
.user-container {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 10px 20px;
  background: rgba(255, 255, 255, 0.15);
  border-radius: 30px;
  backdrop-filter: blur(5px);
}

.user-avatar {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid white;
}

.username {
  color: white;
  font-size: 26px;
  font-weight: 500;
}

/* 导航菜单容器 */
.nav-menu-container {
  background: white;
  border-radius: 0 0 20px 20px;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
  padding: 0 10px;
  height: 100px; /* 明确设置导航菜单容器高度 */
  display: flex;
  align-items: center;
}

/* 导航菜单 */
.nav-menu {
  display: flex;
  justify-content: space-between;
  background: transparent !important;
  border-bottom: none !important;
  border-radius: 0 0 20px 20px;
  padding: 0 5px;
  width: 100%;
}

/* 导航项 */
.nav-item {
  flex: 1;
  text-align: center;
  font-weight: bold !important;
  font-size: 18px !important; /* 略微调整字体大小 */
  height: 80px !important; /* 调整菜单项高度 */
  border-radius: 15px !important;
  margin: 0 5px !important;
  transition: all 0.3s ease !important;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}

.nav-item a {
  color: #4772e5 !important;
  text-decoration: none !important;
  transition: all 0.3s ease;
}

.nav-item:hover {
  background: linear-gradient(to right, #f0f5ff, #f9f6ff) !important;
  transform: translateY(-3px);
}

.nav-item:hover a {
  color: #7b4ae2 !important;
}

/* 当前激活项 */
.el-menu-item.is-active {
  background: linear-gradient(to right, #4772e5, #7b4ae2) !important;
  color: white !important;
  box-shadow: 0 4px 10px rgba(71, 114, 229, 0.3) !important;
}

.el-menu-item.is-active a {
  color: white !important;
}

/* 退出登录特殊样式 */
.logout-item {
  background: linear-gradient(to right, #ff6b6b, #ff8e8e) !important;
  color: white !important;
}

.logout-item:hover {
  background: linear-gradient(to right, #ff5252, #ff7b7b) !important;
  box-shadow: 0 4px 10px rgba(255, 82, 82, 0.3) !important;
}

.logout-item span {
  color: white !important;
}

/* 退出确认弹窗样式 */
.logout-confirm-text {
  font-size: 20px;
  text-align: center;
  margin: 15px 0;
  color: #5c5c5c;
}

.logout-confirm-buttons {
  display: flex;
  justify-content: center;
  gap: 20px;
}

/* 图标样式 */
.el-icon {
  font-size: 26px !important; /* 调整图标大小 */
  margin-bottom: 5px;
}
</style>