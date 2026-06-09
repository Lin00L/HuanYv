<template>
  <div>
    <div style="display: flex;justify-content: center">
      <div style="margin: 10px;  border-radius: 20px; padding: 20px;width: 2200px;background-color: #fafafc">
        <!-- 音乐播放器 -->
        <div style="justify-content: center;display: flex">
          <div style="display: flex; align-items: center;justify-content: center; margin-bottom: 30px;width: 1800px;height: auto">
            <div>
              <div v-if="currentSong" class="music-player">
                <div class="player-content">
                  <img :src="currentSong.imgurl" alt="Album Cover" class="album-cover" />
                  <div class="song-details">
                    <h3 class="song-title">{{ currentSong.musicName }}</h3>
                    <p class="song-artist">{{ currentSong.er }}</p>
                    <div class="progress-container">
                      <span class="time">{{ formatTime(currentTime) }}</span>
                      <input
                          type="range"
                          min="0"
                          :max="duration"
                          v-model="currentTime"
                          class="progress-bar"
                          @input="seek"
                      />
                      <span class="time">{{ formatTime(duration) }}</span>
                    </div>
                    <div class="controls">
                      <button class="control-btn" @click="prev">
                        <svg width="24" height="24" viewBox="0 0 24 24"><path d="M6 6h2v12H6zm3.5 6l8.5 6V6z"/></svg>
                      </button>
                      <button class="play-btn" @click="togglePlay">
                        <svg v-if="!isPlaying" width="24" height="24" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
                        <svg v-else width="24" height="24" viewBox="0 0 24 24"><path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/></svg>
                      </button>
                      <button class="control-btn" @click="next">
                        <svg width="24" height="24" viewBox="0 0 24 24"><path d="M6 18l8.5-6L6 6v12zM16 6v12h2V6h-2z"/></svg>
                      </button>
                      <el-button class="control-btn" style="margin-top: 9px" @click="down(currentSong)">下载</el-button>
                
                    </div>
                  </div>
                </div>
              </div>

              <!-- 搜索区域 - 更新为小说页面样式 -->
              <div class="search-card">
                <div class="search-input-container">
                  <el-input
                    v-model="data.input"
                    placeholder="请输入音乐名查询"
                    class="search-input"
                  >
                    <template #prefix>
                      <el-icon><Search /></el-icon>
                    </template>
                  </el-input>
                  <el-button type="primary" class="search-btn" @click="search" >查询</el-button>
                  <el-button type="warning" class="reset-btn" @click="reset">重置</el-button>
                  <el-button type="primary" class="more-btn" @click="more">下一页</el-button>
                  <el-button type="primary" class="change-source-btn" @click="hyuan">换源</el-button>
                  <el-button type="primary" class="source-type-btn">{{ data.type }}</el-button>
                </div>
              </div>

              <!-- 歌手分类区域 - 更新为小说页面样式 -->
              <div class="category-card">
                <div class="category-buttons">
                  <el-button 
                    v-for="(singer, index) in singers" 
                    :key="index" 
                    class="category-btn"
                    :class="`singer-btn-${index}`"
                    @click="qieh(singer)"
                  >
                    {{ singer }}
                  </el-button>
                </div>
              </div>

              <!-- 歌曲列表 -->
              <div class="songs-container">
                <div
                    v-for="(music, index) in musics"
                    :key="index"
                    class="song-item"
                    @click="playSong(music, index)"
                    :class="{ active: currentSong && currentSong.id === music.id }"
                >
                  <img :src="music.imgurl" alt="cover" class="song-cover" />
                  <div class="song-info">
                    <h3>{{ music.musicName }}</h3>
                    <p>{{ music.er }}</p>
                  </div>
                </div>
              </div>

              <audio
                  ref="audioPlayer"
                  :src="currentSong ? currentSong.url : ''"
                  @timeupdate="updateProgress"
                  @loadedmetadata="updateDuration"
                  @ended="onEnded"
              />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, nextTick, watch } from "vue";
import { Search } from '@element-plus/icons-vue';
import axios from 'axios';
import { ElMessage } from 'element-plus'

const API_CONFIG = {
  baseURL: 'http://127.0.0.1:5000/',
  endpoints: {
    music: '/api/music'
  }
}

const down = async (music) => {
  // 添加空值检查
  if (!music || !music.url) {
    ElMessage.error('请先选择要下载的歌曲');
    return;
  }
    console.log(music.url)
    ElMessage.info('开始下载音乐...');
    const response = await axios.post(
        `${API_CONFIG.baseURL}${API_CONFIG.endpoints.music}`,
        {       type:'4',
      keyword:music.url }
    );
    if (response.data.success===1){
    ElMessage.success(response.data.message)}
    else {
      ElMessage.error(response.data.message);
    }
}  

