<template>
  <div class="comic-reader-container">
    <!-- 书籍信息区域 -->
    <div class="comic-info-card">
      <div class="comic-meta-section">
        <div class="cover-container">
          <img 
            class="comic-cover"
            :src="bookCover"
            alt="书籍封面"
          />
        </div>
        <div class="info-container">
          <div class="title-container">
            <h1 class="comic-title">{{ bookTitle }}</h1>
          </div>
          <div class="author-container">
            <el-icon class="author-icon"><User /></el-icon>
            <p class="comic-author">{{ author }}</p>
          </div>

          <div class="comic-stats">
            <div class="stat-item">
              <el-icon class="stat-icon"><Collection /></el-icon>
              <span class="stat-label">类型：</span>
              <span class="stat-value">{{ tag }}</span>
            </div>
            <div class="stat-item">
              <el-icon class="stat-icon"><Calendar /></el-icon>
              <span class="stat-label">首发时间：</span>
              <span class="stat-value">{{ firstTime }}</span>
            </div>
            <div class="stat-item">
              <el-icon class="stat-icon"><Document /></el-icon>
              <span class="stat-label">字数：</span>
              <span class="stat-value">{{ wordCount }}</span>
            </div>
          </div>
          <div class="copyright-notice">
            <el-icon class="copyright-icon"><Warning /></el-icon>
            <span>版权所有·侵权必究</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 章节内容区域 -->
    <div class="chapter-content-card">
      <div class="chapter-header">
        <h2 class="chapter-title">{{ bookTitle }}</h2>
        <div class="chapter-meta">
          <div class="meta-item">
            <el-icon class="meta-icon"><User /></el-icon>
            <span class="meta-label">{{ author }}</span>
          </div>
          <div class="meta-item">
            <el-icon class="meta-icon"><Document /></el-icon>
            <span class="meta-label">本章字数：{{ chapterWordCount }}</span>
          </div>
          <div class="meta-item">
            <el-icon class="meta-icon"><Clock /></el-icon>
            <span class="meta-label">更新时间：{{ updateTime }}</span>
          </div>
        </div>
      </div>
      
      <div class="chapter-images">
        <img 
          v-for="(image, index) in content" 
          :key="index" 
          :src="image" 
          :alt="'漫画内容 ' + (index + 1)"
          class="chapter-image"
          :loading="index > 0 ? 'lazy' : 'eager'"
        />
      </div>
      
      <div class="chapter-navigation">
        <el-button 
          class="nav-button" 
          type="primary"
          @click="prevChapter"
        >
          <el-icon><ArrowLeft /></el-icon>
          上一章
        </el-button>
        <el-button 
          class="nav-button" 
          type="primary"
          @click="nextChapter"
        >
          下一章
          <el-icon><ArrowRight /></el-icon>
        </el-button>
      </div>
    </div>
    
    <el-backtop :right="50" :bottom="50" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { 
  ArrowLeft, ArrowRight, 
  Document, Calendar, User, 
  Collection, Clock, Warning 
} from '@element-plus/icons-vue';
import { useRoute } from 'vue-router';
import axios from 'axios';

const route = useRoute();

// 书籍信息
const bookTitle = ref('漫画标题');
const author = ref('未知作者');
const tag = ref('都市');
const firstTime = ref('2023-01-01');
const wordCount = ref('24.5万');
const chapterWordCount = ref('3,200');
const updateTime = ref('2023-08-15 12:30');
const bookCover = ref('');
const content = ref([]);

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/', 
  endpoints: {
    comic: '/api/comic'
  }
};

onMounted(async () => {
  const requestData = {
    type: '3',
    keyword: route.params.chapter
  };
  
  await fetchComics(requestData);
});

