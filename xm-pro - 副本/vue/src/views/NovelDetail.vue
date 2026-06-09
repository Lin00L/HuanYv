<template>
  <div class="novel-detail-container">
    <!-- 封面及基本信息 -->
    <div class="cover-basic-container">
      <div class="cover-section">
        <img :src="novels.imgurl" alt="小说封面" class="book-cover" />

      </div>

      <div class="basic-info-section">
        <h2 class="book-title">{{ novels.novelName }}</h2>
        <p class="book-author">作者：{{ novels.author || '未知作者' }}</p>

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
            <span class="stat-label">字数：</span>
            <span class="stat-value">{{ wordCount }}万</span>
          </div>
        </div>

        <div class="latest-chapter">
          <span class="chapter-label">最新章节：</span>
          <span class="chapter-content">{{ latestChapter }} {{ latestChapterTime }}</span>
        </div>

        <div style="display: flex;margin-top: 20px">
<div class="book-actions" style="margin-right: 20px; display: flex; gap: 10px;">

  <el-button class="action-btn" 
    style="background: linear-gradient(135deg, #8a7beb 0%, #5b6ef3 100%); 
           color: white; 
           border: none;
           border-radius: 4px;
           box-shadow: 0 4px 12px rgba(138, 123, 235, 0.3);
           transition: all 0.3s ease;"
    @click="handleChapterClick(novels.link[0])">立即阅读</el-button>
  

  <el-button class="action-btn" 
    style="background: linear-gradient(135deg, #4cd9c6 0%, #36b3a9 100%); 
           color: white; 
           border: none;
           border-radius: 4px;
           box-shadow: 0 4px 12px rgba(76, 217, 198, 0.3);
           transition: all 0.3s ease;"
    @click="shouc">{{ sczt }}</el-button>
</div>

<div class="book-actions" style="display: flex; gap: 10px;">

  <el-button class="action-btn" 
    style="background: linear-gradient(135deg, #4ecdc4 0%, #3a9ab2 100%); 
           color: white; 
           border: none;
           border-radius: 4px;
           box-shadow: 0 4px 12px rgba(78, 205, 196, 0.3);
           transition: all 0.3s ease;"
    @click="handleQrRead">扫码阅读</el-button>
  

  <el-button class="action-btn" 
    style="background: linear-gradient(135deg, #ff9563 0%, #ff7a59 100%); 
           color: white; 
           border: none;
           border-radius: 4px;
           box-shadow: 0 4px 12px rgba(255, 149, 99, 0.3);
           transition: all 0.3s ease;"
    @click="down">下载</el-button>
</div>
<div style="margin-left: 20px">
    <div style="display: flex">
      开始章节：
      <el-input-number v-model="num1" :min="1"  @change="handleChange" />
    </div>
    <div style="margin-top: 20px">
      结束章节：
      <el-input-number v-model="num2" :min="1" @change="handleChange" />
    </div>
  </div>
        </div>


      </div>

      <div class="catalog-container">
        <div class="catalog-header">
          <span class="catalog-title">目录-章节</span>
          <div class="catalog-controls">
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
          <div ref="innerRef" class="catalog-list">
            <p
                v-for="(chapter, index) in novels.list"
                :key="index"
                class="catalog-item"
                @click="handleChapterClick(novels.link[index])"
            >
              {{ chapter }}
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
            {{ novels.intro || '暂无简介' }}
          </div>
          <el-button
              class="continue-btn"
              type="primary"
              @click="handleChapterClick(novels.link[0])"
          >
            继续阅读
            <el-icon><ArrowRight /></el-icon>
          </el-button>
        </div>
      </el-tab-pane>

      <el-tab-pane label="读者圈" name="circle">
        <div class="reader-circle">
          <p class="placeholder-text">这里展示小说相关读者讨论区...</p>
        </div>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script lang="ts" setup>
import { onMounted, reactive, ref, nextTick } from 'vue';
import { ArrowRight } from '@element-plus/icons-vue';
import type { ScrollbarInstance } from 'element-plus'
import { useRouter, useRoute } from 'vue-router';
import { ElMessage } from 'element-plus'
import axios from 'axios';
const num1 = ref(1)
const num2 = ref(1)
const handleChange = (value: number | undefined) => {
  console.log(value)
}

const router = useRouter();
const route = useRoute();
const sczt = ref('收藏');
const tags = ref(['已签约', '连载中', '武侠', '江湖']);
const scrollPosition = ref(0);
const maxScroll = ref(0);
const innerRef = ref<HTMLDivElement>();
const scrollbarRef = ref<ScrollbarInstance>();
const activeTab = ref('info');

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/',
  endpoints: {
    novel: '/api/novel',
    sc: '/api/sc',
    zj: '/api/zj'
  }
}
const down = async () => {
   ElMessage.info('开始下载小说...');
    const response = await axios.post(
        `${API_CONFIG.baseURL}${API_CONFIG.endpoints.novel}`,
        {
          keyword: route.params.id,
          type: '4',
          sta:num1.value-1,
          end:num2.value-1
        }
    );
    if (response.data.success===1){
      ElMessage.success(response.data.message)}
    else {
      ElMessage.error(response.data.message);
    }
}  
    

