<template>
  <div class="movie-home-container">
    <!-- 搜索和分类区域 -->
    <div class="search-section">
      <div class="search-card">
        <div class="search-input-container">
          <el-input
            v-model="data.text"
            placeholder="请输入影视名称查询"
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
          <el-button 
            type="success" 
            class="more-btn" 
            @click="more"
          >
            下一页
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
    
    <!-- 影视展示区域 -->
    <div class="movies-section">
      <div class="movies-grid">
        <div 
          v-for="(movie, index) in movies" 
          :key="index" 
          class="movie-card"
          @click="goToMovieDetail(movie)"
        >
          <div class="movie-poster-container">
            <img 
              :src="movie.imgurl" 
              alt="影视海报" 
              class="movie-poster"
            />
            <div class="movie-overlay">
              <div class="movie-title">{{ movie.movieName || '未命名' }}</div>
              <div class="movie-author">{{ movie.author || '未知作者' }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, onMounted, ref } from "vue";
import { Search } from '@element-plus/icons-vue';
import axios from 'axios';
import { useRouter } from 'vue-router';

const router = useRouter();
const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/',
  endpoints: {
    movie: '/api/movie'
  }
}

// 分类按钮数据
const categories = [
  { name: '电影', class: 'movie-btn' },
  { name: '电视剧', class: 'tv-btn' },
  { name: '动漫', class: 'anime-btn' },
  { name: '综艺', class: 'variety-btn' },
  { name: '短剧', class: 'short-btn' }
];

function goToMovieDetail(movie) {
  router.push({ name: 'movie-detail', params: { id: movie.id } });
}

const more = async () => {
  page.value += 1;
  if(data.text === '') {
    qiehh();
  } else {
    search();
  }
};

const page = ref(1);
const bq = ref('电影');

const fetchMovies = async (reqp) => {
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.movie}`,
      reqp
    );
    
    movies.splice(0, movies.length, ...response.data.map(item => ({
      movieName: item.影视名,
      author: item.出演,
      id: item.编号,
      imgurl: item.封面 || 'https://ts3.tc.mm.bing.net/th/id/OIP-C.ymWsdq-s_IVwyTNQxANOggAAAA?rs=1&pid=ImgDetMain&o=7&rm=3'
    })));

    console.log('数据更新成功', movies[0]);
  } catch (error) {
    console.error('获取影视数据失败', error);
  }
};

onMounted(async () => {
  const requestData = {
    type: '1',
    keyword: "电影",
    page: page.value
  };
  await fetchMovies(requestData);
});

const search = async () => {
  const requestData = { type: '0', keyword: data.text, page: page.value };
  await fetchMovies(requestData);
};

const reset = async () => {
  data.text = "";
  page.value = 1;
  await fetchMovies({
    type: '1',
    keyword: "电影",
    page: page.value
  });
};

const qieh = async (a) => {
  page.value = 1;
  bq.value = a;
  data.text = "";
  await fetchMovies({
    type: '1',
    keyword: a,
    page: page.value
  });
};

const qiehh = async () => {
  await fetchMovies({
    type: '1',
    keyword: bq.value,
    page: page.value
  });
};

const data = reactive({
  text: '',
});

const movies = reactive([]);
</script>

<style scoped>
/* 全局样式 */
.movie-home-container {
  max-width: 1800px;
  margin: 0 auto;
  padding: 30px;
  background: linear-gradient(to bottom, #f5f7ff, #f0f5ff);
}

/* 搜索区域 */
.search-section {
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

.search-btn, .reset-btn, .more-btn {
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

.more-btn {
  background: linear-gradient(to right, #58c9ce, #5bb8f3);
  color: white;
  border: none;
}

.more-btn:hover {
  background: linear-gradient(to right, #47b5e5, #4a9fe3);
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

.movie-btn { background: linear-gradient(to right, #e0c3fc, #d0a1ff); }
.tv-btn { background: linear-gradient(to right, #cba7f1, #bb93e5); }
.anime-btn { background: linear-gradient(to right, #bb93e5, #a57bd9); }
.variety-btn { background: linear-gradient(to right, #9f70d3, #8c61b6); }
.short-btn { background: linear-gradient(to right, #8c61b6, #7a52a0); }

/* 影视展示区域 */
.movies-section {
  background: white;
  border-radius: 25px;
  box-shadow: 0 8px 30px rgba(91, 132, 243, 0.15);
  padding: 35px;
}

.movies-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 35px;
}

.movie-card {
  background: #f8faff;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 6px 20px rgba(91, 132, 243, 0.1);
  transition: all 0.3s ease;
  cursor: pointer;
  height: 450px;
}

.movie-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 25px rgba(91, 132, 243, 0.25);
}

.movie-poster-container {
  position: relative;
  height: 100%;
  overflow: hidden;
}

.movie-poster {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.movie-card:hover .movie-poster {
  transform: scale(1.05);
}

.movie-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  padding: 20px;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.8), transparent);
  color: white;
  transform: translateY(0);
  transition: transform 0.3s ease;
}

.movie-card:hover .movie-overlay {
  transform: translateY(0);
}

.movie-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 8px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.movie-author {
  font-size: 18px;
  opacity: 0.9;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .movies-grid {
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 25px;
  }
  
  .search-input-container {
    flex-wrap: wrap;
  }
  
  .search-btn, .reset-btn, .more-btn {
    flex: 1;
    min-width: 200px;
  }
}

@media (max-width: 992px) {
  .movie-home-container {
    padding: 20px;
  }
  
  .search-card, .category-card {
    padding: 20px;
  }
  
  .search-input :deep(.el-input__inner) {
    height: 50px;
    font-size: 18px;
  }
  
  .search-btn, .reset-btn, .more-btn {
    height: 50px;
    font-size: 18px;
    padding: 0 25px;
  }
  
  .category-btn {
    height: 50px;
    font-size: 18px;
    padding: 0 25px;
  }
  
  .movie-card {
    height: 380px;
  }
}

@media (max-width: 768px) {
  .movies-grid {
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: 20px;
  }
  
  .movie-title {
    font-size: 20px;
  }
  
  .movie-author {
    font-size: 16px;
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
  
  .movie-card {
    height: 320px;
  }
}
</style>