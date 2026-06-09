<template>
  <div class="user-profile-container">
    <!-- 账号信息卡片 -->
    <div class="account-info-card">
      <div class="section-title">账号信息</div>
      
      <div class="info-grid">
        <!-- 头像区域 -->
        <div class="info-item">
          <div class="info-label">头像</div>
          <div class="avatar-container">
            <img src="@/assets/img1.png" alt="用户头像" class="avatar-img">
          </div>
        </div>
        
        <!-- 手机号码 -->
        <div class="info-item">
          <div class="info-label">手机号码</div>
          <div class="info-value">{{ Info.phone || '未绑定' }}</div>
        </div>
        
        <!-- 注册日期 -->
        <div class="info-item">
          <div class="info-label">注册日期</div>
          <div class="info-value">2025.7.02</div>
        </div>
        
        <!-- 个性签名 -->
        <div class="info-item">
          <div class="info-label">个性签名</div>
          <div class="info-value">把握时间，掌握方向</div>
        </div>
      </div>
    </div>
    
    <!-- 最近浏览和收藏卡片 -->
    <div class="data-section">
      <!-- 最近浏览 -->
      <div class="recent-view-card">
        <div class="section-title">最近浏览</div>
        
        <el-table :data="zjData" class="custom-table">
          <el-table-column prop="name" label="名称" min-width="200" />
          <el-table-column prop="type" label="类型" min-width="120" />
          <el-table-column fixed="right" label="操作" width="150">
            <template #default="{ row }">
              <div class="action-buttons">
                <el-button 
                  type="primary" 
                  circle 
                  @click="handleClic(row)"
                >
                  <el-icon><Position /></el-icon>
                </el-button>
                <el-button 
                  type="danger" 
                  circle 
                  @click="deleteRecor(row)"
                >
                  <el-icon><Delete /></el-icon>
                </el-button>
              </div>
            </template>
          </el-table-column>
        </el-table>
      </div>
      
      <!-- 收藏 -->
      <div class="favorites-card">
        <div class="section-title">收藏</div>
        
        <el-table :data="scData" class="custom-table">
          <el-table-column prop="name" label="名称" min-width="200" />
          <el-table-column prop="type" label="类型" min-width="120" />
          <el-table-column prop="count" label="点击次" width="120" />
          <el-table-column fixed="right" label="操作" width="150">
            <template #default="{ row }">
              <div class="action-buttons">
                <el-button 
                  type="primary" 
                  circle 
                  @click="handleClick(row)"
                >
                  <el-icon><Position /></el-icon>
                </el-button>
                <el-button 
                  type="danger" 
                  circle 
                  @click="deleteRecord(row)"
                >
                  <el-icon><Delete /></el-icon>
                </el-button>
              </div>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { reactive, onMounted, ref } from "vue";
import { Delete, Position } from '@element-plus/icons-vue';
import axios from 'axios';
import { useRouter } from 'vue-router';

const router = useRouter();
const Info = reactive({
  phone: null
});

onMounted(async () => {
  if (localStorage.getItem("id") === null) {
    console.log('未登录');
    return;
  }
  
  try {
    const response = await axios.post('http://localhost:5000/api/loginstatuscx', {
      phone: localStorage.getItem("phone"),
      id: localStorage.getItem("id")
    });
    
    if (response.data.success === 1) {
      Info.phone = localStorage.getItem("phone");
      jzsc();
      jzzj();
    }
  } catch (error) {
    console.error('验证登录状态失败:', error);
  }
});

const handleClick = (a) => {
  router.push({ 
    name: a.type === '小说' ? 'novel-detail' : 
          a.type === '漫画' ? 'comic-detail' : 
          a.type === '影视' ? 'movie-detail' : 'novel-detail',
    params: { id: a.data } 
  });
};

const handleClic = (a) => {
  router.push({ 
    name: a.type === '小说' ? 'novel-detail' : 
          a.type === '漫画' ? 'comic-detail' : 
          a.type === '影视' ? 'movie-detail' : 'novel-detail',
    params: { id: a.data } 
  });
};

const jzsc = async () => {
  try {
    const response = await axios.post('http://localhost:5000/api/sccx', {
      phone: localStorage.getItem("phone"),
      type: 0
    });
    
    scData.value = response.data.map(item => ({
      type: item[0] === 0 ? '小说' : item[0] === 1 ? '漫画' : item[0] === 2 ? '影视' : item[0],
      data: item[2],
      name: item[3],
      count: 88,
      right: 77
    }));
  } catch (error) {
    console.error('加载收藏数据失败:', error);
  }
};

const jzzj = async () => {
  try {
    const response = await axios.post('http://localhost:5000/api/zjcx', {
      phone: localStorage.getItem("phone"),
      type: 0
    });
    
    zjData.value = response.data.map(item => ({
      type: item[0] === 0 ? '小说' : item[0] === 1 ? '漫画' : item[0] === 2 ? '影视' : item[0],
      data: item[2],
      name: item[3],
      count: 88,
      right: 77
    }));
  } catch (error) {
    console.error('加载最近浏览数据失败:', error);
  }
};

let scData = ref([{}]);
let zjData = ref([{}]);

const deleteRecord = async (a) => {
  try {
    await axios.post('http://localhost:5000/api/sccx', {
      phone: localStorage.getItem("phone"),
      t: a.type === '小说' ? 0 : a.type === '漫画' ? 1 : a.type === '影视' ? 2 : 0,
      data: a.data,
      type: 1
    });
    jzsc();
  } catch (error) {
    console.error('删除收藏失败:', error);
  }
};