const novels = reactive({
  novelName: "",
  author: "",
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
          name: novels.novelName,
          t: 0,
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
          name: novels.novelName,
          t: 0,
          type: 1
        }
    );
    if (response.status === 200) {
      sczt.value = '收藏';
    }
  }
};

const handleChapterClick = async (li) => {
  router.push({name: 'novel-read', params: { id: route.params.id, chapter: li } });
  localStorage.setItem('img', novels.imgurl);
};

const fetchNovels = async (reqp) => {
  try {
    const response = await axios.post(
        `${API_CONFIG.baseURL}${API_CONFIG.endpoints.novel}`,
        reqp
    );
    novels.novelName = response.data.小说名;
    novels.author = response.data.作者名;
    novels.intro = response.data.介绍;
    novels.link = response.data.小说链接;
    novels.imgurl = response.data.封面;
    novels.list = response.data.目录;
    await nextTick();
    updateMaxValue();
    console.log('数据更新成功', novels);
  } catch (error) {
    console.error('获取小说数据失败', error);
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
const wordCount = "很多";
const latestChapter = '暂无章节';
const latestChapterTime = '未知';
const handleQrRead = () => {
  console.log('手机扫码阅读逻辑...');
};

onMounted(async () => {
  const requestData = {
    type: '2',
    keyword: route.params.id
  };

  await fetchNovels(requestData);

  try {
    const response = await axios.post(
        `${API_CONFIG.baseURL}${API_CONFIG.endpoints.sc}`,
        {
          phone: localStorage.getItem('phone'),
          data: route.params.id,
          t: 0,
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
          t: 0,
          type: 2
        }
    );

    if (responser.data.success === 0) {
      await axios.post(
          `${API_CONFIG.baseURL}${API_CONFIG.endpoints.zj}`,
          {
            phone: localStorage.getItem('phone'),
            data: route.params.id,
            name: novels.novelName,
            t: 0,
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
.novel-detail-container {
  max-width: 1500px;
  margin: 0 auto;
  padding: 30px 20px;
}

/* 封面与基本信息容器 */
.cover-basic-container {
  display: flex;
  gap: 30px;
  margin-bottom: 30px;
  background: #ffffff;
  border-radius: 20px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  padding: 30px;
  position: relative;
  overflow: hidden;
}

.cover-basic-container::before {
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
  width: 300px;
  flex-shrink: 0;
  position: relative;
  z-index: 2;
}

.book-cover {
  width: 100%;
  height: 400px;
  border-radius: 15px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
  object-fit: cover;
  margin-bottom: 20px;
  transition: transform 0.3s ease;
}

.book-cover:hover {
  transform: translateY(-5px);
}

.action-btn {
  width: 100px;
  height: 50px;
  margin-bottom: 10px;
  font-size: 18px;
  border-radius: 10px;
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

.book-title {
  font-size: 36px;
  margin: 0 0 10px 0;
  color: #2c3e50;
  position: relative;
  padding-bottom: 15px;
}

.book-title::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 120px;
  height: 4px;
  background: linear-gradient(to right, #5b84f3, #7b52f0);
  border-radius: 2px;
}

.book-author {
  font-size: 20px;
  color: #718096;
  margin-bottom: 20px;
}

.tags-container {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 25px;
}

.tag-item {
  font-size: 16px;
  padding: 6px 16px;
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

/* 目录区域 */
.catalog-container {
  width: 300px;
  flex-shrink: 0;
  background: white;
  border-radius: 15px;
  box-shadow: 0 8px 25px rgba(91, 132, 243, 0.2);
  padding: 15px;
  position: relative;
  z-index: 2;
  height: 400px;
}

.catalog-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.catalog-title {
  font-size: 20px;
  font-weight: 600;
  color: #2c3e50;
}

.catalog-controls {
  width: 120px;
}

.catalog-list {
  height: 330px;
}

.catalog-item {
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

.catalog-item:hover {
  background: #f0f5ff;
  color: #5b84f3;
  transform: translateX(5px);
}

/* 作品信息选项卡 */
.info-tabs {
  background: white;
  border-radius: 20px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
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
  font-size: 24px;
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
  padding: 15px;
  background: #f8faff;
  border-radius: 12px;
  margin-bottom: 25px;
}

.continue-btn {
  font-size: 18px;
  padding: 15px 30px;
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

.reader-circle {
  padding: 20px;
}

.placeholder-text {
  text-align: center;
  font-size: 18px;
  color: #718096;
  padding: 50px 0;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .cover-basic-container {
    flex-wrap: wrap;
  }

  .catalog-container {
    width: 100%;
    height: auto;
    margin-top: 20px;
  }
}

@media (max-width: 768px) {
  .cover-section {
    width: 100%;
  }

  .book-cover {
    height: 350px;
  }

  .stats-container {
    grid-template-columns: 1fr;
  }

  .info-tabs {
    padding: 15px;
  }

  :deep(.el-tabs__item) {
    padding: 0 12px;
    font-size: 18px;
  }

  .intro-content {
    font-size: 16px;
  }

  .catalog-item {
    font-size: 16px;
  }
}
</style>