const fetchComics = async (reqp) => {
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.comic}`,
      reqp
    );
    
    content.value = response.data.data;
    bookTitle.value = localStorage.getItem('cname') || '漫画标题';
    bookCover.value = localStorage.getItem('img') || '';
    
    console.log('漫画数据加载成功');
  } catch (error) {
    console.error('获取漫画数据失败', error);
  }
};

// 章节导航函数
const prevChapter = () => {
  console.log('切换到上一章');
};

const nextChapter = () => {
  console.log('切换到下一章');
};
</script>

<style scoped>
.comic-reader-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 30px;
  min-height: 100vh;
  padding: 30px 20px;
  background: linear-gradient(to bottom, #f0f5ff, #e6ecff);
}

/* 书籍信息卡片 */
.comic-info-card {
  width: 100%;
  max-width: 1200px;
  background: white;
  border-radius: 25px;
  box-shadow: 0 15px 40px rgba(91, 132, 243, 0.2);
  padding: 30px;
  margin-bottom: 20px;
}

.comic-meta-section {
  display: flex;
  gap: 40px;
  align-items: flex-start;
}

.cover-container {
  width: 280px;
  height: 380px;
  overflow: hidden;
  border-radius: 15px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
  flex-shrink: 0;
  transition: all 0.3s ease;
}

.cover-container:hover {
  transform: translateY(-5px);
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.2);
}

.comic-cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.info-container {
  flex: 1;
}

.title-container {
  margin-bottom: 20px;
}

.comic-title {
  font-size: 36px;
  color: #2c3e50;
  margin: 0;
  font-weight: 700;
  position: relative;
  padding-bottom: 15px;
}

.comic-title::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100px;
  height: 4px;
  background: linear-gradient(to right, #5b84f3, #7b52f0);
  border-radius: 2px;
}

.author-container {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 25px;
}

.author-icon {
  color: #5b84f3;
  font-size: 22px;
}

.comic-author {
  font-size: 22px;
  color: #4a5568;
  margin: 0;
  font-weight: 500;
}

.comic-stats {
  display: flex;
  flex-direction: column;
  gap: 20px;
  margin-bottom: 40px;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 15px;
}

.stat-icon {
  font-size: 22px;
  color: #5b84f3;
}

.stat-label {
  font-size: 19px;
  color: #718096;
}

.stat-value {
  font-size: 20px;
  font-weight: 500;
  color: #2c3e50;
}

.copyright-notice {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #a0aec0;
  font-size: 16px;
}

.copyright-icon {
  font-size: 18px;
}

/* 章节内容卡片 */
.chapter-content-card {
  width: 100%;
  max-width: 1100px;
  background: white;
  border-radius: 25px;
  box-shadow: 0 15px 40px rgba(91, 132, 243, 0.2);
  padding: 40px;
  margin-bottom: 50px;
}

.chapter-header {
  text-align: center;
  margin-bottom: 40px;
  padding-bottom: 20px;
  border-bottom: 2px solid #f0f5ff;
}

.chapter-title {
  font-size: 32px;
  color: #2c3e50;
  margin: 0 0 15px 0;
}

.chapter-meta {
  display: flex;
  justify-content: center;
  gap: 30px;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.meta-icon {
  font-size: 18px;
  color: #5b84f3;
}

.meta-label {
  font-size: 18px;
  color: #718096;
}

/* 漫画内容图片 */
.chapter-images {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 25px;
}

.chapter-image {
  max-width: 100%;
  border-radius: 10px;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

.chapter-image:hover {
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.2);
}

/* 章节导航 */
.chapter-navigation {
  display: flex;
  justify-content: center;
  gap: 30px;
  margin-top: 50px;
}

.nav-button {
  padding: 15px 35px;
  font-size: 18px;
  border-radius: 40px;
  display: flex;
  align-items: center;
  gap: 10px;
  transition: all 0.3s ease;
}

.nav-button:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(91, 132, 243, 0.4);
}

/* 响应式设计 */
@media (max-width: 992px) {
  .comic-reader-container {
    padding: 20px;
  }
  
  .comic-info-card, .chapter-content-card {
    padding: 25px;
  }
  
  .comic-meta-section {
    flex-direction: column;
    align-items: center;
    gap: 30px;
  }
  
  .cover-container {
    width: 220px;
    height: 300px;
  }
  
  .comic-title {
    font-size: 30px;
    text-align: center;
  }
  
  .comic-title::after {
    left: 50%;
    transform: translateX(-50%);
  }
  
  .author-container, .comic-stats {
    align-items: center;
    justify-content: center;
  }
  
  .comic-author {
    text-align: center;
  }
  
  .chapter-meta {
    flex-direction: column;
    gap: 15px;
    align-items: center;
  }
  
  .chapter-images {
    gap: 20px;
  }
  
  .nav-button {
    padding: 12px 25px;
    font-size: 16px;
  }
}

@media (max-width: 768px) {
  .cover-container {
    width: 180px;
    height: 250px;
  }
  
  .comic-title {
    font-size: 26px;
  }
  
  .info-container {
    width: 100%;
  }
  
  .comic-stats {
    gap: 15px;
  }
  
  .stat-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .chapter-content-card {
    padding: 25px 15px;
  }
  
  .chapter-title {
    font-size: 26px;
  }
  
  .chapter-navigation {
    gap: 15px;
    margin-top: 35px;
  }
}
</style>