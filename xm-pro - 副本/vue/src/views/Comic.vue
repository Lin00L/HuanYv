<template>
  <div class="comic-home-container">
    <!-- 搜索和分类区域 -->
    <div class="search-section">
      <div class="search-card">
        <div class="search-input-container">
          <el-input
            v-model="data.text"
            placeholder="请输入漫画名查询"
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
    
    <!-- 漫画展示区域 -->
    <div class="comics-section">
      <div class="comics-grid">
        <div 
          v-for="(comic, index) in comics" 
          :key="index" 
          class="comic-card"
          @click="goToComicDetail(comic)"
        >
          <div class="comic-poster-container">
            <img 
              :src="comic.imgurl" 
              alt="漫画封面" 
              class="comic-poster"
            />
          </div>
          <div class="comic-info">
            <div class="comic-title">{{ comic.comicName || '未命名' }}</div>
            <div class="comic-intro">{{ comic.intro || '未知作者' }}</div>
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
    comic: '/api/comic'
  }
}

// 分类按钮数据
const categories = [
  { name: '首页', class: 'home-btn' },
  { name: '修真', class: 'cultivation-btn' },
  { name: '恋爱', class: 'romance-btn' },
  { name: '校园', class: 'school-btn' },
  { name: '搞笑', class: 'comedy-btn' },
  { name: '悬疑', class: 'mystery-btn' },
  { name: '恐怖', class: 'horror-btn' },
  { name: '灵异', class: 'supernatural-btn' },
  { name: '穿越', class: 'time-travel-btn' },
  { name: '古风', class: 'ancient-btn' }
];

function goToComicDetail(comic) {
  router.push({ name: 'comic-detail', params: { id: comic.id } });
}

const fetchComics = async (reqp) => {
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.comic}`,
      reqp
    );
    comics.splice(0, comics.length, ...response.data.map(item => ({
      comicName: item.漫画名,
      intro: item.介绍,
      id: item.编号,
      imgurl: item.封面
    })));
  } catch (error) {
    console.error('获取漫画数据失败', error);
  }
};

onMounted(async () => {
  const requestData = {
    type: '1',
    keyword: "首页"
  };
  await fetchComics(requestData);
});

const search = async () => {
  const requestData = { type: '0', keyword: data.text };
  await fetchComics(requestData);
};

const reset = async () => {
  data.text = "";
  await fetchComics({
    type: '1',
    keyword: "首页"
  });
};

const qieh = async (a) => {
  await fetchComics({
    type: '1',
    keyword: a
  });
};

const data = reactive({
  text: null,
});

const comics = reactive([]);
</script>

<style scoped>
.comic-home-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(to bottom, #f8f5ff, #f0f5ff);
  padding: 30px 20px;
}

/* 搜索区域 */
.search-section {
  width: 100%;
  max-width: 1600px;
  margin-bottom: 40px;
}

.search-card {
  background: white;
  border-radius: 25px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  padding: 25px 35px;
  margin-bottom: 25px;
  transition: all 0.3s ease;
}

.search-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 35px rgba(91, 132, 243, 0.25);
}

.search-input-container {
  display: flex;
  gap: 15px;
  align-items: center;
}

.search-input {
  flex: 1;
  border-radius: 30px;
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
  color: white;
  border: none;
}

.search-btn:hover {
  background: linear-gradient(to right, #8c61b6, #6a5bff);
  transform: translateY(-3px);
}

.reset-btn {
  background: linear-gradient(to right, #546cce, #5b84f3);
  color: white;
  border: none;
}

.reset-btn:hover {
  background: linear-gradient(to right, #4772e5, #4a7fe3);
  transform: translateY(-3px);
}

/* 分类按钮样式 */
.category-card {
  background: white;
  border-radius: 25px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  padding: 25px 35px;
  transition: all 0.3s ease;
}

.category-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 35px rgba(91, 132, 243, 0.25);
}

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
  color: white;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.15);
}

.category-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.15);
  filter: brightness(1.05);
}

.home-btn { background: linear-gradient(to right, #e0c3fc, #d0a1ff); }
.cultivation-btn { background: linear-gradient(to right, #cba7f1, #bb93e5); }
.romance-btn { background: linear-gradient(to right, #bb93e5, #a57bd9); }
.school-btn { background: linear-gradient(to right, #9f70d3, #8c61b6); }
.comedy-btn { background: linear-gradient(to right, #8c61b6, #7a52a0); }
.mystery-btn { background: linear-gradient(to right, #2552d5, #1a43b8); }
.horror-btn { background: linear-gradient(to right, #3055ce, #2548b8); }
.supernatural-btn { background: linear-gradient(to right, #546cce, #3d56b8); }
.time-travel-btn { background: linear-gradient(to right, #6b80cb, #5a6db8); }
.ancient-btn { background: linear-gradient(to right, #a5b1ef, #8d9ce8); }

/* 漫画展示区域 - 修复封面显示问题 */
.comics-section {
  width: 100%;
  max-width: 1600px;
  background: white;
  border-radius: 25px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  padding: 35px;
}

.comics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 35px;
}

.comic-card {
  background: #f8faff;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 6px 20px rgba(91, 132, 243, 0.1);
  transition: all 0.3s ease;
  cursor: pointer;
  display: flex;
  flex-direction: column;
}

.comic-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 25px rgba(91, 132, 243, 0.25);
}

/* 修复封面显示问题 */
.comic-poster-container {
  width: 100%;
  height: 400px; /* 增加高度确保封面完整显示 */
  position: relative;
  overflow: hidden;
}

.comic-poster {
  width: 100%;
  height: 100%;
  object-fit: contain; /* 使用contain代替cover确保完整显示 */
  transition: transform 0.5s ease;
}

.comic-card:hover .comic-poster {
  transform: scale(1.05);
}

.comic-info {
  padding: 20px;
  text-align: center;
  background: white;
}

.comic-title {
  font-size: 20px;
  font-weight: 600;
  margin-bottom: 8px;
  color: #2c3e50;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.comic-intro {
  font-size: 16px;
  color: #718096;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2; /* 限制为两行 */
  -webkit-box-orient: vertical;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .comics-grid {
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 25px;
  }
  
  .search-input-container {
    flex-wrap: wrap;
  }
  
  .search-btn, .reset-btn {
    flex: 1;
    min-width: 200px;
  }
  
  .comic-poster-container {
    height: 350px;
  }
}

@media (max-width: 992px) {
  .comic-home-container {
    padding: 20px;
  }
  
  .search-card, .category-card {
    padding: 20px;
  }
  
  .search-input :deep(.el-input__inner) {
    height: 50px;
    font-size: 18px;
  }
  
  .search-btn, .reset-btn {
    height: 50px;
    font-size: 18px;
    padding: 0 25px;
  }
  
  .category-btn {
    height: 50px;
    font-size: 18px;
    padding: 0 25px;
  }
  
  .comic-poster-container {
    height: 300px;
  }
}

@media (max-width: 768px) {
  .comics-grid {
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: 20px;
  }
  
  .comic-title {
    font-size: 18px;
  }
  
  .comic-intro {
    font-size: 14px;
  }
  
  .search-card, .category-card {
    padding: 15px;
  }
  
  .category-buttons {
    gap: 10px;
  }
  
  .category-btn {
    padding: 0 20px;
    font-size: 16px;
  }
  
  .comic-poster-container {
    height: 250px;
  }
}
</style>