const deleteRecor = async (a) => {
  try {
    await axios.post('http://localhost:5000/api/zjcx', {
      phone: localStorage.getItem("phone"),
      t: a.type === '小说' ? 0 : a.type === '漫画' ? 1 : a.type === '影视' ? 2 : 0,
      data: a.data,
      type: 1
    });
    jzzj();
  } catch (error) {
    console.error('删除浏览记录失败:', error);
  }
};
</script>

<style scoped>
.user-profile-container {
  display: flex;
  flex-direction: column;
  width: 100%;
  max-width: 1600px;
  margin: 0 auto;
  padding: 30px 20px;
  min-height: 100vh;
  box-sizing: border-box;
}

/* 账号信息卡片样式 */
.account-info-card {
  width: 100%;
  background: white;
  padding: 35px 40px;
  border-radius: 30px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  margin-bottom: 40px;
  transition: all 0.3s ease;
}

.section-title {
  font-size: 40px;
  font-weight: bold;
  color: #578fd5;
  margin-bottom: 30px;
  padding-left: 15px;
  position: relative;
}

.section-title::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 8px;
  height: 100%;
  background: linear-gradient(to bottom, #578fd5, #7b52f0);
  border-radius: 4px;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.info-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.info-label {
  font-size: 28px;
  color: #5770d7;
  margin-bottom: 15px;
  font-weight: 500;
}

.info-value {
  width: 100%;
  height: 110px;
  background: #f8faff;
  border-radius: 25px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  color: #2c3e50;
  box-shadow: 0 4px 15px rgba(91, 132, 243, 0.1);
  transition: all 0.3s ease;
}

.avatar-container {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  box-shadow: 0 8px 25px rgba(91, 132, 243, 0.3);
  overflow: hidden;
  transition: all 0.3s ease;
}

.avatar-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* 数据区域样式 - 宽度优化 */
.data-section {
  width: 100%;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(700px, 1fr));
  gap: 30px;
  margin-top: 20px;
}

.recent-view-card, .favorites-card {
  background: white;
  padding: 35px 40px;
  border-radius: 30px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  transition: all 0.3s ease;
  width: 100%;
  box-sizing: border-box;
}

.custom-table {
  width: 100%;
  margin-top: 20px;
  font-size: 24px;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.05);
}

:deep(.el-table) {
  width: 100% !important;
}

:deep(.el-table__header) {
  width: 100% !important;
}

:deep(.el-table__body) {
  width: 100% !important;
}

:deep(.el-table th) {
  background: #f0f5ff !important;
  color: #5b84f3 !important;
  font-size: 26px !important;
  font-weight: 600;
}

:deep(.el-table td) {
  font-size: 24px !important;
  padding: 20px 0 !important;
}

:deep(.el-table tr) {
  height: 80px !important;
}

.action-buttons {
  display: flex;
  gap: 15px;
  justify-content: center;
}

:deep(.el-button) {
  width: 55px;
  height: 55px;
  font-size: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}

/* 响应式设计 - 宽度优化 */
@media (max-width: 1600px) {
  .data-section {
    grid-template-columns: 1fr;
  }
  
  .recent-view-card, .favorites-card {
    max-width: 100%;
  }
}

@media (max-width: 1200px) {
  .account-info-card {
    padding: 30px;
  }
  
  .section-title {
    font-size: 36px;
  }
  
  .info-label {
    font-size: 26px;
  }
  
  .info-value {
    font-size: 26px;
    height: 100px;
  }
  
  .avatar-container {
    width: 120px;
    height: 120px;
  }
  
  :deep(.el-table th) {
    font-size: 24px !important;
  }
  
  :deep(.el-table td) {
    font-size: 22px !important;
  }
}

@media (max-width: 992px) {
  .user-profile-container {
    padding: 20px 15px;
  }
  
  .account-info-card {
    padding: 25px;
  }
  
  .section-title {
    font-size: 32px;
  }
  
  .info-grid {
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
  }
  
  .info-label {
    font-size: 24px;
  }
  
  .info-value {
    font-size: 24px;
    height: 90px;
  }
  
  .avatar-container {
    width: 100px;
    height: 100px;
  }
  
  .recent-view-card, .favorites-card {
    padding: 25px;
  }
  
  :deep(.el-table th) {
    font-size: 22px !important;
  }
  
  :deep(.el-table td) {
    font-size: 20px !important;
  }
  
  :deep(.el-button) {
    width: 45px;
    height: 45px;
    font-size: 20px;
  }
}

@media (max-width: 768px) {
  .account-info-card {
    padding: 20px;
  }
  
  .section-title {
    font-size: 28px;
  }
  
  .info-label {
    font-size: 22px;
  }
  
  .info-value {
    font-size: 22px;
    height: 80px;
  }
  
  .avatar-container {
    width: 90px;
    height: 90px;
  }
  
  .recent-view-card, .favorites-card {
    padding: 20px;
  }
  
  :deep(.el-table th) {
    font-size: 20px !important;
  }
  
  :deep(.el-table td) {
    font-size: 18px !important;
    padding: 15px 0 !important;
  }
  
  :deep(.el-table tr) {
    height: 70px !important;
  }
  
  :deep(.el-button) {
    width: 40px;
    height: 40px;
    font-size: 18px;
  }
  
  .action-buttons {
    gap: 10px;
  }
}
</style>