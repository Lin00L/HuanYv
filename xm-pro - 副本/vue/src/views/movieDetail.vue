<template>
  <div class="movie-detail-container">
    <!-- 封面及基本信息 -->
    <div class="cover-basic-section">
      <div class="cover-section">
        <img :src="movies.imgurl" alt="影视封面" class="movie-cover" />
        <div class="movie-actions">
          <el-button class="action-btn" type="primary" @click="handleChapterClick(movies.link[0])">立即播放</el-button>
          <el-button class="action-btn" type="warning" @click="shouc">{{ sczt }}</el-button>
          <el-button class="action-btn" type="info" @click="handleQrRead">扫码播放</el-button>
        </div>
      </div>
      
      <div class="basic-info-section">
        <h1 class="movie-title">{{ movies.movieName }}</h1>
        
        <div class="tags-container">
          <el-tag v-for="(tag, index) in tags" :key="index" type="info" class="tag-item">{{ tag }}</el-tag>
        </div>
        
        <div class="stats-container">
          <div class="stat-item">
            <span class="stat-label">总点击：</span>
            <span class="stat-value">{{ totalClicks }}万</span>
          </div>
          <div class="stat-item">
            <span class="stat-label">总推荐：</span>
            <span class="stat-value">{{ totalRecommends }}万</span>
          </div>
          <div class="stat-item">
            <span class="stat-label">周推荐：</span>
            <span class="stat-value">{{ weeklyRecommends }}</span>
          </div>
          <div class="stat-item">
            <span class="stat-label">时长：</span>
            <span class="stat-value">{{ duration }}</span>
          </div>
        </div>
        
        <div class="latest-chapter">
          <span class="chapter-label">最新资源：</span>
          <span class="chapter-content">{{ latestChapter }} {{ latestChapterTime }}</span>
        </div>
      </div>
      
      <div class="resources-container">
        <div class="resources-header">
          <span class="resources-title">资源列表</span>
          <div class="resources-controls">
            <el-slider
              v-model="scrollPosition"
              :max="maxScroll"
              :format-tooltip="formatTooltip"
              @input="inputSlider"
              size="small"
            />
          </div>
        </div>
        <el-scrollbar ref="scrollbarRef" height="330px" always @scroll="scroll">
          <div ref="innerRef" class="resources-list">
            <p 
              v-for="(resource, index) in movies.list" 
              :key="index"
              class="resource-item"
              @click="handleChapterClick(movies.link[index])"
            >
              {{ resource }}
            </p>
          </div>
        </el-scrollbar>
      </div>
    </div>
    
    <!-- 选项卡区域 -->
    <el-tabs v-model="activeTab" class="info-tabs">
      <el-tab-pane label="作品信息" name="info">
        <div class="intro-container">
          <h3 class="intro-title">作品简介</h3>
          <div class="intro-content">
            {{ movies.intro || '暂无简介' }}
          </div>
          <el-button 
            class="continue-btn" 
            type="primary"
            @click="handleChapterClick(movies.link[0])"
          >
            继续播放
            <el-icon><ArrowRight /></el-icon>
          </el-button>
        </div>
      </el-tab-pane>
      
      <el-tab-pane label="观众圈" name="circle">
        <div class="viewer-circle">
          <p class="placeholder-text">这里展示影视相关观众讨论区...</p>
        </div>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script lang="ts" setup>
import { onMounted, reactive, ref, nextTick } from 'vue';
import { ArrowRight } from '@element-plus/icons-vue';
import axios from 'axios';
import type { ScrollbarInstance } from 'element-plus'
import { useRouter, useRoute } from 'vue-router';

const router = useRouter();
const route = useRoute();
const sczt = ref('收藏');
const tags = ref(['已上线', '高清', '热门', '推荐']);
const scrollPosition = ref(0);
const maxScroll = ref(0);
const innerRef = ref<HTMLDivElement>();
const scrollbarRef = ref<ScrollbarInstance>();
const activeTab = ref('info');

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/',
  endpoints: {
    movie: '/api/movie',
    sc: '/api/sc',
    zj: '/api/zj'
  }
}

const movies = reactive({ 
  movieName: "",
  intro: "",
  link: [],
  imgurl: "",
  list: []
});

const shouc = async () => {
  if (sczt.value === '收藏') {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.sc}`,
      {
        phone: localStorage.getItem('phone'),
        data: route.params.id,
        name: movies.movieName,
        t: 2,
        type: 0
      }
    );
    if (response.status === 200) {
      sczt.value = '已收藏';
    }
  } else {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.sc}`,
      {
        phone: localStorage.getItem('phone'),
        data: route.params.id,
        name: movies.movieName,
        t: 2,
        type: 1
      }
    );
    if (response.status === 200) {
      sczt.value = '收藏';
    }
  }
};