const data = reactive({
  input: '',
  filter: 'name',
  type: 'netease',
  page: 1
});

// 歌手列表
const singers = [
  '黄家驹', '汪苏泷', '邓紫棋', '王力宏', 
  '陶喆', '方大同', '许嵩', '李荣浩', 
  '周杰伦', '周深'
];

const musics = reactive([]);
const audioPlayer = ref(null);
const currentSong = ref(null);
const isPlaying = ref(false);
const currentTime = ref(0);
const duration = ref(0);

const search = async () => {
  const requestData = { type: '0', keyword: data };
  await fetchmusics(requestData);
};

const more = async () => {
  data.page = data.page + 1;
  await fetchmusics({ type: '0', keyword: data });
};

const hyuan = async () => {
  if (data.type === 'netease') data.type = 'kuake';
  else if (data.type === 'kuake') data.type = 'netease';
  data.page = 1;
  await fetchmusics({ type: '0', keyword: data });
};

const reset = async () => {
  data.input = "";
  data.page = 1;
};

const qieh = async (a) => {
  data.input = a;
  data.page = 1;
  await fetchmusics({ type: '1', keyword: data });
};

// 播放相关方法
const playSong = (music) => {
  currentSong.value = music;
  isPlaying.value = true;

  nextTick(() => {
    if (audioPlayer.value) {
      audioPlayer.value.load();
      audioPlayer.value.play();
    }
  });
};

const togglePlay = () => {
  isPlaying.value = !isPlaying.value;
  if (isPlaying.value) {
    audioPlayer.value.play();
  } else {
    audioPlayer.value.pause();
  }
};

const updateDuration = () => {
  if (audioPlayer.value) {
    duration.value = audioPlayer.value.duration;
  }
};

const updateProgress = () => {
  if (audioPlayer.value) {
    currentTime.value = audioPlayer.value.currentTime;
  }
};

const seek = (e) => {
  if (audioPlayer.value) {
    audioPlayer.value.currentTime = parseFloat(e.target.value);
  }
};

const formatTime = (seconds) => {
  if (!seconds || isNaN(seconds)) return '0:00';

  const mins = Math.floor(seconds / 60);
  const secs = Math.floor(seconds % 60);
  return `${mins}:${secs < 10 ? '0' : ''}${secs}`;
};

const prev = () => {
  if (!audioPlayer.value || !currentSong.value) return;

  if (audioPlayer.value.currentTime > 5) {
    audioPlayer.value.currentTime = 0;
  } else {
    alert('上一首功能需要更多逻辑实现');
  }
};

const next = () => {
  if (!musics.length || !currentSong.value) return;

  const currentIndex = musics.findIndex(m => m.id === currentSong.value.id);
  if (currentIndex >= 0 && currentIndex < musics.length - 1) {
    playSong(musics[currentIndex + 1]);
  } else {
    playSong(musics[0]);
  }
};

const onEnded = () => {
  next();
};

const fetchmusics = async (reqp) => {
  try {
    const response = await axios.post(
        `${API_CONFIG.baseURL}${API_CONFIG.endpoints.music}`,
        { ...reqp, source: data.type, page: data.page }
    );

    musics.splice(0, musics.length, ...response.data.map(item => ({
      musicName: item.音乐名,
      er: item.歌手,
      id: item.编号,
      imgurl: item.封面,
      url: item.链接
    })));

  } catch (error) {
    console.error('获取音乐数据失败', error);
  }
};

watch(currentSong, (newSong) => {
  if (newSong) {
    isPlaying.value = true;
    nextTick(() => {
      if (audioPlayer.value) {
        audioPlayer.value.play();
      }
    });
  }
});
</script>

<style scoped>
/* 搜索区域卡片样式 - 与小说页面一致 */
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

/* 输入框样式 */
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

/* 按钮基础样式 */
.search-btn, .reset-btn, .more-btn, .change-source-btn, .source-type-btn {
  height: 60px;
  border-radius: 30px;
  font-size: 22px;
  font-weight: 500;
  padding: 0 35px;
  border: none;
  color: white;
  transition: all 0.3s ease;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.15);
}

