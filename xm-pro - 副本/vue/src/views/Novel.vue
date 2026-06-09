<template>
  <div class="novel-home-container">
    <!-- 搜索和分类区域 -->
    <div class="search-section">
      <div class="search-card">
        <div class="search-input-container">
          <el-input
            v-model="data.text"
            placeholder="请输入书名、类别、作者查询"
            class="search-input"
            size="large"
          >
            <template #prefix>
              <el-icon><Search /></el-icon>
            </template>
          </el-input>
          <el-button 
            type="primary" 
            class="search-btn" 
            @click="search"
          >
            查询
          </el-button>
          <el-button 
            type="info" 
            class="reset-btn" 
            @click="reset"
          >
            重置
          </el-button>
        </div>
      </div>
      
      <div class="category-card">
        <div class="category-buttons">
          <el-button 
            v-for="(category, index) in categories" 
            :key="index"
            :class="['category-btn', category.class]"
            @click="qieh(category.name)"
          >
            {{ category.name }}
          </el-button>
        </div>
      </div>
    </div>
    
    <!-- 小说展示区域 -->
    <div class="novels-section">
      <div class="novels-grid">
        <div 
          v-for="(novel, index) in novels" 
          :key="index" 
          class="novel-card"
          @click="goToNovelDetail(novel)"
        >
          <div class="novel-cover-container">
            <img 
              :src="novel.imgurl" 
              alt="小说封面" 
              class="novel-cover"
            />
          </div>
          <div class="novel-info">
            <h3 class="novel-title">{{ novel.novelName || '未命名' }}</h3>
            <p class="novel-author">{{ novel.author || '未知作者' }}</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, onMounted } from "vue";
import { Search } from '@element-plus/icons-vue';
import axios from 'axios';
import { useRouter } from 'vue-router';

const router = useRouter();
const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/',
  endpoints: {
    novel: '/api/novel'
  }
}

// 分类按钮数据
const categories = [
  { name: '首页', class: 'home-btn' },
  { name: '玄幻', class: 'fantasy-btn' },
  { name: '武侠', class: 'martial-btn' },
  { name: '都市', class: 'city-btn' },
  { name: '历史', class: 'history-btn' },
  { name: '网游', class: 'game-btn' },
  { name: '科幻', class: 'sci-fi-btn' },
  { name: '女生', class: 'girl-btn' },
  { name: '完本', class: 'complete-btn' },
  { name: '排行榜', class: 'ranking-btn' }
];

function goToNovelDetail(novel) {
  router.push({ name: 'novel-detail', params: { id: novel.id } })
}

