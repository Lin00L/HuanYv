<template>
  <div class="home-container">
    <!-- 欢迎区域 -->
    <div class="welcome-section">
      <div class="welcome-content">
        <div class="welcome-text">
          <h1 class="welcome-title">欢迎来到幻娱聚能站！</h1>
          <p class="welcome-subtitle">聚合全网小说、影视、动漫、漫画、音乐资源</p>
          <p class="welcome-tagline">打造一站式数字娱乐入口</p>
        </div>
        <div class="welcome-image">
          <img src="../assets/First/img1.png" alt="数字娱乐平台" class="featured-image">
        </div>
      </div>
    </div>
    
    <!-- 指示箭头 -->
    <div class="arrows-container">
      <div class="arrow-down"></div>
      <div class="arrow-down"></div>
    </div>
    
    <!-- 介绍卡片区 -->
    <div class="features-section">
      <h2 class="section-title">智能资源采集</h2>
      <div class="features-grid">
        <div class="feature-card">
          <div class="card-content">
            <h3 class="feature-title">全网内容嗅探</h3>
            <p class="feature-description">智能识别各平台资源特征（小说章节、电影链接...），自动抓取有效内容</p>
          </div>
          <img class="feature-icon" src="../assets/First/c1.png" alt="内容嗅探">
        </div>
        
        <div class="feature-card">
          <div class="card-content">
            <h3 class="feature-title">资源格式解析</h3>
            <p class="feature-description">自动解析小说文本、电影视频、漫画图像等不同格式资源</p>
          </div>
          <img class="feature-icon" src="../assets/First/c3.png" alt="格式解析">
        </div>
        
        <div class="feature-card">
          <div class="card-content">
            <h3 class="feature-title">爬虫调度管控</h3>
            <p class="feature-description">基于资源采集需求智能规划爬虫任务，动态调控保障稳定、高效的全网资源抓取</p>
          </div>
          <img class="feature-icon" src="../assets/First/c2.png" alt="爬虫管控">
        </div>
        
        <div class="feature-card">
          <div class="card-content">
            <h3 class="feature-title">采集质量校验</h3>
            <p class="feature-description">对爬虫的资源，通过校验和筛查，结合 AI 识别资源质量，确保采集数据可用、合规</p>
          </div>
          <img class="feature-icon" src="../assets/First/c4.png" alt="质量校验">
        </div>
      </div>
    </div>
    
    <div class="features-section">
      <h2 class="section-title">资源智能处理</h2>
      <div class="features-grid">
        <div class="feature-card">
          <div class="card-content">
            <h3 class="feature-title">智能内容增强</h3>
            <p class="feature-description">针对清洗分类后的资源，运用 AI 技术进行内容优化</p>
          </div>
          <img class="feature-icon" src="../assets/First/c5.png" alt="内容增强">
        </div>
        
        <div class="feature-card">
          <div class="card-content">
            <h3 class="feature-title">去重清洗系统</h3>
            <p class="feature-description">过滤重复、无效资源，修复小说乱码、电影画质等问题</p>
          </div>
          <img class="feature-icon" src="../assets/First/c6.png" alt="去重清洗">
        </div>
        
        <div class="feature-card">
          <div class="card-content">
            <h3 class="feature-title">智能分类标签</h3>
            <p class="feature-description">AI 自动打标签，构建小说/电影等资源分类体系</p>
          </div>
          <img class="feature-icon" src="../assets/First/c7.png" alt="智能分类">
        </div>
        
        <div class="feature-card">
          <div class="card-content">
            <h3 class="feature-title">智能格式标准化</h3>
            <p class="feature-description">对清洗后的资源自动识别格式差异，将资源统一标准化，适配多终端播放、阅读场景</p>
          </div>
          <img class="feature-icon" src="../assets/First/c8.png" alt="格式标准化">
        </div>
      </div>
    </div>
    
    <!-- 分割线 -->
    <div class="section-divider"></div>
    
    <!-- 页脚 -->
    <footer class="footer-section">
      <div class="footer-content">
        <p>电话：026-33785229 400-091-1340</p>
        <p>copyright © 2003-2025 安徽信息工程学院</p>
        <p>安徽省芜湖市湾沚区永和路一号</p>
      </div>
    </footer>
    
    <!-- 子路由视图 -->
    <router-view></router-view>
  </div>