const handleChapterClick = async (li) => {
  router.push({ name: 'show', params: { id: route.params.id, chapter: li } });
};

const fetchMovies = async (reqp) => {
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.movie}`,
      reqp
    );
    
    movies.movieName = response.data.name;
    movies.intro = response.data.info;
    movies.link = response.data.link;
    movies.imgurl = response.data.img;
    movies.list = response.data.ml;
    
    await nextTick();
    updateMaxValue();
  } catch (error) {
    console.error('获取影视数据失败', error);
  }
};

const updateMaxValue = () => {
  if (innerRef.value && scrollbarRef.value) {
    const contentHeight = innerRef.value.scrollHeight;
    const containerHeight = scrollbarRef.value.$el.clientHeight;
    maxScroll.value = Math.max(0, contentHeight - containerHeight);
  }
};

const inputSlider = (value: number) => {
  if (scrollbarRef.value) {
    scrollbarRef.value.setScrollTop(value);
  }
};

const scroll = ({ scrollTop }) => {
  if (innerRef.value && scrollbarRef.value) {
    const contentHeight = innerRef.value.scrollHeight;
    const containerHeight = scrollbarRef.value.$el.clientHeight;
    maxScroll.value = Math.max(0, contentHeight - containerHeight);
    scrollPosition.value = scrollTop;
  }
};

const formatTooltip = (value: number) => `${value} px`;

// 模拟数据
const totalClicks = 3337;
const totalRecommends = 3203;
const weeklyRecommends = 30;
const duration = "120分钟";
const latestChapter = '暂无资源';
const latestChapterTime = '未知';
const handleQrRead = () => {
  console.log('手机扫码播放逻辑...');
};

onMounted(async () => {
  const requestData = {
    type: '2',
    keyword: route.params.id
  };
  
  await fetchMovies(requestData);
  
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.sc}`,
      {
        phone: localStorage.getItem('phone'),
        data: route.params.id,
        t: 2,
        type: 2
      }
    );
    
    if (response.data.success === 0) {
      sczt.value = "收藏";
    } else {
      sczt.value = "已收藏";
    }
  } catch (error) {
    console.error('获取收藏状态失败', error);
  }
  
  try {
    const responser = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.zj}`,
      {
        phone: localStorage.getItem('phone'),
        data: route.params.id,
        t: 2,
        type: 2
      }
    );
    
    if (responser.data.success === 0) {
      await axios.post(
        `${API_CONFIG.baseURL}${API_CONFIG.endpoints.zj}`,
        {
          phone: localStorage.getItem('phone'),
          data: route.params.id,
          name: movies.movieName,
          t: 2,
          type: 0
        }
      );
    }
  } catch (error) {
    console.error('处理浏览记录失败', error);
  }
});
</script>

<style scoped>
.movie-detail-container {
  max-width: 1600px;
  margin: 0 auto;
  padding: 30px 20px;
  background: linear-gradient(to bottom, #f8faff, #f0f5ff);
}

/* 封面与基本信息区域 */
.cover-basic-section {
  display: flex;
  gap: 30px;
  margin-bottom: 40px;
  background: white;
  border-radius: 25px;
  box-shadow: 0 15px 40px rgba(91, 132, 243, 0.2);
  padding: 30px;
  position: relative;
  overflow: hidden;
}

.cover-basic-section::before {
  content: '';
  position: absolute;
  top: 0;
  right: 0;
  width: 40%;
  height: 100%;
  background: linear-gradient(to right, rgba(247, 249, 255, 0.3), #f0f5ff);
  z-index: 0;
}

/* 封面区域 */
.cover-section {
  width: 320px;
  flex-shrink: 0;
  position: relative;
  z-index: 2;
}

.movie-cover {
  width: 100%;
  height: 450px;
  border-radius: 15px;
  box-shadow: 0 12px 35px rgba(0, 0, 0, 0.15);
  object-fit: cover;
  margin-bottom: 20px;
  transition: transform 0.3s ease;
}

.movie-cover:hover {
  transform: translateY(-5px);
}

.movie-actions {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.action-btn {
  height: 55px;
  font-size: 18px;
  border-radius: 12px;
  transition: all 0.3s ease;
}

.action-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
}

/* 基本信息区域 */
.basic-info-section {
  flex: 1;
  position: relative;
  z-index: 2;
}

.movie-title {
  font-size: 38px;
  margin: 0 0 15px 0;
  color: #2c3e50;
  position: relative;
  padding-bottom: 15px;
}

.movie-title::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 120px;
  height: 4px;
  background: linear-gradient(to right, #5b84f3, #7b52f0);
  border-radius: 2px;
}

.tags-container {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-bottom: 25px;
}

.tag-item {
  font-size: 17px;
  padding: 7px 18px;
  border-radius: 20px;
  background: linear-gradient(120deg, #f0f5ff 0%, #e6ecff 100%);
  color: #5b84f3;
  font-weight: 500;
}

.stats-container {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 15px;
  margin-bottom: 25px;
}

.stat-item {
  background: #f8faff;
  border-radius: 12px;
  padding: 12px 18px;
  box-shadow: 0 4px 10px rgba(91, 132, 243, 0.1);
}

.stat-label {
  font-size: 18px;
  color: #718096;
  margin-right: 8px;
}

.stat-value {
  font-size: 20px;
  color: #2c3e50;
  font-weight: 500;
}

.latest-chapter {
  background: #f8faff;
  border-radius: 12px;
  padding: 15px;
  box-shadow: 0 4px 10px rgba(91, 132, 243, 0.1);
}

.chapter-label {
  font-size: 18px;
  color: #718096;
}

.chapter-content {
  font-size: 20px;
  color: #5b84f3;
  font-weight: 500;
}

/* 资源区域 */
.resources-container {
  width: 320px;
  flex-shrink: 0;
  background: white;
  border-radius: 15px;
  box-shadow: 0 8px 25px rgba(91, 132, 243, 0.2);
  padding: 15px;
  position: relative;
  z-index: 2;
  height: 450px;
}

.resources-header {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 15px;
}

.resources-title {
  font-size: 22px;
  font-weight: 600;
  color: #2c3e50;
}

.resources-controls {
  width: 100%;
}

.resources-list {
  height: 330px;
}

.resource-item {
  font-size: 18px;
  line-height: 2.5;
  padding: 0 15px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s ease;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.resource-item:hover {
  background: #f0f5ff;
  color: #5b84f3;
  transform: translateX(5px);
}

/* 作品信息选项卡 */
.info-tabs {
  background: white;
  border-radius: 25px;
  box-shadow: 0 15px 40px rgba(91, 132, 243, 0.15);
  overflow: hidden;
  padding: 20px;
}

:deep(.el-tabs__header) {
  margin-bottom: 25px;
}

:deep(.el-tabs__item) {
  font-size: 20px;
  font-weight: 500;
  padding: 0 25px;
}

:deep(.el-tabs__item.is-active) {
  color: #5b84f3;
}

:deep(.el-tabs__active-bar) {
  background-color: #5b84f3;
  height: 4px;
  border-radius: 2px;
}

.intro-container {
  padding: 0 15px;
}

.intro-title {
  font-size: 26px;
  color: #2c3e50;
  margin-bottom: 15px;
  position: relative;
  padding-left: 10px;
}

.intro-title::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 4px;
  height: 80%;
  background: #5b84f3;
  border-radius: 2px;
}

.intro-content {
  font-size: 18px;
  line-height: 1.8;
  color: #4a5568;
  padding: 20px;
  background: #f8faff;
  border-radius: 15px;
  margin-bottom: 30px;
  box-shadow: 0 5px 15px rgba(91, 132, 243, 0.1);
}

.continue-btn {
  font-size: 18px;
  padding: 15px 35px;
  border-radius: 30px;
  background: linear-gradient(to right, #5b84f3, #7b52f0);
  border: none;
  display: flex;
  align-items: center;
  gap: 10px;
  transition: all 0.3s ease;
  color: white;
}

.continue-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(91, 132, 243, 0.4);
}

.viewer-circle {
  padding: 30px;
}

.placeholder-text {
  text-align: center;
  font-size: 18px;
  color: #718096;
  padding: 50px 0;
}

/* 响应式设计 */
@media (max-width: 1400px) {
  .cover-basic-section {
    flex-wrap: wrap;
  }
  
  .resources-container {
    width: 100%;
    height: auto;
    margin-top: 30px;
  }
}

@media (max-width: 992px) {
  .movie-detail-container {
    padding: 20px;
  }
  
  .cover-section {
    width: 100%;
  }
  
  .movie-cover {
    height: 400px;
  }
  
  .stats-container {
    grid-template-columns: 1fr;
  }
  
  .info-tabs {
    padding: 15px;
  }
  
  :deep(.el-tabs__item) {
    padding: 0 15px;
    font-size: 18px;
  }
  
  .intro-content {
    font-size: 16px;
  }
  
  .resource-item {
    font-size: 16px;
  }
}

@media (max-width: 768px) {
  .movie-cover {
    height: 350px;
  }
  
  .movie-title {
    font-size: 32px;
  }
  
  .tag-item {
    font-size: 15px;
    padding: 5px 12px;
  }
  
  .stat-label, .stat-value {
    font-size: 16px;
  }
  
  .intro-title {
    font-size: 22px;
  }
  
  .continue-btn {
    font-size: 16px;
    padding: 12px 25px;
  }
}
</style>