/* 各按钮的渐变背景 */
.search-btn {
  background: linear-gradient(to right, #9f70d3, #7b52f0);
}
.search-btn:hover {
  background: linear-gradient(to right, #8c61b6, #6a5bff);
  transform: translateY(-3px);
}

.reset-btn {
  background: linear-gradient(to right, #546cce, #5b84f3);
}
.reset-btn:hover {
  background: linear-gradient(to right, #4772e5, #4a7fe3);
  transform: translateY(-3px);
}

.more-btn {
  background: linear-gradient(to right, #4a6bcf, #578fd5);
}
.change-source-btn {
  background: linear-gradient(to right, #7b9aee, #6885ec);
}
.source-type-btn {
  background: linear-gradient(to right, #b790db, #c5a1e5);
}

/* 歌手分类按钮样式 */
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
  color: white;
}

.category-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.15);
  filter: brightness(1.05);
}

/* 各歌手按钮渐变背景 - 与小说分类同风格 */
.singer-btn-0 { background: linear-gradient(to right, #f0e6ff, #e2d0ff); color: #5b4a8a; }
.singer-btn-1 { background: linear-gradient(to right, #e6d7fa, #d5c2f1); color: #5e4899; }
.singer-btn-2 { background: linear-gradient(to right, #dbccf0, #c9b4e5); color: #61419f; }
.singer-btn-3 { background: linear-gradient(to right, #d0b7ea, #c0a1dd); color: #653da6; }
.singer-btn-4 { background: linear-gradient(to right, #c5a1e5, #b790db); color: #693aac; }
.singer-btn-5 { background: linear-gradient(to right, #a4c0f7, #92adee); color: #3664c5; }
.singer-btn-6 { background: linear-gradient(to right, #98b6f5, #86a5ee); color: #3269cc; }
.singer-btn-7 { background: linear-gradient(to right, #8daaf4, #7b9aee); color: #2e6fd2; }
.singer-btn-8 { background: linear-gradient(to right, #7893f0, #6885ec); color: #2b75d9; }
.singer-btn-9 { background: linear-gradient(to right, #d4dbfb, #c6cdfa); color: #4e57a6; }

/* 播放器样式 */
.music-player {
  background: linear-gradient(135deg, #578fd5 0%, #546cce 100%);
  border-radius: 15px;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
  color: white;
  padding: 15px;
  margin-bottom: 25px;
}

.player-content {
  display: flex;
  align-items: center;
  gap: 20px;
}

.album-cover {
  width: 100px;
  height: 100px;
  object-fit: cover;
  border-radius: 8px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
}

.song-details {
  flex: 1;
}

.song-title {
  font-size: 20px;
  margin-bottom: 5px;
  font-weight: bold;
}

.song-artist {
  font-size: 16px;
  margin-bottom: 12px;
  opacity: 0.9;
}

.progress-container {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 15px 0;
}

.progress-bar {
  flex: 1;
  height: 5px;
  border-radius: 3px;
  background: rgba(255, 255, 255, 0.3);
  outline: none;
  -webkit-appearance: none;
  appearance: none;
  cursor: pointer;
}

.progress-bar::-webkit-slider-thumb {
  -webkit-appearance: none;
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: white;
  cursor: pointer;
  box-shadow: 0 0 5px rgba(0, 0, 0, 0.5);
}

.time {
  font-size: 14px;
  min-width: 40px;
  text-align: center;
}

.controls {
  display: flex;
  justify-content: center;
  gap: 25px;
  margin-top: 15px;
}

.control-btn {
  background: none;
  border: none;
  color: white;
  font-size: 16px;
  cursor: pointer;
  padding: 5px;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0.9;
  transition: opacity 0.3s;
}

.control-btn:hover {
  opacity: 1;
}

.control-btn svg {
  fill: white;
}

.play-btn {
  background: white;
  border: none;
  border-radius: 50%;
  width: 50px;
  height: 50px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: transform 0.3s;
}

.play-btn:hover {
  transform: scale(1.05);
}

.play-btn svg {
  fill: #578fd5;
}

/* 歌曲列表样式 */
.songs-container {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 25px;
  padding: 20px;
}

.song-item {
  background-color: white;
  border-radius: 15px;
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  cursor: pointer;
  display: flex;
}

.song-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.15);
}

.song-item.active {
  box-shadow: 0 0 0 3px #578fd5;
}

.song-cover {
  width: 100px;
  height: 100px;
  object-fit: cover;
  border-radius: 15px 0 0 15px;
}

.song-info {
  padding: 15px;
  flex: 1;
}

.song-info h3 {
  font-size: 1.2rem;
  margin-bottom: 8px;
  color: #333;
}

.song-info p {
  color: #666;
  font-size: 0.95rem;
}
</style>