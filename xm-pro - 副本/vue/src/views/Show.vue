<template>
  <div class="video-player-container">
    <div class="main-content">
      <!-- 视频播放器区域 -->
      <div class="player-section">
        <div class="video-container">
          <!-- 播放器容器：调整为16:9比例 -->
          <div class="aspect-ratio-box">
            <iframe 
              :src="data.url"
              class="responsive-iframe"
              frameborder="0"
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              allowfullscreen
            ></iframe>
          </div>
          <!-- 视频信息 -->
          <div class="info-box">
            <div class="info-content">
              {{ data.info || '正在加载视频信息...' }}
            </div>
          </div>
        </div>
      </div>

      <div class="divider"></div>
      
      <footer class="footer-section">
        <p class="contact-info">电话：026-33785229 400-091-1340</p>
        <p class="copyright">copyright © 2003-2025 安徽信息工程学院</p>
        <p class="address">安徽省芜湖市湾沚区永和路一号</p>
      </footer>
    </div>
  </div>
</template>

<script setup>
import { onMounted, reactive } from 'vue';
import { useRoute } from 'vue-router';
import axios from 'axios';

const route = useRoute();
const data = reactive({ 
  url: "",
  info: ""
});

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/',
  endpoints: {
    movie: '/api/movie'
  }
};

onMounted(async () => {
  try {
    const response = await axios.post(
      `${API_CONFIG.baseURL}${API_CONFIG.endpoints.movie}`,
      {
        type: '3',
        keyword: route.params.chapter,
      }
    );
    data.url = response.data.url;
    // 如果响应中有视频信息，可以添加：
    // data.info = response.data.info;
  } catch (error) {
    console.error('加载视频信息时出错:', error);
    data.info = '视频加载失败，请稍后再试';
  }
});
</script>

<style scoped>
.video-player-container {
  display: flex;
  justify-content: center;
  min-height: 100vh;
  background: linear-gradient(to bottom, #f0f5ff, #e6ecff);
  padding: 30px 0;
}

.main-content {
  max-width: 1600px;
  width: 100%;
  padding: 0 20px;
}

.player-section {
  display: flex;
  justify-content: center;
  margin-bottom: 40px;
}

.video-container {
  width: 100%;
  max-width: 1500px;
  background-color: #fff;
  box-shadow: 0 15px 40px rgba(91, 132, 243, 0.25);
  border-radius: 25px;
  overflow: hidden;
  position: relative;
  transition: all 0.3s ease;
}

.video-container:hover {
  box-shadow: 0 20px 50px rgba(91, 132, 243, 0.35);
  transform: translateY(-5px);
}

.aspect-ratio-box {
  position: relative;
  padding-top: 56.25%; 
  border-radius: 20px 20px 0 0;
  overflow: hidden;
  background: linear-gradient(135deg, #1a2a6c, #3a7bd5, #00d2ff);
}

.aspect-ratio-box::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.3);
  z-index: 1;
}

.responsive-iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  border: none;
  z-index: 2;
}

.info-box {
  background: #f8faff;
  padding: 20px 30px;
  position: relative;
  min-height: 70px;
}

.info-content {
  font-size: 18px;
  line-height: 1.6;
  color: #2c3e50;
  padding: 15px;
  background: white;
  border-radius: 15px;
  box-shadow: 0 5px 15px rgba(91, 132, 243, 0.15);
}

.divider {
  height: 2px;
  width: 100%;
  background: linear-gradient(to right, transparent, #5b84f3, transparent);
  margin: 50px 0;
}

.footer-section {
  text-align: center;
  padding: 30px 0;
  background: rgba(255, 255, 255, 0.8);
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(91, 132, 243, 0.15);
  margin-top: 30px;
}

.contact-info, .copyright, .address {
  font-size: 20px;
  margin: 12px 0;
  color: #2c3e50;
  font-weight: 500;
  transition: all 0.3s ease;
}

.contact-info {
  color: #5b84f3;
  font-weight: 600;
}

.contact-info:hover {
  color: #3a7bd5;
  transform: scale(1.02);
}

.copyright {
  font-weight: 600;
}

.address {
  font-style: italic;
  color: #718096;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .video-container {
    max-width: 1200px;
  }
  
  .info-content {
    font-size: 16px;
  }
  
  .contact-info, .copyright, .address {
    font-size: 18px;
  }
}

@media (max-width: 768px) {
  .video-container {
    border-radius: 15px;
  }
  
  .aspect-ratio-box {
    border-radius: 15px 15px 0 0;
  }
  
  .info-box {
    padding: 15px;
  }
  
  .info-content {
    padding: 12px;
    font-size: 15px;
  }
  
  .divider {
    margin: 30px 0;
  }
  
  .contact-info, .copyright, .address {
    font-size: 16px;
  }
}
</style>