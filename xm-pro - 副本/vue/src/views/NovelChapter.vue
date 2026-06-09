<template>
  <div class="book-detail-container">
    <!-- 书籍信息卡片 -->
    <div class="book-card">
      <div class="book-header">
        <div class="cover-container">
          <img
            class="book-cover"
            :src="bookCover"
            alt="书籍封面"
          />
        </div>
        <div class="book-meta">
          <h2 class="book-title">{{ bookTitle }}</h2>
          <p class="book-author">作者：{{ author }}</p>
          
          <div class="book-info">
            <div class="info-item">
              <span class="info-label">类型</span>
              <span class="info-value">{{ tag }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">首发时间</span>
              <span class="info-value">{{ firstTime }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">字数</span>
              <span class="info-value">{{ wordCount }}</span>
            </div>
          </div>
          
          <p class="copyright">版权所有·侵权必究</p>
        </div>
      </div>
    </div>

    <!-- 章节内容卡片 -->
    <div class="chapter-card">
      <div class="chapter-header">
        <h2 class="chapter-title">{{ bookTitle }}</h2>
        <div class="chapter-info">
          <div class="info-item">
            <span class="info-label">作者</span>
            <span class="info-value">{{ author }}</span>
          </div>
          <div class="info-item">
            <span class="info-label">本章字数</span>
            <span class="info-value">{{ chapterWordCount }}</span>
          </div>
          <div class="info-item">
            <span class="info-label">更新时间</span>
            <span class="info-value">{{ updateTime }}</span>
          </div>
        </div>
      </div>
      
      <div class="content-container">
        <div class="chapter-content">{{ content }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref, nextTick } from 'vue';
import { useRoute } from 'vue-router';
import axios from 'axios'; 

const route = useRoute();

const bookTitle = ref('');
const author = ref('');
const tag = ref('');
const firstTime = ref('');
const wordCount = ref('');
const chapterWordCount = ref('');
const updateTime = ref('');
const content = ref('');
const bookCover = ref('');

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/', 
  endpoints: {
    novel: '/api/novel'
  }
};

onMounted(async () => {
  const requestData = {
    type: '3',
    keyword: route.params.chapter
  };
  await fetchNovels(requestData);
});

const fetchNovels = async (reqp) => {
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.novel}`,
      reqp
    );
    content.value = response.data.data;
    bookTitle.value = response.data.titile;
    bookCover.value = localStorage.getItem('img');
    await nextTick();
    updateMaxValue();
    console.log('数据更新成功');
  } catch (error) {
    console.error('获取小说数据失败', error);
  }
};
</script>

<style scoped>
.book-detail-container {
  max-width: 1200px;
  margin: 40px auto;
  padding: 0 20px;
  font-family: 'PingFang SC', 'Microsoft YaHei', sans-serif;
}

/* 书籍信息卡片样式 */
.book-card {
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
  padding: 30px;
  margin-bottom: 40px;
  transition: transform 0.3s ease;
}

.book-card:hover {
  transform: translateY(-5px);
}

.book-header {
  display: flex;
  gap: 40px;
  align-items: flex-start;
}

.cover-container {
  flex-shrink: 0;
  width: 280px;
  height: 380px;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.12);
}

.book-cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.4s ease;
}

.cover-container:hover .book-cover {
  transform: scale(1.03);
}

.book-meta {
  flex: 1;
}

.book-title {
  font-size: 32px;
  color: #2c3e50;
  margin-top: 0;
  margin-bottom: 15px;
  font-weight: 600;
  letter-spacing: 0.5px;
  position: relative;
  padding-bottom: 10px;
}

.book-title::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 60px;
  height: 3px;
  background: linear-gradient(to right, #3498db, #2ecc71);
  border-radius: 2px;
}

.book-author {
  font-size: 20px;
  color: #7f8c8d;
  margin: 0 0 25px 0;
}

.book-info {
  display: flex;
  gap: 30px;
  margin-bottom: 25px;
  padding: 15px 0;
  border-top: 1px solid #f0f3f5;
  border-bottom: 1px solid #f0f3f5;
}

.info-item {
  display: flex;
  flex-direction: column;
}

.info-label {
  font-size: 16px;
  color: #95a5a6;
  margin-bottom: 8px;
}

.info-value {
  font-size: 18px;
  color: #34495e;
  font-weight: 500;
}

.copyright {
  font-size: 15px;
  color: #b2babb;
  margin: 30px 0 0 0;
  text-align: center;
}

/* 章节内容卡片样式 */
.chapter-card {
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
  padding: 40px;
  margin-top: 20px;
}

.chapter-header {
  padding-bottom: 25px;
  margin-bottom: 30px;
  border-bottom: 1px solid #f0f3f5;
}

.chapter-title {
  font-size: 28px;
  color: #2c3e50;
  margin-top: 0;
  margin-bottom: 20px;
  font-weight: 600;
}

.chapter-info {
  display: flex;
  gap: 40px;
}

.content-container {
  padding: 10px;
}

.chapter-content {
  font-size: 18px;
  line-height: 1.9;
  color: #2d3436;
  text-align: justify;
  text-indent: 2em;
}

.chapter-content::first-letter {
  font-size: 2.2em;
  font-weight: bold;
  color: #3498db;
  float: left;
  line-height: 0.8;
  margin-right: 8px;
}

/* 响应式设计 */
@media (max-width: 1024px) {
  .book-header {
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 30px;
  }
  
  .cover-container {
    width: 240px;
    height: 330px;
  }
  
  .book-title::after {
    left: 50%;
    transform: translateX(-50%);
  }
  
  .book-info, .chapter-info {
    justify-content: center;
    flex-wrap: wrap;
  }
}

@media (max-width: 768px) {
  .book-card, .chapter-card {
    padding: 25px;
  }
  
  .cover-container {
    width: 200px;
    height: 280px;
  }
  
  .book-title {
    font-size: 28px;
  }
  
  .book-author {
    font-size: 18px;
  }
  
  .info-item {
    min-width: 40%;
    margin-bottom: 15px;
  }
  
  .chapter-content {
    font-size: 17px;
    line-height: 1.8;
  }
}
</style>