const fetchNovels = async (reqp) => {
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.novel}`,
      reqp
    );
    novels.splice(0, novels.length, ...response.data.map(item => ({
      novelName: item.小说名,
      author: item.作者名,
      intro: item.介绍,
      link: item.小说链接,
      id: item.编号,
      imgurl: item.封面
    })));
  } catch (error) {
    console.error('获取小说数据失败', error);
  }
};

onMounted(async () => {
  const requestData = {
    type: '1',
    keyword: "首页"
  };
  await fetchNovels(requestData);
});

const search = async () => {
  const requestData = { type: '0', keyword: data.text };
  await fetchNovels(requestData);
};

const reset = async () => {
  data.text = ""
  await fetchNovels({
    type: '1',
    keyword: "首页"
  });
};

const qieh = async (a) => {
  await fetchNovels({
    type: '1',
    keyword: a
  });
};

const data = reactive({
  text: null,
})

const novels = reactive([])
</script>

<style scoped>

.novel-home-container {
  max-width: 1800px;
  margin: 0 auto;
  padding: 30px;
}

/* 搜索区域样式 */
.search-section {
  margin-bottom: 40px;
}

.search-card, .category-card {
  background: white;
  border-radius: 25px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  padding: 25px 35px;
  margin-bottom: 25px;
  transition: all 0.3s ease;
}

.search-card:hover, .category-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 35px rgba(91, 132, 243, 0.25);
}

.search-input-container {
  display: flex;
  gap: 20px;
  align-items: center;
}

.search-input {
  flex: 1;
  border-radius: 30px;
  font-size: 20px;
}

.search-input :deep(.el-input__inner) {
  height: 60px;
  border-radius: 30px;
  padding-left: 55px;
  font-size: 20px;
}

.search-input :deep(.el-input__prefix) {
  left: 20px;
  font-size: 24px;
  color: #5b84f3;
}

.search-btn, .reset-btn {
  height: 60px;
  border-radius: 30px;
  font-size: 22px;
  font-weight: 500;
  padding: 0 35px;
  transition: all 0.3s ease;
}

.search-btn {
  background: linear-gradient(to right, #9f70d3, #7b52f0);
  border: none;
}

.search-btn:hover {
  background: linear-gradient(to right, #8c61b6, #6a5bff);
  transform: translateY(-3px);
}

.reset-btn {
  background: linear-gradient(to right, #546cce, #5b84f3);
  border: none;
}

.reset-btn:hover {
  background: linear-gradient(to right, #4772e5, #4a7fe3);
  transform: translateY(-3px);
}

/* 分类按钮样式 */
.category-buttons {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;
  justify-content: center;
}

.category-btn {
  height: 55px;
  border-radius: 30px;
  font-size: 20px;
  font-weight: 500;
  padding: 0 30px;
  border: none;
  transition: all 0.3s ease;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.15);
}

.category-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.15);
  filter: brightness(1.05);
}

.home-btn { 
  background: linear-gradient(to right, #f0e6ff, #e2d0ff); 
  color: #5b4a8a;
}
.fantasy-btn { 
  background: linear-gradient(to right, #e6d7fa, #d5c2f1);
  color: #5e4899;
}
.martial-btn { 
  background: linear-gradient(to right, #dbccf0, #c9b4e5);
  color: #61419f;
}
.city-btn { 
  background: linear-gradient(to right, #d0b7ea, #c0a1dd); 
  color: #653da6;
}
.history-btn { 
  background: linear-gradient(to right, #c5a1e5, #b790db);
  color: #693aac;
}
.game-btn { 
  background: linear-gradient(to right, #a4c0f7, #92adee); 
  color: #3664c5;
}
.sci-fi-btn { 
  background: linear-gradient(to right, #98b6f5, #86a5ee);
  color: #3269cc;
}
.girl-btn { 
  background: linear-gradient(to right, #8daaf4, #7b9aee); 
  color: #2e6fd2;
}
.complete-btn { 
  background: linear-gradient(to right, #7893f0, #6885ec);
  color: #2b75d9;
}
.ranking-btn { 
  background: linear-gradient(to right, #d4dbfb, #c6cdfa); 
  color: #4e57a6;
}
/* 小说展示区域 */
.novels-section {
  background: white;
  border-radius: 25px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  padding: 35px;
}

.novels-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 35px;
}

.novel-card {
  background: #f8faff;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 6px 20px rgba(91, 132, 243, 0.1);
  transition: all 0.3s ease;
  cursor: pointer;
}

.novel-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 25px rgba(91, 132, 243, 0.25);
}

.novel-cover-container {
  height: 380px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(to bottom, #f0f5ff, #ffffff);
}

.novel-cover {
  width: 80%;
  height: 80%;
  object-fit: cover;
  border-radius: 10px;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

.novel-card:hover .novel-cover {
  transform: scale(1.05);
}

.novel-info {
  padding: 20px;
  text-align: center;
}

.novel-title {
  font-size: 24px;
  color: #2c3e50;
  margin-bottom: 10px;
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.novel-author {
  font-size: 20px;
  color: #718096;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .novels-grid {
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 25px;
  }
  
  .novel-cover-container {
    height: 320px;
  }
}

@media (max-width: 992px) {
  .novel-home-container {
    padding: 20px;
  }
  
  .search-input-container {
    flex-direction: column;
    gap: 15px;
  }
  
  .search-btn, .reset-btn {
    width: 100%;
  }
  
  .category-buttons {
    gap: 10px;
  }
  
  .category-btn {
    padding: 0 20px;
    font-size: 18px;
  }
  
  .novel-cover-container {
    height: 280px;
  }
}

@media (max-width: 768px) {
  .novels-grid {
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: 20px;
  }
  
  .novel-title {
    font-size: 20px;
  }
  
  .novel-author {
    font-size: 18px;
  }
  
  .search-card, .category-card {
    padding: 20px;
  }
}
</style>