</template>

<style scoped>
/* 全局样式 */
.home-container {
  max-width: 1800px;
  margin: 0 auto;
  padding: 20px;
}

/* 欢迎区域 */
.welcome-section {
  background: linear-gradient(to right, #f0f4ff, #fafafe);
  border-radius: 30px;
  padding: 50px 0;
  margin-bottom: 50px;
  box-shadow: 0 10px 30px rgba(91, 132, 243, 0.1);
}

.welcome-content {
  display: flex;
  justify-content: center;
  align-items: center;
  max-width: 1500px;
  margin: 0 auto;
  padding: 0 40px;
}

.welcome-text {
  flex: 1;
  padding-right: 50px;
}

.welcome-title {
  font-size: 64px;
  font-weight: 800;
  color: #2c3e50;
  line-height: 1.1;
  margin-bottom: 20px;
  background: linear-gradient(to right, #5b84f3, #9d7af1);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.welcome-subtitle {
  font-size: 32px;
  color: #5b84f3;
  margin-bottom: 15px;
  font-weight: 500;
}

.welcome-tagline {
  font-size: 26px;
  color: #718096;
  font-weight: 400;
}

.welcome-image {
  flex: 0 0 380px;
}

.featured-image {
  width: 100%;
  height: auto;
  border-radius: 20px;
  box-shadow: 0 10px 25px rgba(91, 132, 243, 0.3);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.featured-image:hover {
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(91, 132, 243, 0.4);
}

/* 箭头区域 */
.arrows-container {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-bottom: 50px;
}

.arrow-down {
  width: 0;
  height: 0;
  border-left: 30px solid transparent;
  border-right: 30px solid transparent;
  border-top: 40px solid #a7bef3;
  transition: transform 0.3s ease;
}

.arrow-down:hover {
  transform: translateY(10px);
}

/* 功能区域 */
.features-section {
  margin-bottom: 60px;
}

.section-title {
  font-size: 42px;
  color: #2c3e50;
  margin-bottom: 40px;
  position: relative;
  padding-left: 30px;
}

.section-title::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  height: 100%;
  width: 12px;
  background: linear-gradient(to bottom, #5b84f3, #9d7af1);
  border-radius: 6px;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 30px;
}

.feature-card {
  background: white;
  border-radius: 25px;
  overflow: hidden;
  box-shadow: 0 8px 25px rgba(91, 132, 243, 0.12);
  transition: all 0.3s ease;
  height: 360px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.feature-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 35px rgba(91, 132, 243, 0.2);
  background: linear-gradient(145deg, #f5f8ff, #ffffff);
}

.card-content {
  padding: 30px 25px 20px;
  text-align: center;
  flex: 1;
}

.feature-title {
  font-size: 27px;
  color: #5b84f3;
  margin-bottom: 15px;
  font-weight: 600;
}

.feature-description {
  font-size: 18px;
  color: #718096;
  line-height: 1.5;
}

.feature-icon {
  width: 150px;
  height: 150px;
  object-fit: contain;
  margin-bottom: 20px;
}

/* 分割线 */
.section-divider {
  height: 4px;
  width: 100%;
  background: linear-gradient(to right, #5b84f3, #9d7af1);
  margin: 100px 0 60px;
  border-radius: 2px;
}

/* 页脚 */
.footer-section {
  text-align: center;
  padding: 30px 0 60px;
}

.footer-content p {
  font-size: 20px;
  color: #718096;
  margin-bottom: 15px;
  font-weight: 500;
}

.footer-content p:first-child {
  color: #5b84f3;
  font-weight: 600;
}
</style>